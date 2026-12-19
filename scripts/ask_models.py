"""Ask Opus 5.5 and Sonnet 5.5 for the Somali term of each concept, 3 times each.

Resumable: finished cells are skipped. Stops if the running cost passes --cap dollars.
"""

import argparse
import json
import os
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import anthropic

from concepts import CONCEPTS, DATA

ROOT = Path(__file__).resolve().parent.parent
OUT = DATA / "answers.jsonl"
MODELS = ["claude-opus-5-5", "claude-sonnet-5-5"]
PRICE = {"claude-opus-5-5": (4.0, 20.0), "claude-sonnet-5-5": (2.0, 10.0)}
SAMPLES = 3

PROMPT = """What is the Somali term for this concept?

Concept: {en}
Meaning: {meaning}

Give the term Somali speakers actually use when they write about it, in standard Somali
spelling. If you know other terms that are in use, list them. If no Somali term is in use,
you may say so, or offer a suggestion and label it as your own."""

SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "required": ["term", "other_terms", "kind", "usage"],
    "properties": {
        "term": {"type": "string", "description": "The main Somali term only, no explanation. Empty if none."},
        "other_terms": {"type": "array", "items": {"type": "string"}, "description": "Up to 4 other terms in use."},
        "kind": {"type": "string", "enum": ["somali", "loanword", "new_coinage", "none"]},
        "usage": {
            "type": "string",
            "enum": ["widely_used", "sometimes_used", "rarely_used", "my_own_suggestion", "no_term"],
        },
    },
}


def load_key():
    """The key comes from the environment, or from a .env file in the repo root (never committed)."""
    env = ROOT / ".env"
    if not os.environ.get("ANTHROPIC_API_KEY") and env.exists():
        for line in env.read_text().splitlines():
            if line.startswith("ANTHROPIC_API_KEY="):
                os.environ["ANTHROPIC_API_KEY"] = line.split("=", 1)[1].strip().strip("\"'")
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit("Set ANTHROPIC_API_KEY first.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int)
    ap.add_argument("--cap", type=float, default=5.0)
    a = ap.parse_args()
    load_key()
    client = anthropic.Anthropic(max_retries=4)

    done, cost = set(), 0.0
    if OUT.exists():
        for line in OUT.read_text().splitlines():
            r = json.loads(line)
            done.add((r["model"], r["id"], r["sample"]))
            cost += r["cost"]
    jobs = [(m, c, s) for s in range(SAMPLES) for c in CONCEPTS for m in MODELS if (m, c[0], s) not in done]
    if a.limit:
        jobs = jobs[: a.limit]
    lock = threading.Lock()
    state = {"cost": cost, "ok": 0, "bad": 0}

    def one(job):
        m, (cid, group, en, meaning), s = job
        if state["cost"] >= a.cap:
            return
        try:
            r = client.messages.create(
                model=m,
                max_tokens=8000,
                thinking={"type": "adaptive"},
                output_config={"effort": "low", "format": {"type": "json_schema", "schema": SCHEMA}},
                messages=[{"role": "user", "content": PROMPT.format(en=en, meaning=meaning)}],
            )
        except anthropic.APIError as e:
            with lock:
                state["bad"] += 1
            print(f"FAIL {m} {cid} {s}: {type(e).__name__} {str(e)[:150]}")
            return
        pi, po = PRICE[m]
        c = (r.usage.input_tokens * pi + r.usage.output_tokens * po) / 1e6
        text = next((b.text for b in r.content if b.type == "text"), "")
        ans = json.loads(text) if r.stop_reason == "end_turn" else None
        row = {"model": m, "id": cid, "group": group, "en": en, "sample": s, "stop": r.stop_reason,
               "answer": ans, "out_tokens": r.usage.output_tokens, "cost": c}
        with lock:
            state["cost"] += c
            state["ok"] += 1
            with OUT.open("a") as f:
                f.write(json.dumps(row, ensure_ascii=False) + "\n")

    with ThreadPoolExecutor(8) as ex:
        list(ex.map(one, jobs))
    print(f"asked {state['ok']}, failed {state['bad']}, total cost ${state['cost']:.2f}, remaining {len(jobs) - state['ok']}")


if __name__ == "__main__":
    main()
