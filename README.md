# Somali science terms: do AI models and Somali sources use the same words?

We took 150 science concepts and checked which Somali word each source gives: a Somali dictionary,
four text collections, and two Claude models (Opus 5.5 and Sonnet 5.5).

By [Unkad Labs](https://unkad.com), an independent Somali AI research lab.

**Opus gave the dictionary's word in 63% of its answers, Sonnet in 49%.** The dictionary has a word
for 135 of the 150 concepts, so 90% is the most a model could match.

![Agreement between the models, the dictionary and four text collections](figure/fig-science-agreement-en.png)

Full findings and limits: [results/science/REPORT.md](results/science/REPORT.md).
The plan, committed before any data: [PLAN-SCIENCE.md](PLAN-SCIENCE.md).

## Read this before quoting a number

- No native speaker has checked the dictionary matches or the meanings yet. Claude did both, and
  Claude Opus is also one of the models tested.
- One dictionary, two models from one company, 3 answers per concept.
- A different word is not always a wrong word. Counting loanwords spelled differently, Opus is 68%
  and Sonnet 57%.
- Somali text in `figure/` is a draft.

Corrections from Somali speakers are welcome: open an issue.

## An earlier, smaller study

The repo also holds a 60-concept run on AI and computing words, done first:
[PLAN.md](PLAN.md) and [results/REPORT.md](results/REPORT.md). Every script runs on that list by
default, and on the 150 science concepts with `SET=science`.

## Scripts, in the order they run

| Script | What it does |
|---|---|
| `scripts/get_data.sh` | Downloads SomaliWeb v1, Qor and the dictionary text |
| `scripts/concepts.py`, `concepts_science.py` | The two concept lists |
| `scripts/ask_models.py` | Asks both models for each term, 3 times. **Costs money** (about $2.40 for science) |
| `scripts/mine_glosses.py` | Finds Somali words written beside an English term in brackets |
| `scripts/wikidata.py` | Somali labels on Wikidata (first study only) |
| `scripts/count_terms.py`, `corpora.py` | Counts every candidate term in every text collection |
| `scripts/dictionary.py` | Splits the dictionary text into headwords |
| `scripts/science_refs.py` | The dictionary word for each concept, matched by reading the definitions |
| `scripts/judge_meaning.py` | Asks Opus whether a word carries the science meaning in real sentences. **Costs money** (about $9.20) |
| `scripts/analyze_science.py` | Tables by field and source |
| `scripts/agreement.py` | Writes `results/science/agreement.json`, the numbers in the figure |
| `scripts/make_sheet.py` | Word-by-word sheet to check by eye |
| `scripts/analyze.py`, `report_tables.py`, `robustness.py`, `flags.py`, `check_english.py` | Tables and checks, first study |
| `figure/figure-science-agreement.tsx` | Draws the figure in English and Somali |

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
scripts/get_data.sh
export ANTHROPIC_API_KEY=...        # your own key; never commit it
export SET=science
.venv/bin/python scripts/ask_models.py
.venv/bin/python scripts/mine_glosses.py
.venv/bin/python scripts/count_terms.py
.venv/bin/python scripts/judge_meaning.py
.venv/bin/python scripts/analyze_science.py
.venv/bin/python scripts/agreement.py
```

A new run asks the models again, so its numbers will differ a little from ours. In our run a $9 limit
stopped the meaning check 56 terms early, and Claude read those in the session instead.

The figure can be redrawn without any of that, from the saved numbers. Put Literata Regular and Bold
(Google Fonts) in `figure/fonts/`, then:

```bash
cd figure && npm install && npm run figure
```

## Data

Nothing in `data/` is committed. That means our saved model answers, the sampled web sentences and
the dictionary text are not here.

| Source | Kind | Where |
|---|---|---|
| Qor, v0.4.0 | consented community writing, 3,629 sentences | [unkadlabs/qor-af-soomaali](https://huggingface.co/datasets/unkadlabs/qor-af-soomaali) |
| SomaliWeb v1 | web text, collected by us | [khaledyusuf44/somaliweb-v1](https://huggingface.co/datasets/khaledyusuf44/somaliweb-v1) |
| FineWeb-2, Somali | public web text | [HuggingFaceFW/fineweb-2](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2), `som_Latn` |
| Somali Wikipedia | public web text | a cleaned dump, one paragraph per line |
| Somali dictionary | reference | see below |

Web text and Qor are counted separately and never merged. SomaliWeb v1 and FineWeb-2 overlap.

For FineWeb-2 and Wikipedia, set `WEB_DATA` to a folder holding `web/fineweb2/0.parquet` and
`sowiki_clean.txt`.

## The dictionary

*Qaamuuska Af-Soomaaliga*, edited by Annarita Puglielli and Cabdalla Cumar Mansuur, Roma TrE-Press,
Rome, 2012. ISBN 978-88-97524-02-1. http://hdl.handle.net/2307/2621

The university archive lists it as CC BY-NC-ND 3.0 Italy. We quote single words and cite the book.
Its text is not in this repo, and the licence below does not cover it. `PLAN.md` gives the licence
shown on the Hugging Face copy (CC BY 4.0); we follow the archive instead.

## Licence

Code and our own results: [Apache 2.0](LICENSE).
