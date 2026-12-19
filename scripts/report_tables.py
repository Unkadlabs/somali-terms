"""Write results/tables.md: the term list per concept and the model scores."""
from analyze import *
import io
o = io.StringIO()
P = lambda *a: print(*a, file=o)
SC = {"opus": "Opus 5.5", "sonnet": "Sonnet 5.5"}
P("# Tables\n\nSites = different websites in FineWeb-2 Somali. Somali-focused = sites where at least 20% of 20+ pages mention Somali places or people.\n")
P("## What the models answered\n")
P("Their three answers per concept, with Somali-focused sites / all sites. `!` = the text samples show another meaning.\n")
P("| Concept | Opus 5.5 | Sonnet 5.5 |\n|---|---|---|")
def cell(cid, m):
    c = Counter(norm(a["answer"]["term"]) for a in ans if m in a["model"] and a["id"] == cid)
    return "<br>".join((f"{t} ×{n} ({row[(cid,t)]['somali_sites']}/{row[(cid,t)]['fw2_sites']}){' !' if (cid,t) in OTHER_MEANING else ''}" if t else f"(no term) ×{n}") for t, n in c.most_common())
for cid, g, en, _ in CONCEPTS: P(f"| {en} | {cell(cid,'opus')} | {cell(cid,'sonnet')} |")
ORDER = ["established", "in use", "rare", "not found", "other meaning", "no term given"]
P("\n## Scores on Somali-focused sites (answers, 3 per concept)\n")
P("| Model | Group | " + " | ".join(ORDER) + " |\n|---|---|" + "--:|" * len(ORDER))
claims = {}
for m in SC:
    tab, cl = defaultdict(Counter), defaultdict(Counter)
    for a in (x for x in ans if m in x["model"]):
        t = norm(a["answer"]["term"]); k = (a["id"], t)
        lv = "no term given" if not t else "other meaning" if k in OTHER_MEANING else LEVEL(row[k]["somali_sites"])
        tab[a["group"]][lv] += 1; cl[a["answer"]["usage"]][lv] += 1
    claims[m] = cl
    for g in ("ai", "computing", "science", "control"): P(f"| {SC[m]} | {g} | " + " | ".join(str(tab[g][x]) for x in ORDER) + " |")
P("\n## What the models said about how used the term is\n")
P("| Model | It said | " + " | ".join(ORDER) + " |\n|---|---|" + "--:|" * len(ORDER))
for m in SC:
    for u in ("widely_used", "sometimes_used", "rarely_used", "my_own_suggestion", "no_term"):
        P(f"| {SC[m]} | {u.replace('_',' ')} | " + " | ".join(str(claims[m][u][x]) for x in ORDER) + " |")
P("\n## AI terms, every candidate seen on at least one site\n")
P("| Concept | Term | Somali-focused sites | All sites | SomaliWeb v1 docs | Wikipedia | Qor sentences |\n|---|---|--:|--:|--:|--:|--:|")
for cid, g, en, _ in CONCEPTS:
    if g != "ai" or cid == "a10": continue
    for r in sorted((r for r in C["rows"] if r["id"] == cid and r["fw2_sites"]), key=lambda r: (-r["somali_sites"], -r["fw2_sites"]))[:8]:
        P(f"| {en} | {r['term']} | {r['somali_sites']} | {r['fw2_sites']} | {r['v1_docs']} | {r['wiki']} | {r['qor']} |")
(ROOT / "results/tables.md").write_text(o.getvalue())
print(o.getvalue())
