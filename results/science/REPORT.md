# Somali science terms: what exists, and do Opus and Sonnet know it?

Unkad Labs, 19 December 2026. Plan and scoring: `PLAN-SCIENCE.md`, committed before any data.
Full tables: `tables.txt`. 150 school-science concepts, 25 per field. 900 model answers.

## Where a Somali term was found (concepts out of 25)

| Field | Somali dictionary | Somali websites, in use | SomaliWeb v1 | Wikipedia | Qor |
|---|--:|--:|--:|--:|--:|
| Biology | 21 | 18 | 22 | 22 | 5 |
| Chemistry | 23 | 12 | 21 | 20 | 4 |
| Physics | 24 | 18 | 18 | 18 | 9 |
| Maths | 22 | 16 | 22 | 21 | 6 |
| Earth and space | 22 | 21 | 21 | 23 | 15 |
| Medicine | 23 | 25 | 25 | 21 | 8 |
| **All 150** | **135** | **110** | **129** | **125** | **47** |

The columns use different tests. Dictionary: a headword defined with this meaning. Somali
websites: the meaning on an estimated 5 or more Somali-focused sites in FineWeb-2. The other three:
the meaning confirmed in at least one of up to 6 sentences per term. SomaliWeb v1 and FineWeb-2
overlap. Qor is consented community text, 3,629 sentences, and nobody was asked to write about science.

## How often the models gave a supported term

Supported means the dictionary has it for that concept, or Somali websites use it that way.

| Field (75 answers each) | Opus 5.5 | Sonnet 5.5 |
|---|--:|--:|
| Biology | 51 | 45 |
| Chemistry | 55 | 33 |
| Physics | 54 | 52 |
| Maths | 64 | 49 |
| Earth and space | 55 | 45 |
| Medicine | 70 | 62 |
| **All 450** | **349 (78%)** | **286 (64%)** |

## The dictionary

*Qaamuuska Af-Soomaaliga*, edited by Annarita Puglielli and Cabdalla Cumar Mansuur, Centro Studi
Somali, Universita degli Studi Roma Tre. Roma TrE-Press, Rome, 2012. ISBN 978-88-97524-02-1.
Archive record: http://hdl.handle.net/2307/2621 (it lists the publisher as Nuova Cultura; the book's
own copyright page says Roma TrE-Press, which we follow).

We read it from a text copy on Hugging Face, `haajidheere/Somali-Dictionary`, whose page does not name
the book. We identified it by comparing with the archive's letter K file: 97.6% of its 8-word runs
are in our copy, including its printed page number 505. Only letter K was compared.

Licence: the archive gives CC BY-NC-ND 3.0 Italy; the Hugging Face copy says CC BY 4.0. We follow
the archive: cite it, quote single words, and never republish the dictionary text or train on it
without asking the publisher.

## Findings

1. **Somali has science words.** 135 of 150 concepts have a dictionary headword, and 149 of 150
   have a term in at least one source. Only catalyst had none under these tests, and the
   dictionary uses "dedejiye" for it inside the definition of enzyme.
2. **The web covers medicine fully and chemistry least.** 25 of 25 against 12 of 25.
3. **The models follow the web more than the dictionary.** Where the dictionary has a word, Opus
   gave it at least once for 101 of 135 concepts and Sonnet for 83. For 23 concepts neither
   model's main answer was the dictionary word in any spelling. Examples: isku-god (isotope),
   keynaan (velocity), bah-cadceed (solar system), wahsi (inertia), dabar (chemical bond).
4. **Opus is ahead of Sonnet,** most of all in chemistry (55 against 33 of 75).
5. **Confident and unsupported happens.** Of answers called "widely used", 18 of 229 from Opus
   and 32 of 228 from Sonnet had no support. Sonnet once gave "murqaan" for muscle; on the
   web that word is the high from khat.

The three expectations written beforehand held: medicine best and chemistry worst (maths was second
worst), the dictionary ahead of the web in chemistry, physics and maths, and Opus ahead of Sonnet.

## Agreement between sources

Added after the results, for the research figure. Data: `agreement.json`, made by `scripts/agreement.py`.
Each row: of the terms that source gives, the share also found in the other source.

| | Dictionary | FineWeb-2 | SomaliWeb v1 | Wikipedia | Qor | Opus | Sonnet |
|---|--:|--:|--:|--:|--:|--:|--:|
| Opus (450 answers) | 63% | 70% | 69% | 69% | 23% | | 67% |
| Sonnet (450 answers) | 49% | 61% | 58% | 57% | 23% | 61% | |
| Dictionary (135 concepts) | | 77% | 75% | 71% | 24% | 75% | 61% |

Here every corpus gets one test: the meaning was confirmed in at least one sampled sentence. That is
why FineWeb-2 covers 129 concepts here and 110 under the stricter 5-site test above. The dictionary has no
headword for 15 concepts, so 90% is the most a model can match. Counting loanword spellings,
Opus is 68% and Sonnet 57%. The dictionary row counts a concept if any one of its headwords, or
any of a model's 3 answers, matches, so it is not the same measure as the model rows.

## Limits

- **"Not in use" does not mean missing.** Of the 40 concepts below the line, 26 are cases where the
  word is common but none, or almost none, of 10 random sentences had the science meaning: xoog (force), cadaadis
  (pressure), awood (power). In the other 14 the word itself is hardly found on Somali sites,
  for example ion, neutron, isotope.
- **"Not supported" does not mean wrong.** A fair loanword in a different spelling can miss.
  Counting loanword spellings as the dictionary word gives Opus 367 and Sonnet 315 of 450,
  and lifts Sonnet's chemistry from 33 to 50. Part of its gap is spelling.
- A longer phrase that contains the dictionary word is a miss, such as bu'da unugga for bu' (cell
  nucleus). Counting the 9 Opus and 6 Sonnet answers like this moves dictionary matches from 63% to
  65% and from 49% to 50%. Found after the results, while making the word sheet.
- One dictionary, one editorial tradition. A word in it may not be what schools use today.
- Dictionary matches were entered by Claude from the definitions. No native speaker has
  checked them.
- Meaning on the web was judged by Claude Opus 5.5 for 735 terms. A $9 limit stopped it there, so
  the last 56, all in medicine, were read by Claude in the session. 60 of the judgements were
  re-read by Claude: 57 clear agreements, 3 debatable. Opus is also one of the models tested.
- Site estimates come from 10 sentences per term, so single numbers are rough. Moving the line
  to 3, 10 or 20 sites gives 116, 101 or 91 concepts and keeps Opus ahead.
- Web text ends in 2024. Two models from one company, 3 answers each.

## Changes after the plan

- The matcher was extended, before counting, for endings that change the word (cimilo, cimilada).
- Terms the dictionary uses in definitions without a headword are noted, never counted as headwords.
- Spelling differences such as doubled letters are joined when comparing answers with the dictionary.
- The split between "word absent" and "science meaning not seen" was added after seeing results.

Cost: $2.39 for the answers, $9.20 for the meaning check.
