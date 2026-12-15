# Cross-language and semantic contamination in Chopper’s MTEB evaluations

This independent audit compares the [published fine-tuning data](https://huggingface.co/datasets/wiiiktor/chopper_demo) for [Chopper 0.31B](https://huggingface.co/wiiiktor/chopper-0.31B) with evaluation questions and passages from ten MTEB tasks. It looks for questions that recur across languages or paraphrases, and for training examples that supply the answer to a different question.

Across **41,276 evaluation questions**, the review identified **178 with an equivalent training question**. Another **214** shared an answer fact with a training example. Together, these account for **392 questions (0.95%)**.

A separate [passage scan](#passage-overlap-in-english-hotpotqa) found that **604 of 1,000 English HotpotQA questions (60.4%)** have at least one relevant passage that also appears in training after text normalization. The question and passage counts can overlap.

[Reproduce the audit](REPRODUCING.md) · [Planned retraining experiment](docs/retraining.md)

## What counts as a question match?

One [RuBQ question](docs/rubq/matches.md) illustrates both kinds of overlap. The Russian question *Столицей какой страны является Баку?* asks *Baku is the capital of which country?* Two English training questions matched it.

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
| [RuBQReranking](docs/rubq/README.md) | 1,551 | 89 (5.74%) | 139 (8.96%) |
| HotpotQAHardNegatives | 1,000 | 24 (2.40%) | 47 (4.70%) |
| HotpotQA-PLHardNegatives | 1,000 | 23 (2.30%) | 40 (4.00%) |
| VoyageMMarcoReranking | 2,048 | 13 (0.63%) | 36 (1.76%) |
| SyntecReranking | 100 | 1 (1.00%) | 1 (1.00%) |
| AlloprofReranking | 2,316 | 2 (0.09%) | 17 (0.73%) |
| [WikipediaRerankingMultilingual](docs/wikipedia/README.md) | 24,000 | 25 (0.10%) | 110 (0.46%) |
| T2Reranking | 5,908 | 1 (0.02%) | 2 (0.03%) |
| StackOverflowDupQuestions | 2,992 | 0 | 0 |
| AskUbuntuDupQuestions | 361 | 0 | 0 |
| **All ten tasks** | **41,276** | **178 (0.43%)** | **392 (0.95%)** |

The unit is a question within a task and language. Wikipedia IDs repeat across its 16 languages. The English and Polish HotpotQA tasks share 35 matched IDs, so their 47 and 40 matches correspond to 52 distinct underlying IDs. The table counts each language version separately.

These are observed matches among the candidates reviewed. Retrieval and screening can miss examples, including on tasks with zero matches. Wikipedia had an additional review of supporting passages, so coverage differs across tasks.

## Passage overlap in WikipediaRerankingMultilingual

Each question has one relevant passage and eight distractors. We count prior exposure to either as passage contamination. A reranker can move the relevant passage up by scoring a distractor lower. It can also move the relevant passage down by scoring a distractor higher. The overlap alone tells us neither the direction nor the size of any score change.

### Semantic overlap in relevant passages and distractors

Across all 16 languages, **3,120 of 24,000 questions (13.00%)** had a relevant passage with reviewed factual overlap. For 24 questions, at least one passage window conveyed nearly all the same information. The other 3,096 had partial matches only.

[Preview the passages side by side](docs/wikipedia/passages/README.md) · [Results by language](docs/wikipedia/passages/positives/README.md) · [Distractor matches](docs/wikipedia/passages/negatives/README.md)

The scan also covered all eight distractors for **2,566 questions** from Bulgarian (1,500) and Bengali (1,066). In this subset, 3,296 of 20,528 individual distractors (16.06%) had a match. Counting each question once gives the following breakdown.

| Where a match appeared | Questions |
|---|---:|
| Relevant passage only | 42 |
| Distractors only | 1,101 |
| Both | 328 |
| **Either role** | **1,471 of 2,566 (57.33%)** |

The combined rate applies only to this two-language subset. Qwen3-Embedding-8B retrieved five training windows per evaluation window. AI reviewers checked every Bison `SAME` candidate and every `PARTIAL` candidate with confidence above 0.80 in the 269,500-decision snapshot. They retained pairs estimated to share at least 20% of the factual claims in the window with more claims. The semantic and lexical checks can flag the same questions, so their counts cannot be added.

### Eight-word sequence overlap in all passages

We reproduced the [author’s 8-gram check](https://github.com/wiiiktor/chopper_demo/blob/0f7880fd82efdb219fff69ae5fb2d3008be16e71/scripts/rr/mteb_submission/leak_check.py) using training stages 1 and 3. A passage qualifies when at least half of its distinct eight-word sequences occur anywhere in those training passages. Our [lexical scan](docs/README.md) confirms the 43 relevant passages reported in [MTEB results PR #870](https://github.com/embeddings-benchmark/results/pull/870).

| Evaluation role | Passages meeting the threshold | Distinct questions |
|---|---:|---:|
| Relevant | 43 of 24,000 | 43 |
| Distractor | 340 of 192,000 | 137 |
| Either | 383 of 216,000 | 144 |

Counting each language and question ID once, 36 questions had matches in both roles. Including distractors adds **101 questions** to the 43 identified through relevant passages alone, bringing the total to **144 of 24,000 (0.60%)**.

The PR gives an approximate upper bound of 0.002 NDCG. Counting only the 43 questions with relevant matches gives 43 / 24,000 ≈ 0.0018. If only the 144 questions flagged by this check could change, and each question’s NDCG could change by at most 1, the corresponding upper bound on the change in mean NDCG would be **0.006**. This calculation does not estimate the actual effect or cover overlap missed by the lexical scan.

## Passage overlap in English HotpotQA

We compared complete passages marked relevant in the [MTEB HotpotQAHardNegatives test set](https://huggingface.co/datasets/mteb/HotpotQA_test_top_250_only_w_correct-v2) with all published Chopper training passages, regardless of the associated training question. Every match below required removing a short first line from the training passage, typically the article title.

| Comparison of passage bodies | Questions with at least one match | Questions with two distinct matching texts |
|---|---:|---:|
| Verbatim | 581 (58.1%) | 197 (19.7%) |
| After Unicode normalization, case folding and whitespace cleanup | 604 (60.4%) | 216 (21.6%) |
| Matching word sequences, ignoring punctuation | 620 (62.0%) | 225 (22.5%) |

Each row includes the stricter matches above it. At the normalized threshold, 388 questions had one matching passage and 216 had two. Excluding every question with at least one such match would leave **396 of 1,000 questions**. Of the 47 questions flagged in the [question review](docs/mteb_review/shortlist.csv), 45 also had a normalized passage match. Combining both checks gives **606 distinct questions (60.6%)**.

These counts cover relevant passages only. The [broader scan](docs/passages.md#all-published-candidates) also checks negative and unjudged candidates, paraphrases and translations. Its results are pending. To reproduce the table, run [scripts/compare_passage_bodies.py](scripts/compare_passage_bodies.py) on the positive inventory and count distinct `evaluation_text` values per `qid` in `body_matches.csv` for `HotpotQAHardNegatives`.

Earlier work examined [memorization on HotpotQA](https://aclanthology.org/2025.findings-emnlp.993/) and [5-gram overlap between training and evaluation contexts](https://aclanthology.org/2026.findings-acl.696.pdf#page=21). A separate comparison with the official HotpotQA training split would show how much of the overlap already exists in the source dataset.

### HotpotQA scores after excluding flagged questions

The [published pipeline](https://github.com/wiiiktor/chopper_demo/tree/0f7880fd82efdb219fff69ae5fb2d3008be16e71/examples/hotpotqa_hn) reports 0.876 NDCG@10. Our rerun scored **0.8718** on all 1,000 questions and **0.8565** on the 394 remaining after both exclusions. Each row averages over the questions in that subset.

| Subset | Questions | UIBK retriever | UIBK + Chopper | Reranking gain |
|---|---:|---:|---:|---:|
| Full benchmark | 1,000 | 0.8099 | 0.8718 | +0.0619 |
| Exclude normalized passage matches | 396 | 0.7813 | 0.8572 | +0.0760 |
| Exclude passage or question matches | 394 | 0.7806 | 0.8565 | +0.0759 |
| Flagged by either check | 606 | 0.8290 | 0.8817 | +0.0528 |

The retriever already scored higher on flagged questions. Chopper added more on the remaining questions. The difference in gains (flagged minus remaining) was −0.0231, with a 95% bootstrap interval of [−0.0470, +0.0011]. The score change after filtering does not establish a causal effect of training overlap. [Per-query scores and reproduction steps](docs/hotpotqa/README.md)

## Examples from the question review

English translations or aligned English questions appear below the originals. The links lead to the paired examples and supporting evidence.

| Evaluation question | Training question | What overlaps |
|---|---|---|
| [Wikipedia · Norwegian](matches.md#pair-4)<br>Hva var navnet på byen som ble bygget for anleggsarbeiderne ved Hooverdammen?<br>*What was the name of the city that was built for the construction workers at Hoover Dam?* | Which town, later a city, was created to house the workers of the Hoover Dam project? | Both ask for the town built to house workers, **Boulder City**. |
| [HotpotQA · Polish](docs/mteb_review/questions_only.md#hotpotqa-plhardnegatives)<br>Jeep Cherokee był pierwotnie sprzedawany jako wariant modelu Jeepa produkowanego w jakich latach?<br>*The Jeep Cherokee was originally sold as a variant of a Jeep model produced during what years?* | Jeep Cherokee was a variant of a popular car that was sold between what years ? | Both ask for the production period of the original model. |
| [Wikipedia · Bengali](matches.md#pair-24)<br>সুইজারল্যান্ডে কতটি ক্যান্টন রয়েছে?<br>*How many cantons are there in Switzerland?* | What country is composed of 26 cantons? | The training question supplies the number, **26**, and asks for the country. |
| [Wikipedia · Dutch](matches.md#pair-68)<br>Wie was de eerste gymnast die een perfecte 'tien' behaalde op de Olympische Spelen?<br>*Who was the first gymnast to score a perfect ten at the Olympic Games?* | Who was the husband of the first olympic gymnast to be awarded a perfect score of 10.0? | The training passage identifies **Nadia Comăneci** as an intermediate step toward naming her husband. |

## How the question review worked

1. **Retrieve candidates.** We grouped the published training examples into 136,977 distinct questions after text normalization. For each evaluation question, Qwen3-Embedding-8B and KaLM-Embedding-Gemma3-12B each retrieved five training questions. We combined their lists and removed duplicate pairs.
2. **Screen pairs.** On nine tasks, Bison scored 144,900 pairs. The review covered all 2,984 pairs labeled `SAME` and 833 labeled `UNCERTAIN`. On Wikipedia, the review covered all 4,324 pairs that either Qwen or Bison labeled `SAME`, plus 138 sampled uncertain pairs.
3. **Check the relationship.** We compared what each question asks, then checked training answers and selected passages for shared facts. The Wikipedia review also examined candidates from an earlier [Luna screening](matches.md). The final lists contain 487 matching pairs across 392 evaluation questions.

## Review the evidence and reproduce the audit

| Scope | Examples and decisions | Method and commands |
|---|---|---|
| Wikipedia, 16 languages | [Equivalent questions](docs/wikipedia/Equivalent.md) · [Shared facts](docs/wikipedia/facts.md) · [Luna review](docs/wikipedia/luna_review.md) · [Combined CSV](docs/wikipedia/combined.csv) | [Data preparation](docs/reproduce.md) · [Question retrieval and judging](docs/decontaminator.md) · [Review procedure](docs/wikipedia/README.md) |
| Nine other tasks | [350 pairs side by side](docs/mteb_review/README.md) · [Training evidence](docs/mteb_review/shortlist.csv) · [All 3,817 decisions](docs/mteb_screen_144877.csv) | [Datasets, splits and commands](docs/mteb.md) |
| RuBQ detail | [199 pairs with translations](docs/rubq/matches.md) · [Source references](docs/rubq/matches.csv) | [RuBQ review](docs/rubq/README.md) |

For the Wikipedia combined CSV, filter on `retained_pair=True` to reproduce the 137 retained pairs. The [run history](docs/README.md) records the earlier lexical and embedding experiments.
