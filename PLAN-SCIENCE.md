# Somali science terms: what exists, and do frontier models know it?

Unkad Labs. Written 19 December 2026, before any model was asked about these concepts and before
any of these terms was counted. It follows the AI/tech run in `PLAN.md`. Seen beforehand: a sample
of the dictionary's science entries, which is why it is a reference here.

## Questions

1. For 150 school-science concepts (25 each in biology, chemistry, physics, maths, earth and
   space, medicine), where is a Somali term available: the Somali dictionary, Qor, SomaliWeb v1,
   Somali Wikipedia, the wider Somali web?
2. Do Claude Opus 5.5 and Claude Sonnet 5.5 give a term that the Somali dictionary or Somali
   writers use?
3. Which fields are best and worst covered?

## Sources

| Source | Layer |
|---|---|
| Qor, released v0.4.0 | consented community text |
| SomaliWeb v1 | our web corpus |
| FineWeb-2 Somali | public web corpus |
| Somali Wikipedia | public web corpus |
| Somali dictionary (Hugging Face, haajidheere) | public reference, about 1,700 entries tagged by science field, defined in Somali |

Web text and Qor are never merged. Overlapping web sources are never added together.

## Models

Same prompt and settings as the first run: 3 answers per concept per model, low effort, no tools.

## Scoring, fixed now

- **In the dictionary:** the term is a headword whose definition matches the concept.
- **In use:** found with the concept's meaning on 5 or more Somali-focused websites in FineWeb-2
  (20+ pages, at least 20% of them naming Somali places or people, not a `so.` mirror).
  Established is 20 or more.
- **Meaning check:** for each term, up to 10 snippets from different Somali-focused sites are
  judged by Claude Opus 5.5 for whether the word carries the concept's meaning there. The site
  count is multiplied by the share judged yes. 60 judgements are re-read as a check.
- **A model answer is supported** if its term is in the dictionary for that concept or in use.
- **A concept is available in a source** when any candidate term passes there.

Candidate terms come from both models, the dictionary, bracketed glosses in web text, and the
English word. Spelling variants count as the same term only if the matcher joins them.

## Expectations

- E1: medicine is the best covered field in web text; chemistry and maths are the worst.
- E2: the dictionary covers more chemistry, physics and maths concepts than the web does.
- E3: Opus has more supported answers than Sonnet.

## Limits known now

The dictionary reflects one editorial tradition and an older school curriculum. The meaning
judge is from the same company as the models tested. A native speaker has the last word.
