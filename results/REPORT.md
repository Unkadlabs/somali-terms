# Which Somali terms exist, and do frontier models know them?

Unkad Labs, 19 December 2026. Plan fixed in `PLAN.md` (commit 918356c) before any data was seen.
All tables: `tables.md`. Checks at other cut-offs: `robustness.txt`.

**Status: draft.** The readings of meaning below are Claude's, from text samples. A native
speaker has not checked them yet.

## Answer

1. **Everyday Somali is fine.** For hospital, school, president, rain and the rest of the
   10 control words, Opus 5.5 gave an established term 30 times out of 30 and Sonnet 5.5
   29 out of 30.
2. **AI vocabulary mostly does not exist yet in text written for Somalis.** Of 22 AI concepts,
   5 have a term found with the right meaning on 5 or more Somali-focused websites: artificial
   intelligence, facial recognition, and the borrowed words algorithm, chatbot and robot.
   For AI safety, AI alignment and generative AI we found no use of any candidate Somali term
   on any Somali-focused site.
3. **The models fill the gap with terms Somalis are not writing.** On the AI concepts, 15 of 66
   Opus answers and 13 of 66 Sonnet answers were terms in use on Somali-focused sites.
4. **What looks like evidence online is mostly machine translation.** "Barashada mashiinka"
   (machine learning) is on 74 websites, 1 of them Somali-focused. "Barashada qoto dheer"
   (deep learning) is on 30, none of them Somali-focused.

## The clearest case: the word for AI itself

| | garaad macmal | sirdoon macmal |
|---|--:|--:|
| Somali-focused websites | 16 | 15 |
| Other websites, nearly all foreign sites with Somali pages | 17 | 142 |
| Documents in Qor using it (released v0.4.0) | 6 | 2 |
| Opus 5.5 answers (of 3) | 0 | 3 |
| Sonnet 5.5 answers (of 3) | 1 | 2 |

Somali sites are split evenly. Foreign sites with translated pages prefer "sirdoon" by about
8 to 1, and the models side with them. The models may have learned it from such pages; this
study does not test that. Qor also has 7 documents with a third form, "garaad gacmeed", which we
found on no website. All of the Qor counts come from a handful of writers.

## Opus against Sonnet

Both gave terms we could not find on Somali-focused sites: 29 of 180 answers for Opus, 41 of 180
for Sonnet. They differ in how they say so. Opus called 25 of its 29 "rarely used" or its own
suggestion. Sonnet called 26 of its 41 "sometimes used" or "widely used".

## Changes made after the plan

- **Somali-focused sites were added after reading samples.** The plan scored by all websites and
  warned that machine translation could mislead. On that planned score, 32 of 66 Opus and 30 of
  66 Sonnet AI answers count as in use, once other meanings are removed. Samples showed most of
  that was translated pages, so the main results use the stricter measure. Both are in `tables.md`.
- A site is Somali-focused when it has 20 or more pages, at least 20% of them mention Somali
  places or people, and it is not a `so.` mirror. We first tried 2 pages and tightened it when
  spam sites got in. The AI findings hold at shares of 10%, 20%, 40% and 60%.
- The dictionary has no English glosses, although its page says it does, so it supplied no terms.
- The matcher was corrected once (it cut "daata" to "daa"). All counts are from after the fix.
- Some answers were marked as having another meaning after reading samples (`scripts/flags.py`).

## Limits

- The web text ends in 2024. Somali AI vocabulary may have moved since.
- Absence here is not proof a term is unused: radio, classrooms, Facebook and TikTok are missing.
- Somali-focused sites also publish translated articles, so even these counts are an upper bound.
- One prompt wording, at low effort, 3 answers per concept, two models from one company.
- The 22 AI concepts were our choice. A different list would give different totals.
- Nothing here says which term is better Somali.
