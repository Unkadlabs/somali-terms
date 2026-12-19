"""Ask Opus 5.5 whether each term carries the concept's meaning in real snippets.

Judged per concept: every main model answer, every dictionary term, and the 3 other candidates found
on most Somali-focused sites. Snippets: up to 10 from different Somali-focused sites, and up to 6
each from SomaliWeb v1, Wikipedia and Qor (released corpus only). Resumable, stops at --cap.
"""
import argparse, json, threading
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

import anthropic
from ask_models import load_key
from concepts import CONCEPTS, DATA

OUT = DATA / "meaning.jsonl"
MODEL, PRICE = "claude-opus-5-5", (4.0, 20.0)
PROMPT = """Below are numbered snippets of Somali text. Each contains the Somali term "{term}" (maybe with an ending).

Concept: {en}
Meaning: {meaning}

In which snippets does the term itself name this concept, with this meaning? Everyday use of the same
idea counts. A different sense of the word does not count, and neither does a longer phrase that
names something else. If a snippet is too unclear to tell, leave it out.

{snips}"""
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["matching"],
          "properties": {"matching": {"type": "array", "items": {"type": "integer"}, "description": "Numbers of the snippets that match"}}}


def jobs():
    rows = defaultdict(list)
    for r in json.loads((DATA / "counts.json").read_text())["rows"]:
        rows[r["id"]].append(r)
    for cid, _, en, meaning in CONCEPTS:
        main = [r for r in rows[cid] if any(s.endswith(":main") or s.startswith("dict") for s in r["from"])]
        rest = sorted((r for r in rows[cid] if r not in main), key=lambda r: -r["somali_sites"])[:3]
        for r in main + rest:
            items = [("web", s) for _, s in r["somali_samples"]]
            for c, ss in r["other_samples"].items():
                items += [(c, s) for s in ss]
            if items:
                yield cid, en, meaning, r["term"], items


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--cap", type=float, default=9.0); ap.add_argument("--dry", action="store_true")
    a = ap.parse_args(); todo = list(jobs())
    if a.dry:
        n = sum(len(s) for j in todo for _, s in j[4]); print(len(todo), "terms,", sum(len(j[4]) for j in todo), "snippets,", n, "characters"); return
    load_key(); client = anthropic.Anthropic(max_retries=4)
    done, cost = set(), 0.0
    if OUT.exists():
        for line in OUT.read_text().splitlines():
            r = json.loads(line); done.add((r["id"], r["term"])); cost += r["cost"]
    lock, state, f = threading.Lock(), {"cost": cost, "n": 0, "bad": 0}, OUT.open("a")

    def one(j):
        cid, en, meaning, term, items = j
        if (cid, term) in done or state["cost"] > a.cap: return
        snips = "\n".join(f"{i}. {s}" for i, (_, s) in enumerate(items, 1))
        try:
            m = client.messages.create(model=MODEL, max_tokens=6000, output_config={"effort": "low", "format": {"type": "json_schema", "schema": SCHEMA}},
                                       messages=[{"role": "user", "content": PROMPT.format(term=term, en=en, meaning=meaning, snips=snips)}])
            got = set(json.loads(next(b.text for b in m.content if b.type == "text"))["matching"])
        except Exception as e:
            with lock: state["bad"] += 1; print("failed", cid, term, type(e).__name__, str(e)[:120]); return
        c = m.usage.input_tokens * PRICE[0] / 1e6 + m.usage.output_tokens * PRICE[1] / 1e6
        tally = defaultdict(lambda: [0, 0])
        for i, (src, _) in enumerate(items, 1):
            tally[src][1] += 1; tally[src][0] += i in got
        with lock:
            state["cost"] += c; state["n"] += 1
            f.write(json.dumps({"id": cid, "term": term, "tally": tally, "items": [[s, t, i in got] for i, (s, t) in enumerate(items, 1)], "cost": c}, ensure_ascii=False) + "\n"); f.flush()

    with ThreadPoolExecutor(12) as ex: list(ex.map(one, todo))
    print(f"judged {state['n']}, failed {state['bad']}, total cost ${state['cost']:.2f}")


if __name__ == "__main__":
    main()
