"""Does the result hold at other cut-offs, and how old is the web text?"""
import json, re
from collections import Counter, defaultdict
from multiprocessing import Pool
import pyarrow.parquet as pq
from corpora import V2, ROOT, site
from count_terms import compile_term
P = V2 / "web/fineweb2/0.parquet"
TS = ["garaad macmal", "sirdoon macmal", "caqli macmal", "barashada mashiinka", "barashada qoto dheer", "shabakad neerfaha"]
SHOW = ["chatbot", "hannaan xisaabeed", "muuqaal been abuur", "aqoonsiga wajiga", "cod been abuur"]
CC = {t: compile_term(t) for t in TS + SHOW}
S = json.loads((ROOT / "data/sites.json").read_text())
def som(share, pages): return {x for x, (t, c) in S.items() if t >= pages and c / t >= share and not x.startswith("so.")}
MAIN = som(.2, 20)
def w(g):
    t = pq.ParquetFile(P).read_row_group(g, columns=["text", "url", "date"])
    yr, hit, ex = Counter(), Counter(), []
    for x, u, d in zip(t["text"], t["url"], t["date"]):
        x, s, y = x.as_py(), site(u.as_py()), str(d.as_py())[:4]
        yr[(s in MAIN, y)] += 1
        low = x.lower()
        for k, (p, lit) in CC.items():
            if lit in low and (m := p.search(x)):
                if k in TS: hit[(k, s in MAIN, y)] += 1
                elif s in MAIN: ex.append((k, s, " ".join(x[max(0, m.start()-70):m.end()+90].split())))
    return yr, hit, ex
if __name__ == "__main__":
    T = json.loads((ROOT / "data/term_sites.json").read_text())
    print("sites holding each term, by rule (share of Somali pages, min pages)")
    for r in [(0, 1), (.1, 20), (.2, 20), (.4, 20), (.6, 20), (.2, 100)]:
        s = som(*r) if r != (0, 1) else set(S)
        print(" ", r, len(s), {t: len(set(T.get(t, {})) & s) for t in TS})
    Y, H, E = Counter(), Counter(), defaultdict(dict)
    with Pool(10) as p:
        for y, h, e in p.imap_unordered(w, range(pq.ParquetFile(P).num_row_groups)):
            Y += y; H += h
            for k, s_, t in e: E[k].setdefault(s_, t)
    print("pages by crawl year, Somali-focused:", {y: n for (a, y), n in sorted(Y.items()) if a})
    for t in TS[:4]: print(" ", t, "Somali-focused", {y: n for (k, a, y), n in sorted(H.items()) if k == t and a}, "| other", {y: n for (k, a, y), n in sorted(H.items()) if k == t and not a})
    for k in SHOW:
        print("\n##", k, len(E[k]))
        for s_, t in list(E[k].items())[:9]: print("  ", s_, "|", t)
