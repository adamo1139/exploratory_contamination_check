# Reproducing the audit

Run commands from the repository root. The scripts use the current directory for reports in `results/` and read datasets from `$CHOPPER_DATA` (default `./data`). Keep these directories separate between independent runs. The [main report](README.md) links to the published evidence.

| Goal | Guide | Code |
|---|---|---|
| Prepare Wikipedia questions and reproduce the original lexical and embedding checks | [Setup and pilot](docs/reproduce.md) · [Run history](docs/README.md) | [experiments](experiments/) |
| Retrieve question pairs and run the judges | [Wikipedia](docs/decontaminator.md) · [Nine other tasks](docs/mteb.md) | [scripts](scripts/) |
| Compare relevant passages and distractors | [Passage pipeline](docs/passages.md) | [scripts](scripts/) |
| Inspect Wikipedia decisions | [Questions](docs/wikipedia/README.md) · [Passages](docs/wikipedia/passages/README.md) | [reviews](reviews/) |
| Recalculate HotpotQA scores | [Scoring procedure](docs/hotpotqa/README.md) | [rescore_hotpot.py](scripts/rescore_hotpot.py) |

The [two-run retraining design](docs/retraining.md) is tracked in Beads under `chopper-xv4`. Run `bd ready` to see which tasks are unblocked. Training is planned after the Wikipedia review.

## Continuing an existing run

Keep the same environment, working directory and arguments. Only the script paths changed. For example, preview a question run with `python scripts/judge_pairs.py --preview`. For interactive imports from the repository root, use `export PYTHONPATH="$PWD/scripts:$PWD/reviews:$PWD/experiments${PYTHONPATH:+:$PYTHONPATH}"`.

The snapshot helpers use the rigga checkout and embedding environment configured in each script. They can pull from either directory layout. On machina, use the following commands for Wikipedia.

```bash
python reviews/snapshot_wikipedia.py adamo@adamo-rigga
# Replace SNAPSHOT and PREVIOUS with the downloaded and last reviewed directories.
python reviews/next_wikipedia.py --local "$SNAPSHOT" --previous "$PREVIOUS"
```

Within the new snapshot, `delta/review.csv` holds all selected pairs and their decisions. Keep `delta/pending.csv` unchanged because saved batches refer to its row positions. Rerunning the last command refreshes `delta/remaining.csv` with the outstanding pairs.

## Local checks

With the audit dependencies and pytest installed, run `python -m pytest -q`. The [tests](tests/) use fixtures and mock model calls. For unittest discovery without pytest, run the following command.

```bash
PYTHONPATH=scripts:reviews:experiments python -m unittest discover -s tests -v
```
