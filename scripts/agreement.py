"""How much the sources agree, term by term. Every corpus gets the same test: the term was seen with
the concept's meaning in at least one sampled sentence (a lower bound for very common words)."""
import json
from collections import defaultdict
from analyze_science import A, CONCEPTS, EN, ENGLISH, HEAD, head_match, key, norm, terms, yes
from concepts import RESULTS
CORP = {"web": "FineWeb-2", "somaliweb_v1": "SomaliWeb v1", "wikipedia": "Wikipedia", "qor": "Qor"}
F = list(dict.fromkeys(c[1] for c in CONCEPTS))
MOD = {"opus": "claude-opus-5-5", "sonnet": "claude-sonnet-5-5"}
G = {m: defaultdict(list) for m in MOD}
for a in A:
    for m, full in MOD.items():
        if a["model"] == full: G[m][a["id"]].append(norm(a["answer"]["term"]))
# every confirmed spelling key per corpus and concept
CK = {s: {c[0]: {key(t) for t in terms[c[0]] if yes(c[0], t, s)[0]} for c in CONCEPTS} for s in CORP}
def in_col(cid, t, col):
    if col == "dictionary": return head_match(cid, t)
    if col in MOD: return key(t) in {key(x) for x in G[col][cid]}
    return key(t) in CK[col][cid]
COLS = ["dictionary", "opus", "sonnet", "web", "somaliweb_v1", "wikipedia", "qor"]
out = {"agreement": {}, "coverage": {}}
for m in MOD:
    n = [(c[0], t) for c in CONCEPTS for t in G[m][c[0]]]
    out["agreement"][m] = {col: [sum(in_col(c, t, col) for c, t in n), len(n)] for col in COLS if col != m}
out["agreement"]["dictionary"] = {col: [sum(any(in_col(c, norm(h), col) for h in HEAD[c]) for c in HEAD), len(HEAD)] for col in COLS if col != "dictionary"}
for g in F:
    ids = [c[0] for c in CONCEPTS if c[1] == g]
    out["coverage"][g] = {"dictionary": sum(i in HEAD for i in ids), **{s: sum(bool(CK[s][i]) for i in ids) for s in CORP}}
    for m in MOD:
        L = [(i, t) for i in ids for t in G[m][i]]
        out["coverage"][g][m + "_dict"] = [sum(head_match(i, t) for i, t in L), len(L)]
        out["coverage"][g][m + "_any"] = [sum(head_match(i, t) or any(in_col(i, t, s) for s in CORP) for i, t in L), len(L)]
(RESULTS / "agreement.json").write_text(json.dumps(out, indent=1))
for r, v in out["agreement"].items(): print(r, {k: f"{x}/{n}={100*x/n:.0f}%" for k, (x, n) in v.items()})
for g, v in out["coverage"].items(): print(g, v)
print({s: sum(v[s] for v in out["coverage"].values()) for s in ["dictionary", *CORP]}, {k: sum(v[k][0] for v in out["coverage"].values()) for k in ("opus_dict","opus_any","sonnet_dict","sonnet_any")})
same=sum(bool({key(t) for t in G["opus"][c[0]]} & {key(t) for t in G["sonnet"][c[0]]}) for c in CONCEPTS); print("models share a term on", same, "of 150")
