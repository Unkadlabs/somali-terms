"""Compare the dictionary, Qor, SomaliWeb v1, Wikipedia, the Somali web and the two models."""
import json, re, sys
from collections import Counter, defaultdict
from concepts import CONCEPTS, DATA
from count_terms import norm, base
from science_refs import HEAD, TEXT

R = {(r["id"], r["term"]): r for r in json.loads((DATA / "counts.json").read_text())["rows"]}
M = {}
for f in ("meaning.jsonl", "meaning_manual.jsonl"):
    for l in (DATA / f).read_text().splitlines():
        r = json.loads(l); M[(r["id"], r["term"])] = r["tally"]
A = [json.loads(l) for l in (DATA / "answers.jsonl").read_text().splitlines()]
EN = {c[0]: norm(c[2]) for c in CONCEPTS}
ENGLISH = {"vitamin", "virus", "satelite", "fungus"}

def yes(cid, t, src="web"):
    return M.get((cid, t), {}).get(src, [0, 0])
def sites(cid, t):
    """Somali-focused sites using the term with this meaning (count times share judged yes)."""
    y, n = yes(cid, t); return R[(cid, t)]["somali_sites"] * y / n if n else 0.0
def level(x): return "established" if x >= 20 else "in use" if x >= 5 else "rare" if x > 0 else "not found"
def key(t):
    t = " ".join(base(w) for w in t.split()); t = re.sub(r"[^a-z]", "", t)
    t = re.sub(r"(.)\1", r"\1", t).replace("nb", "mb"); return re.sub(r"[aeiou]$", "", t)
def head_match(cid, t): return key(t) in {key(h) for h in HEAD.get(cid, [])}
def text_match(cid, t): return key(t) in {key(h) for h in TEXT.get(cid, [])}
try: from science_refs import SPELLING
except ImportError: SPELLING = {}
def spelled(cid, t): return t in SPELLING.get(cid, [])

terms = defaultdict(list)
for cid, t in M:
    if t != EN[cid] and t not in ENGLISH: terms[cid].append(t)
best = {c[0]: max(((sites(c[0], t), t) for t in terms[c[0]]), default=(0, "")) for c in CONCEPTS}

if __name__ == "__main__":
    F = list(dict.fromkeys(c[1] for c in CONCEPTS))
    avail = {"dictionary": lambda c: c in HEAD, "web_in_use": lambda c: best[c][0] >= 5, "web_established": lambda c: best[c][0] >= 20,
             **{s: (lambda s: lambda c: any(yes(c, t, s)[0] for t in terms[c]))(s) for s in ("somaliweb_v1", "wikipedia", "qor")}}
    print("concepts with a term, of 25 per field")
    for s, f in avail.items():
        v = [sum(f(c[0]) for c in CONCEPTS if c[1] == g) for g in F]; print(f"  {s:16}", dict(zip(F, v)), sum(v))
    print("not in use on Somali sites:", [(c[2], best[c[0]][1], round(best[c[0]][0], 1), "dict:" + "/".join(HEAD.get(c[0], ["-"]))) for c in CONCEPTS if best[c[0]][0] < 5])
    print("no dictionary headword:", [c[2] for c in CONCEPTS if c[0] not in HEAD])
    print("in neither:", [c[2] for c in CONCEPTS if c[0] not in HEAD and best[c[0]][0] < 5])
    for m in ("claude-opus-5-5", "claude-sonnet-5-5"):
        T = defaultdict(Counter); claim = defaultdict(Counter)
        for a in (x for x in A if x["model"] == m):
            c, t = a["id"], norm(a["answer"]["term"]); d = head_match(c, t) or ("spelling" in sys.argv and spelled(c, t)); s = sites(c, t) if t else 0
            k = "both" if d and s >= 5 else "dict only" if d else "web only" if s >= 5 else "neither"
            T[a["group"]][k] += 1; claim[a["answer"]["usage"]][k] += 1
        tot = sum(T.values(), Counter()); print("\n", m, dict(tot), "supported", 450 - tot["neither"])
        for g in F: print("  ", g, dict(T[g]), "supported", 75 - T[g]["neither"])
        for u in claim: print("   says", u, dict(claim[u]))
        print("   same term 3 times:", sum(len({key(norm(x["answer"]["term"])) for x in A if x["model"] == m and x["id"] == c[0]}) == 1 for c in CONCEPTS))
    if "pairs" in sys.argv:
        for cid, g, en, _ in CONCEPTS:
            s = defaultdict(Counter)
            for a in A:
                if a["id"] == cid: s[norm(a["answer"]["term"])][a["model"][7]] += 1
            print(cid, en, "| dict", "/".join(HEAD.get(cid, ["-"])), *(f"({sites(cid, h):.0f})" for h in HEAD.get(cid, [])), "| best", best[cid][1], round(best[cid][0]), "|",
                  " ; ".join(f"{t}{'*' if head_match(cid, t) else ''} o{v['o']}s{v['s']} {sites(cid, t):.0f}" for t, v in s.items()))
    if "more" in sys.argv:
        main = defaultdict(set); other = defaultdict(set)
        for a in A:
            main[a["id"]].add(norm(a["answer"]["term"])); other[a["id"]] |= {norm(x) for x in a["answer"]["other_terms"]}
        raw = lambda c: max((R[(c, t)]["somali_sites"] for t in {norm(h) for h in HEAD.get(c, [])} | main[c] if t != EN[c]), default=0)
        K = {c[0]: "in use" if best[c[0]][0] >= 5 else "common word, science meaning not seen" if raw(c[0]) >= 20 else "word itself hardly found" for c in CONCEPTS}
        print("\nstate by field", {g: dict(Counter(K[c[0]] for c in CONCEPTS if c[1] == g)) for g in F})
        for s in set(K.values()) - {"in use"}: print(" ", s, [c[2] for c in CONCEPTS if K[c[0]] == s])
        ok = lambda c: any(f(c) for n, f in avail.items() if n not in ("dictionary",))
        print("in any corpus", sum(ok(c[0]) for c in CONCEPTS), "any source", sum(ok(c[0]) or c[0] in HEAD for c in CONCEPTS), "none:", [c[2] for c in CONCEPTS if not ok(c[0]) and c[0] not in HEAD])
        print("dictionary only:", [c[2] for c in CONCEPTS if c[0] in HEAD and not ok(c[0])])
        for m in ("claude-opus-5-5", "claude-sonnet-5-5"):
            g = [c for c in HEAD if any(a["model"] == m and a["id"] == c and head_match(c, norm(a["answer"]["term"])) for a in A)]
            print(m, "gives a dictionary word at least once for", len(g), "of", len(HEAD))
        print("no main answer is the dictionary word; (x) = not in their other terms either:")
        for c in CONCEPTS:
            if c[0] in HEAD and not any(head_match(c[0], t) or spelled(c[0], t) for t in main[c[0]]):
                print("  ", c[2], HEAD[c[0]], "" if any(head_match(c[0], t) for t in other[c[0]]) else "(x)")
        for lo in (3, 5, 10, 20):
            print("cut", lo, "concepts in use", sum(best[c][0] >= lo for c in best), {m[7]: sum(1 for a in A if a["model"] == m and (head_match(a["id"], norm(a["answer"]["term"])) or sites(a["id"], norm(a["answer"]["term"])) >= lo)) for m in ("claude-opus-5-5", "claude-sonnet-5-5")})
