"""One-page sheet: every concept, the dictionary word, each model's words, and the word confirmed in each corpus."""
import html, json, sys
from collections import Counter, defaultdict
from pathlib import Path
from agreement import A, CONCEPTS, CORP, HEAD, MOD, head_match, in_col, key, norm, terms, yes
from concepts import RESULTS
from science_refs import SPELLING
e = html.escape
NAME = {"biology": "Biology", "chemistry": "Chemistry", "physics": "Physics", "maths": "Maths", "earth": "Earth and space", "medicine": "Medicine"}
ans = defaultdict(list)
for a in A: ans[a["model"], a["id"]].append(norm(a["answer"]["term"]))
def inside(cid, t):
    """The dictionary word appears inside a longer answer. Shown, not counted."""
    w = [key(x) for x in t.split()]
    return any(w[j:j + len(k)] == k for h in HEAD.get(cid, []) for k in [[key(x) for x in norm(h).split()]] for j in range(len(w)))
def mark(cid, t): return "✓ " if head_match(cid, t) else "≈ " if t in SPELLING.get(cid, []) else "+ " if inside(cid, t) else ""
tot = Counter(); rows = []; last = None
for cid, g, en, *_ in CONCEPTS:
    if g != last: rows.append(f'<tr class="g" data-g="{g}"><th colspan="9" scope="colgroup">{NAME[g]}</th></tr>'); last = g
    heads = HEAD.get(cid, []); cells = []; any_model = 0
    tot["dictionary"] += bool(heads)
    for m, full in MOD.items():
        out = []
        for t, n in Counter(ans[full, cid]).most_common():
            hit = head_match(cid, t); k = mark(cid, t); tot[m + '_inside'] += n * (k == '+ ')
            tot[m] += n * hit; any_model += hit
            out.append(f'<span class="{"y" if hit else "v" if k else "n"}">{k}{e(t)}<i>{n}/3</i></span>')
        cells.append(f"<td>{''.join(out)}</td>")
    for s in CORP:
        ok = sorted((t for t in terms[cid] if yes(cid, t, s)[0]), key=lambda t: -yes(cid, t, s)[0] / yes(cid, t, s)[1])
        tot[s] += bool(ok); d = [t for t in ok if head_match(cid, t)]
        if d: tot[s + "_dict"] += 1; cells.append(f'<td><span class="y">✓ {e(d[0])}</span></td>')
        elif ok: cells.append(f'<td><span class="{"v" if mark(cid, ok[0]) else "o"}">{mark(cid, ok[0])}{e(ok[0])}</span></td>')
        else: cells.append('<td class="z">none</td>')
    state = "none" if not heads else "match" if any_model else "miss"
    rows.append(f'<tr data-g="{g}" data-s="{state}" data-en="{e(en)}"><th scope="row">{e(en)}</th><td class="d">{"<br>".join(map(e, heads)) or "<em>no word</em>"}</td>{"".join(cells)}'
                f'<td><input type="checkbox" aria-label="Mark {e(en)} as wrong"></td></tr>')
