# Question overlap across ten MTEB tasks

[Audit overview](../README.md) · [Results by task](#question-results-by-evaluation-set) · [Examples](#examples-from-the-question-review)

## What counts as a question match?

One [RuBQ question](rubq/matches.md) illustrates both kinds of overlap. The Russian question *Столицей какой страны является Баку?* asks *Baku is the capital of which country?* Two English training questions matched it.

| Training question | Review decision | Reason |
|---|---|---|
| Baku is the capital of which country? | Equivalent question | Both give the city and ask for the country. |
| What is the capital city of Azerbaijan? | Shared fact | The training question gives the country and asks for the city. |

This example contributes two matching pairs but only one evaluation question. It counts once in each results column below.

An **equivalent question** asks for the same information about the same subject. Translations, paraphrases and indirect clues can qualify. **Any overlap** also includes reversed questions and cases where a training question, answer or supporting passage supplies the requested fact. A shared topic or name alone is insufficient.

## Question results by evaluation set

Percentages use all evaluation questions in each task as the denominator. The rightmost column includes every question in the equivalent column.

| MTEB task | Questions | Equivalent question | Any overlap |
|---|---:|---:|---:|
| [RuBQReranking](rubq/README.md) | 1,551 | 89 (5.74%) | 139 (8.96%) |
| HotpotQAHardNegatives | 1,000 | 24 (2.40%) | 47 (4.70%) |
| HotpotQA-PLHardNegatives | 1,000 | 23 (2.30%) | 40 (4.00%) |
| VoyageMMarcoReranking | 2,048 | 13 (0.63%) | 36 (1.76%) |
| SyntecReranking | 100 | 1 (1.00%) | 1 (1.00%) |
| AlloprofReranking | 2,316 | 2 (0.09%) | 17 (0.73%) |
| [WikipediaRerankingMultilingual](wikipedia/README.md) | 24,000 | 25 (0.10%) | 110 (0.46%) |
| T2Reranking | 5,908 | 1 (0.02%) | 2 (0.03%) |
| StackOverflowDupQuestions | 2,992 | 0 | 0 |
| AskUbuntuDupQuestions | 361 | 0 | 0 |
| **All ten tasks** | **41,276** | **178 (0.43%)** | **392 (0.95%)** |

The unit is a question within a task and language. Wikipedia IDs repeat across its 16 languages. The English and Polish HotpotQA tasks share 35 matched IDs, so their 47 and 40 matches correspond to 52 distinct underlying IDs. The table counts each language version separately.

These are observed matches among the candidates reviewed. Retrieval and screening can miss examples, including on tasks with zero matches. The Wikipedia question review included an additional check of supporting evidence. The independent passage reviews for [Wikipedia](wikipedia/passages/README.md) and [eight other tasks](passage_review/README.md) are reported separately.

## Examples from the question review

English translations or aligned English questions appear below the originals. The links lead to the paired examples and supporting evidence.

| Evaluation question | Training question | What overlaps |
|---|---|---|
| [Wikipedia · Norwegian](../matches.md#pair-4)<br>Hva var navnet på byen som ble bygget for anleggsarbeiderne ved Hooverdammen?<br>*What was the name of the city that was built for the construction workers at Hoover Dam?* | Which town, later a city, was created to house the workers of the Hoover Dam project? | Both ask for the town built to house workers, **Boulder City**. |
| [HotpotQA · Polish](mteb_review/questions_only.md#hotpotqa-plhardnegatives)<br>Jeep Cherokee był pierwotnie sprzedawany jako wariant modelu Jeepa produkowanego w jakich latach?<br>*The Jeep Cherokee was originally sold as a variant of a Jeep model produced during what years?* | Jeep Cherokee was a variant of a popular car that was sold between what years ? | Both ask for the production period of the original model. |
| [Wikipedia · Bengali](../matches.md#pair-24)<br>সুইজারল্যান্ডে কতটি ক্যান্টন রয়েছে?<br>*How many cantons are there in Switzerland?* | What country is composed of 26 cantons? | The training question supplies the number, **26**, and asks for the country. |
| [Wikipedia · Dutch](../matches.md#pair-68)<br>Wie was de eerste gymnast die een perfecte 'tien' behaalde op de Olympische Spelen?<br>*Who was the first gymnast to score a perfect ten at the Olympic Games?* | Who was the husband of the first olympic gymnast to be awarded a perfect score of 10.0? | The training passage identifies **Nadia Comăneci** as an intermediate step toward naming her husband. |

## How the question review worked

1. **Retrieve candidates.** We grouped the published training examples into 136,977 distinct questions after text normalization. For each evaluation question, Qwen3-Embedding-8B and KaLM-Embedding-Gemma3-12B each retrieved five training questions. We combined their lists and removed duplicate pairs.
2. **Screen pairs.** On nine tasks, Bison scored 144,900 pairs. The review covered all 2,984 pairs labeled `SAME` and 833 labeled `UNCERTAIN`. On Wikipedia, the review covered all 4,324 pairs that either Qwen or Bison labeled `SAME`, plus 138 sampled uncertain pairs.
3. **Check the relationship.** We compared what each question asks, then checked training answers and selected passages for shared facts. The Wikipedia review also examined candidates from an earlier [Luna screening](../matches.md). The final lists contain 487 matching pairs across 392 evaluation questions.

## Review the evidence and reproduce the audit

| Scope | Examples and decisions | Method and commands |
|---|---|---|
| Wikipedia, 16 languages | [Equivalent questions](wikipedia/Equivalent.md) · [Shared facts](wikipedia/facts.md) · [Luna review](wikipedia/luna_review.md) · [Combined CSV](wikipedia/combined.csv) | [Data preparation](reproduce.md) · [Question retrieval and judging](decontaminator.md) · [Review procedure](wikipedia/README.md) |
| Nine other tasks | [350 pairs side by side](mteb_review/README.md) · [Training evidence](mteb_review/shortlist.csv) · [All 3,817 decisions](mteb_screen_144877.csv) | [Datasets, splits and commands](mteb.md) |
| RuBQ detail | [199 pairs with translations](rubq/matches.md) · [Source references](rubq/matches.csv) | [RuBQ review](rubq/README.md) |

For the Wikipedia combined CSV, filter on `retained_pair=True` to reproduce the 137 retained pairs. The [run history](README.md) records the earlier lexical and embedding experiments.
