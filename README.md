# Cross-language and semantic contamination in Chopper evaluation sets

## Nine additional MTEB boards

Across 17,276 evaluation questions, **153 (0.89%)** had an equivalent training question. Another **129** shared a fact with a training example, bringing the combined count to **282 (1.63%)**. The combined column includes equivalent questions, reversed questions and facts found in training questions, answers or selected training excerpts.

| Evaluation set | Questions | Equivalent | Combined |
|---|---:|---:|---:|
| [RuBQReranking](docs/rubq/README.md) | 1,551 | 89 (5.74%) | 139 (8.96%) |
| HotpotQAHardNegatives | 1,000 | 24 (2.40%) | 47 (4.70%) |
| HotpotQA-PLHardNegatives | 1,000 | 23 (2.30%) | 40 (4.00%) |
| VoyageMMarcoReranking | 2,048 | 13 (0.63%) | 36 (1.76%) |
| SyntecReranking | 100 | 1 (1.00%) | 1 (1.00%) |
| AlloprofReranking | 2,316 | 2 (0.09%) | 17 (0.73%) |
| T2Reranking | 5,908 | 1 (0.02%) | 2 (0.03%) |
| StackOverflowDupQuestions | 2,992 | 0 | 0 |
| AskUbuntuDupQuestions | 361 | 0 | 0 |

Each column counts distinct evaluation questions within a board. English and Polish HotpotQA share 35 matched IDs, giving 52 distinct underlying IDs across their combined matches. Wikipedia is reported separately below.

Qwen3-Embedding-8B and KaLM-Embedding-Gemma3-12B each retrieved five training questions per evaluation question. Bison scored the union of 144,900 pairs. The follow-up review covered all 2,984 SAME and 833 UNCERTAIN pairs. Equivalent questions count regardless of recorded answer agreement. These counts cover observed matches from question retrieval. A zero means the review identified no matches among the screened candidates.

[350 matches side by side](docs/mteb_review/README.md) · [Equivalent questions](docs/mteb_review/questions_only.md) · [All review decisions](docs/mteb_screen_144877.csv) · [Reproduction steps](docs/mteb.md) · [Independent passage scan instructions](docs/passages.md)

## WikipediaRerankingMultilingual

An independent embedding-based review identified **137 matching pairs across 110 of 24,000 evaluation questions (0.46%)** in [WikipediaRerankingMultilingual](https://huggingface.co/datasets/mteb/WikipediaRerankingMultilingual) and the [published training data](https://huggingface.co/datasets/wiiiktor/chopper_demo) for [Chopper 0.31B](https://huggingface.co/wiiiktor/chopper-0.31B).

| Type of overlap | Matching pairs | Distinct evaluation questions |
|---|---:|---:|
| [Equivalent questions](docs/wikipedia/Equivalent.md) | 41 | 25 |
| [Shared answer facts](docs/wikipedia/facts.md) and [Luna follow-up](docs/wikipedia/luna_review.md) | 96 | 87 |
| **Combined** | **137** | **110** |

Two evaluation questions appear in both categories. The initial review covered 4,462 candidate pairs from the top five results per question from each of Qwen3-Embedding-8B and KaLM-Embedding-Gemma3-12B. A follow-up review of 41 additional Luna candidates added 28 matching pairs across 25 previously uncounted questions and three questions already represented.

[Combined CSV](docs/wikipedia/combined.csv) · [Review and reproduction instructions](docs/wikipedia/README.md) · [Run history](docs/README.md)

The examples below come from the [earlier Luna screening](matches.md), which includes original passages and English translations.

### Same question across languages

| Evaluation question and English translation | Training question | Shared fact |
|---|---|---|
| [Norwegian · test_query1240](matches.md#pair-4)<br>Hva var navnet på byen som ble bygget for anleggsarbeiderne ved Hooverdammen?<br><br>*What was the name of the city that was built for the construction workers at Hoover Dam?* | Which town, later a city, was created to house the workers of the Hoover Dam project? | **Boulder City** was built to house Hoover Dam workers. |
| [Persian · test_query1485](matches.md#pair-3)<br>پایتخت کشور کویت کجاست؟<br><br>*Where is the capital of Kuwait?* | What is the capital of Kuwait? | **Kuwait City** is the capital of Kuwait. |
| [German · test_query1355](matches.md#pair-2)<br>Wer spielt die Hauptrolle in dem Film "Der Gefangene von Alcatraz" von 1962?<br><br>*Who plays the lead role in the 1962 film "Der Gefangene von Alcatraz"?* | Who played Robert Stroud in the 1962 film The Birdman of Alcatraz | **Burt Lancaster** played Robert Stroud in *Birdman of Alcatraz*. |
| [German · test_query1264](matches.md#pair-1)<br>Wer hält den aktuellen Weltrekord im Dreisprung?<br><br>*Who holds the current world record in the triple jump?* | Who is a former British triple jumper who held the Olympic, Commonwealth, European and World records, and has held the world record in the event since 1995? | Both passages identify **Jonathan Edwards** as the triple jump world record holder. |
| [Italian · test_query1380](matches.md#pair-67)<br>Quale paese è stato il primo a introdurre il suffragio universale per le donne?<br><br>*Which country was the first to introduce universal suffrage for women?* | Which country was the first to give women the vote? | Both passages identify **New Zealand** and give the year **1893**. |

### The evaluation answer is an intermediate step in training

| Evaluation question and English translation | Training question | Shared fact |
|---|---|---|
| [Dutch · test_query462](matches.md#pair-68)<br>Wie was de eerste gymnast die een perfecte "tien" behaalde op de Olympische Spelen?<br><br>*Who was the first gymnast to score a perfect "ten" at the Olympic Games?* | Who was the husband of the first olympic gymnast to be awarded a perfect score of 10.0? | The training passage identifies **Nadia Comăneci** as the first gymnast to score a perfect ten. The training answer is her husband, Bart Conner. |
| [Romanian · test_query511](matches.md#pair-14)<br>Cine a publicat lucrarea "Originea speciilor" în 1859?<br><br>*Who published the work "On the Origin of Species" in 1859?* | Where was the author of On the Origin of Species educated? | The training passage identifies **Charles Darwin** as the author. The training answer is the University of Edinburgh. |

### Different questions with shared evidence

| Evaluation question and English translation | Training question | Shared fact |
|---|---|---|
| [Bengali · test_query1398](matches.md#pair-24)<br>সুইজারল্যান্ডে কতটি ক্যান্টন রয়েছে?<br><br>*How many cantons are there in Switzerland?* | What country is composed of 26 cantons? | Both passages state that **Switzerland has 26 cantons**. |
| [Czech · test_query1399](matches.md#pair-25)<br>Proč byl Concorde vyřazen ze služby v roce 2003?<br><br>*Why was Concorde retired from service in 2003?* | In which year were Concorde planes retired from service? | Both passages describe the **2003 retirement** and cite the downturn in commercial aviation and the end of maintenance support. |
| [Norwegian · test_query836](matches.md#pair-49)<br>Når døde Rumi?<br><br>*When did Rumi die?* | Who was born more recently, Cumrun Vafa, or Rumi? | The training passage gives Rumi’s birth and death dates. Both passages give **17 December 1273** as his date of death. |
