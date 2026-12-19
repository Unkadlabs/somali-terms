# Which Somali terms exist, and do frontier models know them?

Unkad Labs. Written 19 December 2026, before any model was asked and before any term
was counted. Changes after this commit are listed at the end of `results/REPORT.md`.

## Questions

1. For 60 concepts (22 AI, 16 computing, 12 health and science, 10 everyday controls),
   which Somali terms are really in use in written Somali?
2. When Claude Opus 5.5 and Claude Sonnet 5.5 are asked for the Somali term, is their
   answer one that people use, or one nobody writes?
3. When a model says a term is "widely used", is it?

## Sources, kept separate

| Source | Layer | What it gives |
|---|---|---|
| SomaliWeb v1 (819k documents) | web | document counts |
| FineWeb-2 Somali (1.07M documents) | web | document counts and number of different websites |
| Somali Wikipedia | web | document counts, article-style usage |
| Qor, released v0.4.0 (3,629 sentences) | consented community text | sentence counts |
| Somali-Dictionary (haajidheere, Hugging Face, CC BY 4.0) | reference | terms with English glosses |
| Wikidata Somali labels | reference | terms |

The web sources overlap (SomaliWeb v1 is built from HPLT, CC100 and Wikipedia), so their
counts are never added together. Web text and Qor are never merged.

## Where candidate terms come from

Not only from the models, or the test would be circular:

- both models' answers (main term and alternatives);
- glosses in the web text: what a Somali writer puts directly before or after the English
  term in brackets, for example `... (artificial intelligence)`;
- the dictionary and Wikidata;
- the English word itself, used inside Somali text.

## Asking the models

Each concept is asked 3 times per model, one concept per request, with its meaning, effort
`low`, structured output: main term, up to 4 alternatives, kind (somali / loanword /
new coinage / none), and how widely used the model believes the term is. A model may say no
term exists. No tools and no fallback model.

## Scoring, fixed now

By number of different websites in FineWeb-2 on which the term appears:

| Level | Websites |
|---|---|
| established | 20 or more |
| in use | 5 to 19 |
| rare | 1 to 4 |
| not found | 0 |

Somali endings (the definite article and similar) are allowed for when matching.

## Known limits, stated before running

- Matching finds strings, not meanings. A term that also has an ordinary meaning is flagged
  after reading samples, and is not counted as evidence for the technical meaning.
- Some Somali web pages are machine translations, so a term can be "in use" because a
  translation engine produced it. Counting websites reduces this but does not remove it.
- Absence from these sources does not prove a term does not exist: radio, classrooms and
  social media are not covered.
- Whether a term is good or correct Somali is for native speakers. Nothing here rules on it.
