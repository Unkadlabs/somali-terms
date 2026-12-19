"""Put the counts, the model answers and the reference sources side by side."""
import json, re, sys
from collections import Counter, defaultdict
from concepts import CONCEPTS
from count_terms import norm, ROOT

LEVEL = lambda s: "established" if s >= 20 else "in use" if s >= 5 else "rare" if s >= 1 else "not found"
try:
    from flags import OTHER_MEANING   # (id, term) whose samples show another meaning; filled after reading
except ImportError:
    OTHER_MEANING = {}

C = json.loads((ROOT / "data/counts.json").read_text())
row = {(r["id"], r["term"]): r for r in C["rows"]}
ans = [json.loads(l) for l in (ROOT / "data/answers.jsonl").read_text().splitlines()]
name = {c[0]: c[2] for c in CONCEPTS}; group = {c[0]: c[1] for c in CONCEPTS}

def level(cid, t):
    if (cid, t) in OTHER_MEANING: return "other meaning"
    return LEVEL(row[(cid, t)]["fw2_sites"])

if __name__ == "__main__":
    if "terms" in sys.argv:
        for cid, g, en, _ in CONCEPTS:
            rs = sorted((r for r in C["rows"] if r["id"] == cid), key=lambda r: -r["fw2_sites"])
            print(f"\n{cid} {en}")
            for r in rs[:9]:
                src = ",".join(sorted({s.split(':')[0][0] + (s.split(':')[1][0].upper() if ':' in s else '') for s in r["from"]}))
                print(f"   {r['term'][:38]:38} sites {r['fw2_sites']:6} fw2 {r['fw2_docs']:7} v1 {r['v1_docs']:7} wiki {r['wiki']:5} qor {r['qor']:4}  [{src}]{'  OTHER MEANING' if (cid,r['term']) in OTHER_MEANING else ''}")
    for m in ("claude-opus-5-5", "claude-sonnet-5-5"):
        tab, claim, english = defaultdict(Counter), defaultdict(Counter), Counter()
        for a in (x for x in ans if x["model"] == m):
            t = norm(a["answer"]["term"])
            lv = "no term given" if not t else level(a["id"], t)
            tab[a["group"]][lv] += 1; claim[a["answer"]["usage"]][lv] += 1
            if t and t == norm(a["en"]): english[a["group"]] += 1
        print("\n==", m); 
        for g in tab: print("  ", g, dict(tab[g]), "| English word given:", english[g])
        for u in claim: print("   says", u, dict(claim[u]))
        same = sum(1 for c in CONCEPTS if len({norm(x["answer"]["term"]) for x in ans if x["model"] == m and x["id"] == c[0]}) == 1)
        print("   same term all 3 times:", same, "of 60")
