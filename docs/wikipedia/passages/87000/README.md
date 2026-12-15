# Wikipedia passage review

This [WikipediaRerankingMultilingual scan](../../../../README.md#passage-overlap-in-wikipediarerankingmultilingual) covers the first 87,000 of 1,202,605 Bison decisions. We selected pairs labeled `PARTIAL` with `p_PARTIAL > 0.80`. This score measures model confidence. Reviewers estimated factual overlap separately.

## Preview

Evaluation window | Training window | Review
---|---|---
fi · test_query182<br>26. helmikuuta – Philip Parker King, australialainen tutkimusmatkailija, laivastoupseeri ja lintutieteilijä (s. 1791) | Admiral Phillip Parker King, FRS, RN (13 December 1791 – 26 February 1856) was an early explorer of the Australian and Patagonian coasts. | **PARTIAL** · Both give King’s birth year, day and month of death, and work as an explorer.
cs · test_query942<br>Druhý olympijský závod proběhl na Letních olympijských hrách 1920 v Antverpách, šest let po posledním mistrovství světa 1914. Celkem se zúčastnilo 9 mužů, 6 žen a 8 párů ze šesti zemí. | Norway competed at the 1920 Summer Olympics in Antwerp, Belgium. 194 competitors, 188 men and 6 women, took part in 72 events in 16 sports. | **DIFFERENT** · The competition and the Norwegian delegation refer to different groups at the same Games.
en · test_query1024<br>The album received generally positive reviews from critics. Behindwoods rated it 3.5/5, stating "A true for the fans, high on energy and drama". | The album was generally well received, with Metal Hammer giving it a four out of five rating. Metal Injection again praised the complexity of the arrangements. | **UNCERTAIN** · Neither window names the album, and the reviews cite different publications.

## Results by language

3,256 window pairs, 2,108 evaluation windows and 1,981 distinct language and query ID combinations. 1,854 queries have a retained pair.

PARTIAL 3,035 · UNCERTAIN 51 · DIFFERENT 170

AI review estimates shared claims relative to the window with more claims. SAME starts at 90%, PARTIAL at 20%, DIFFERENT below 20%. UNCERTAIN marks unclear cases. This screen excludes pairs originally labeled SAME by Bison.

Select a language below to see all its passage pairs side by side. The [decision CSV](pairs.csv) lists window IDs, scores, ranks and reasons. The [query CSV](by_query.csv) groups pairs by language, question and passage role.

The table counts queries by role. Complete means every candidate for that role has a Bison decision. Retained means at least one reviewed SAME or PARTIAL. Rates use only complete queries.

Language | Role | Flagged incl. unfinished | Complete overall | Complete flagged | Complete retained | Rate
---|---|---:|---:|---:|---:|---:
[bg](bg.md) | positive | 198 | 1,500 | 198 | 183 | 12.20%
[bn](bn.md) | positive | 256 | 1,500 | 256 | 246 | 16.40%
[bn](bn.md) | negative | 1 | 0 | 0 | 0 | —
[cs](cs.md) | positive | 185 | 1,500 | 185 | 171 | 11.40%
[da](da.md) | positive | 190 | 1,500 | 190 | 185 | 12.33%
[de](de.md) | positive | 152 | 1,500 | 152 | 134 | 8.93%
[en](en.md) | positive | 183 | 1,500 | 183 | 172 | 11.47%
[fa](fa.md) | positive | 234 | 1,500 | 234 | 220 | 14.67%
[fi](fi.md) | positive | 203 | 1,500 | 203 | 194 | 12.93%
[hi](hi.md) | positive | 211 | 1,500 | 211 | 199 | 13.27%
[it](it.md) | positive | 166 | 1,500 | 166 | 147 | 9.80%
[nl](nl.md) | positive | 3 | 15 | 2 | 2 | 13.33%

## Questions with fully screened relevant passages

1,980 of 15,015 queries passed the Bison cutoff. Review retained at least one pair for 1,853 (12.34%). This percentage applies only to the covered queries and selected Bison class.

Best retained Qwen rank | Additional queries | Cumulative queries
---|---:|---:
1 | 1344 | 1344
2 | 266 | 1610
3 | 127 | 1737
4 | 72 | 1809
5 | 44 | 1853

## Distractors

No queries have complete coverage for this role.


## Review method

Snapshot `1f7bda6cda98b1ef-87000`. See [passage preparation and retrieval](../../../passages.md).

The original 104 judgments were preserved. Three GPT-6.2 Sol reviewers each read 1,000 previously unreviewed pairs. The lead assistant reviewed 152. Each new pair received one judgment with a short explanation. The reviewers saw the passage text grouped by evaluation window, without similarity scores or Bison confidence. All knew the filter used for selection.

The numeric source ranges in pairs.csv refer to the pending pairs sorted by numeric evaluation window ID and training window ID, with the upper bound excluded. Sol covered 0–2999 and the lead assistant covered 3000–3151. The source files partial_review_120 and partial_gt80_notes contain the earlier judgments.

These are qualitative estimates. Reviewers may differ on how to count claims and how to handle missing context. Their batches covered different languages and examples. The review did not independently measure agreement or estimate false negatives below the cutoff.

Of 1,981 distinct questions, 1,854 have a retained pair, 34 have unresolved evidence without a retained pair, and 93 have only rejections. One retained question has incomplete positive coverage. The sole flagged distractor belongs to a question already counted through a positive passage.
