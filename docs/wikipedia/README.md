# WikipediaRerankingMultilingual review

The two passes identified **109 training and evaluation pairs across 85 of 24,000 evaluation questions**. One evaluation question appears in both passes. Questions are counted by language and query ID.

| Review | Pairs retained | Distinct questions | Evidence |
|---|---:|---:|---|
| [Equivalent questions](Equivalent.md) | 41 | 25 | [CSV](equivalent.csv) |
| [Additional factual overlap](facts.md) | 68 | 61 | [CSV](facts.csv) |

The [first pass](../wikipedia_screen.csv) covered 4,462 pairs across 3,062 questions. It included all 4,324 pairs marked SAME by Qwen or Bison and 138 sampled pairs with at least one UNCERTAIN and no SAME. Pairs marked DIFFERENT by both judges were outside this review.

I screened questions and answers in batches, using shortened training text for most rows. I checked retained matches and selected difficult cases against their original questions and source material. I had seen some previous verdicts. The [second pass](../wikipedia_facts.csv) examined all 148 partial and 101 reversed pairs for answer facts.

## Reproduce the reports

After running the [judge comparison](../decontaminator.md) with the original sampling settings, run these commands from the repository root with CHOPPER_DATA pointing to the training data directory.

```bash
run=results/bison/4ab9f49efbd28d68
python review_candidates.py "$run" --annotations docs/wikipedia_screen.csv
python review_facts.py "$run/review"
```

The scripts join the saved annotations to the original records and write the reports under `$run/review`. The published evidence files cover the 41 equivalent pairs and all 249 second-pass pairs.
