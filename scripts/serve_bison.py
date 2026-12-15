"""Check the local vLLM installation and serve two BF16 Bison decision replicas."""

import argparse
import importlib.metadata
from pathlib import Path
import shutil
import socket
import sys

from audit_stages import FIRST_PORT, JUDGE, JUDGE_GPU_GROUPS, SEQUENCES_PER_REPLICA, model_cache
from serve_judge import launch

MODEL = 'baselabs/bison-1'
REVISION = 'bf8350b2c59eb6c36e95d02a2af870aec18724a7'
GIB = 1024**3


def commands():
    for index, group in enumerate(JUDGE_GPU_GROUPS):
        cmd = [
            str(Path(sys.executable).with_name('vllm')),
            'serve',
            MODEL,
            '--revision',
            REVISION,
            '--dtype',
            'bfloat16',
            '--language-model-only',
            '--tensor-parallel-size',
            '1',
            '--pipeline-parallel-size',
            str(len(group)),
            '--max-model-len',
            '4096',
            '--max-num-seqs',
            str(SEQUENCES_PER_REPLICA),
            '--max-num-batched-tokens',
            '4096',
            '--attention-backend',
            'TRITON_ATTN',
            '--enforce-eager',
            '--gpu-memory-utilization',
            '0.94',
            '--download-dir',
            str(model_cache()),
            '--host',
            '127.0.0.1',
            '--port',
            str(FIRST_PORT + index),
        ]
        yield ','.join(map(str, group)), cmd, Path(f'results/bison/logs/replica-{index}.log')


def check():
    import torch

    version = importlib.metadata.version('vllm')
    print(
        f'vLLM {version}, torch {torch.__version__}, CUDA {torch.version.cuda}, GPUs {torch.cuda.device_count()}'
    )
    if not Path(sys.executable).with_name('vllm').is_file():
        raise SystemExit('Activate the vLLM environment first.')
    try:
        from vllm.model_executor.models.gemma4_slot import Gemma4ForSlotDecision
        from vllm.model_executor.models.interfaces import SupportsPP
    except ImportError as exc:
        raise SystemExit(
            f'Cannot load native Bison support in vLLM {version}: {exc}. Check for a newer compatible build.'
        ) from exc
    if SupportsPP not in Gemma4ForSlotDecision.__mro__:
        raise SystemExit('This Bison implementation does not declare pipeline support.')
    if torch.cuda.device_count() != 8:
        raise SystemExit('Expected eight visible GPUs. Check CUDA_VISIBLE_DEVICES.')
    for i in range(8):
        if torch.cuda.get_device_capability(i)[0] < 8:
            raise SystemExit(f'GPU {i} lacks native BF16 support.')
    print('Bison slot decision class and PP support found. Serving still requires a live test.')


def remove_qwen(cache):
    # Only the dedicated Hugging Face model cache. Never touch other repositories or results.
    target = cache / ('models--' + JUDGE.replace('/', '--'))
    if target.is_symlink() or target.is_mount():
        raise SystemExit(f'Refusing to remove a symlink or mount at {target}')
    if target.exists():
        print('Removing', target, flush=True)
        shutil.rmtree(target)
    else:
        print('Qwen judge already absent from', cache)


def prepare(cache, remove):
    from huggingface_hub import HfApi, snapshot_download

    for port in range(FIRST_PORT, FIRST_PORT + len(JUDGE_GPU_GROUPS)):
        with socket.socket() as sock:
            if sock.connect_ex(('127.0.0.1', port)) == 0:
                raise SystemExit(f'Stop the server on port {port} first.')
    cache.mkdir(parents=True, exist_ok=True)
    # Check that the pinned revision is reachable before clearing the previous model.
    info = HfApi().model_info(MODEL, revision=REVISION, files_metadata=True)
    if info.sha != REVISION:
        raise SystemExit('Unexpected Bison revision')
    if remove:
        remove_qwen(cache)
    snapshot = cache / 'models--baselabs--bison-1' / 'snapshots' / REVISION
    needed = sum(f.size for f in info.siblings if f.size and not (snapshot / f.rfilename).is_file())
    free = shutil.disk_usage(cache).free
    print(f'Need {needed/GIB:.1f} GiB plus scratch space, {free/GIB:.1f} GiB available in {cache}')
    if needed + 3 * GIB > free:
        raise SystemExit('Choose a larger AUDIT_MODEL_CACHE or free more space before downloading.')
    snapshot_download(MODEL, revision=REVISION, cache_dir=cache)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument(
        '--check', action='store_true', help='Check the engine and GPUs without downloading'
    )
    modes.add_argument('--dry-run', action='store_true', help='Only print the two vLLM commands')
    modes.add_argument(
        '--replace-qwen',
        action='store_true',
        help='Delete only the Qwen3.6 judge cache before downloading Bison and starting servers',
    )
    args = parser.parse_args()
    if not args.dry_run:
        check()
        if args.check:
            return
        prepare(model_cache(), args.replace_qwen)
    launch(commands(), args.dry_run)


if __name__ == '__main__':
    main()
