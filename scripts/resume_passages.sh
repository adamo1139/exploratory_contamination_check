#!/usr/bin/env bash
# Resume Qwen top-five passage decisions on rigga, excluding completed Wikipedia.
set -eo pipefail
scripts=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
source /media/nvme_2tb/chopper/env.sh
source /media/nvme_2tb/chopper/envs/embedding/bin/activate
cd "$scripts"
set -u
ulimit -n 65536
df -h "$CHOPPER_DATA"
mode=${1:---preview}
case "$mode" in
    --preview|--run) ;;
    *) echo "Use --preview or --run" >&2; exit 2 ;;
esac
if (( $# > 2 )) || [[ -n "${2:-}" && "$2" != --skip-t2 ]]; then
    echo "Usage: bash resume_passages.sh [--preview|--run] [--skip-t2]" >&2
    exit 2
fi
exec 9>"$CHOPPER_DATA/passages_bison.lock"
flock -n 9 || { echo "Another passage launcher is active"; exit 1; }
if [[ "$mode" == --run ]]; then
    for port in 8000 8001; do
        echo "Waiting for replica on $port"
        until curl -fs --max-time 5 "http://127.0.0.1:$port/health" >/dev/null; do sleep 5; done
    done
fi
missing=()
for task in VoyageMMarcoReranking RuBQReranking SyntecReranking AskUbuntuDupQuestions \
    AlloprofReranking StackOverflowDupQuestions T2Reranking HotpotQAHardNegatives HotpotQA-PLHardNegatives
do
    if [[ "$task" == T2Reranking && "${2:-}" == --skip-t2 ]]; then
        echo "Skipping T2Reranking"
        continue
    fi
    root="$CHOPPER_DATA/passages_$task"
    echo "=== $task ==="
    if [[ "$task" == HotpotQA-PLHardNegatives && ! -s "$root/boards/qwen8/$task.complete.npz" ]]; then
        echo "Polish HotpotQA relevant passages only. Distractors still outstanding."
        root="$CHOPPER_DATA/passages_body"
    fi
    if [[ ! -s "$root/manifest.json" || ! -s "$root/inventory.db" ]] ||
       [[ ! -s "$root/boards/qwen8/$task.complete.npz" && ! -s "$root/qwen8.npz" ]]; then
        echo "Missing inventory or embeddings for $task"
        missing+=("$task")
        continue
    fi
    judge=(python -u judge_passages.py --root "$root" --only "$task" --qwen-only --top-k 5)
    "${judge[@]}" "$mode"
    if [[ "$mode" == --run ]]; then
        "${judge[@]}" --export
        df -h "$CHOPPER_DATA"
    fi
done
if (( ${#missing[@]} )); then
    echo "Still missing: ${missing[*]}" >&2
    exit 1
fi