J = json.loads((RESULTS / "agreement.json").read_text())
assert tot["opus"] == J["agreement"]["opus"]["dictionary"][0] and tot["sonnet"] == J["agreement"]["sonnet"]["dictionary"][0]
for s in ["dictionary", *CORP]: assert tot[s] == sum(v[s] for v in J["coverage"].values()), s
for s in CORP: assert tot[s + "_dict"] == J["agreement"]["dictionary"][s][0], s
states = Counter(r.split('data-s="')[1].split('"')[0] for r in rows if "data-s" in r); print(dict(tot), dict(states))
page = f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>150 science concepts: word by word</title>
<style>
body{{margin:0;background:#fff;color:#171715;font:15px/1.4 system-ui,sans-serif}} main{{padding:28px 24px 60px;max-width:1360px;margin:auto}}
h1{{font-size:26px;line-height:1.2;margin:0 0 8px}} p{{margin:0 0 8px;max-width:75ch}} .key span{{margin-right:18px;white-space:nowrap}}
.bar{{display:flex;flex-wrap:wrap;gap:16px;align-items:center;margin:18px 0 12px}} select{{font:inherit;padding:6px 8px;border:1px solid #8f8b83;border-radius:3px;background:#fff;color:inherit}}
.wrap{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;min-width:1060px}}
th,td{{text-align:left;vertical-align:top;padding:7px 10px 7px 0;border-bottom:1px solid #e4e2dd;overflow-wrap:anywhere}} thead th{{border-bottom:2px solid #171715}}
thead small{{display:block;font-weight:400;color:#5f5b54}} tbody th{{font-weight:600;width:12%}} thead th:last-child{{white-space:nowrap}} .d{{min-width:118px}} .g th{{padding-top:24px;font-size:18px;color:#0f6b5c}}
.d{{font-weight:600}} em{{font-weight:400;font-style:normal;color:#5f5b54}} td span{{display:block}} .y{{color:#0b574b;font-weight:600}} .v{{color:#0b574b}} .n,.o{{color:#171715}} i{{font-style:normal;font-weight:400;color:#5f5b54;font-size:13px;margin-left:6px}}
td .y{{background:#e3f0ec;border-radius:3px;padding:0 5px;margin-left:-5px;width:fit-content}} .z{{color:#5f5b54}} input{{width:18px;height:18px;accent-color:#0f6b5c}} tr:has(input:checked){{background:#fbf1e2}}
#bad{{margin:0 0 12px;padding:10px 12px;background:#fbf1e2;border-radius:3px}} [hidden]{{display:none!important}}
@media print{{.bar,#bad{{display:none}}}}
</style><main>
<h1>150 science concepts, word by word</h1>
<p>Only ✓ counts as a match. The dictionary (Qaamuuska Af-Soomaaliga, 2012) has a word for {tot["dictionary"]} of 150. Opus gave that word in {tot["opus"]} of 450 answers, Sonnet in {tot["sonnet"]} of 450.</p>
<p class="key"><span><b class="y">✓ green</b>: same as the dictionary</span> <span><b>≈</b>: same borrowed word, spelled differently</span> <span><b>+</b>: dictionary word inside a longer phrase</span> <span><b>2/3</b>: given in 2 of 3 answers</span> <span><b>none</b>: not seen with this meaning in our sample</span></p>
<p>In the four datasets, a word without a mark is a different word that was seen with the science meaning. Claude matched and judged these words, and some of those look doubtful, so tick any row that is wrong.</p>
<div class="bar"><label>Field <select id="f"><option value="">All</option>{"".join(f'<option value="{k}">{v}</option>' for k, v in NAME.items())}</select></label>
<label>Show <select id="s"><option value="">All 150</option><option value="match">A model gave the dictionary word ({states["match"]})</option><option value="miss">Neither model gave it ({states["miss"]})</option><option value="none">No dictionary word ({states["none"]})</option></select></label><span id="c" aria-live="polite"></span></div>
<p id="bad" hidden></p>
<div class="wrap"><table><thead><tr><th scope="col">Concept</th><th scope="col">Dictionary</th><th scope="col">Opus 5.5<small>3 answers</small></th><th scope="col">Sonnet 5.5<small>3 answers</small></th><th scope="col">FineWeb-2<small>public web</small></th><th scope="col">SomaliWeb v1<small>our web data</small></th><th scope="col">Wikipedia<small>public web</small></th><th scope="col">Qor<small>community</small></th><th scope="col">Wrong?</th></tr></thead><tbody>
{chr(10).join(rows)}
</tbody></table></div></main>
<script>
const $=q=>document.querySelector(q),R=[...document.querySelectorAll('tr[data-s]')],G=[...document.querySelectorAll('tr.g')];
function show(){{let n=0;R.forEach(r=>{{r.hidden=($('#f').value&&r.dataset.g!==$('#f').value)||($('#s').value&&r.dataset.s!==$('#s').value);n+=!r.hidden}});G.forEach(g=>g.hidden=!R.some(r=>!r.hidden&&r.dataset.g===g.dataset.g));$('#c').textContent=n+' concepts'}}
function mark(){{const b=R.filter(r=>r.querySelector('input').checked).map(r=>r.dataset.en);$('#bad').hidden=!b.length;$('#bad').textContent='Marked wrong, copy this to Claude: '+b.join(', ')}}
$('#f').onchange=$('#s').onchange=show;document.querySelector('tbody').onchange=mark;show();
</script></html>'''
Path(sys.argv[1]).write_text(page)
