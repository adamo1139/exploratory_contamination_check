"""Serve two W8A8 Qwen3.6 judge replicas on four GPUs each."""

import argparse
import os
from pathlib import Path
import shlex
import signal
import subprocess
import time

from audit_stages import (
    FIRST_PORT,
    JUDGE_GPU_GROUPS,
    JUDGE,
    REVISION,
    SEQUENCES_PER_REPLICA,
    model_cache,
    require_embeddings,
)


def replica_env(devices):
    return dict(CUDA_VISIBLE_DEVICES=devices, NCCL_P2P_LEVEL='SYS', VLLM_SKIP_P2P_CHECK='1')


def commands():
    for index, group in enumerate(JUDGE_GPU_GROUPS):
        devices = ','.join(map(str, group))
        command = [
            os.getenv('VLLM_BIN', 'vllm'),
            'serve',
            JUDGE,
            '--revision',
            REVISION,
            '--language-model-only',
            '--tensor-parallel-size',
            '1',
            '--pipeline-parallel-size',
            str(len(group)),
            '--max-model-len',
            '4096',
            '--max-num-seqs',
            str(SEQUENCES_PER_REPLICA),
            '--gpu-memory-utilization',
            '0.94',
            '--enforce-eager',
            '--download-dir',
            str(model_cache()),
            '--host',
            '127.0.0.1',
            '--port',
            str(FIRST_PORT + index),
        ]
        yield devices, command, Path(f'results/vllm/logs/replica-{index}.log')


def stop(processes):
    for sig in (signal.SIGTERM, signal.SIGKILL):
        for process in processes:
            try:
                os.killpg(process.pid, sig)
            except ProcessLookupError:
                pass
        deadline = time.monotonic() + 15
        for process in processes:
            try:
                process.wait(timeout=max(0, deadline - time.monotonic()))
            except subprocess.TimeoutExpired:
                pass
        if all(p.poll() is not None for p in processes):
            break


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--dry-run', action='store_true', help='Print commands without starting servers'
    )
    args = parser.parse_args()
    if not args.dry_run:
        require_embeddings('qwen8', 'kalm12')
    launch(commands(), args.dry_run)


def launch(servers, dry_run):
    if dry_run:
        for devices, command, log in servers:
            env = ' '.join(f'{k}={v}' for k, v in replica_env(devices).items())
            print(f'{env} {shlex.join(command)} > {log} 2>&1')
        return
    processes = []
    logs = []
    signal.signal(signal.SIGTERM, signal.default_int_handler)
    try:
        for devices, command, log in servers:
            logs.append(log)
            log.parent.mkdir(parents=True, exist_ok=True)
            with log.open('w') as stream:
                processes.append(
                    subprocess.Popen(
                        command,
                        env={**os.environ, **replica_env(devices)},
                        stdout=stream,
                        stderr=subprocess.STDOUT,
                        start_new_session=True,
                    )
                )
            print(f'GPUs {devices} starting on port {command[-1]} — {log}', flush=True)
        while True:
            for index, process in enumerate(processes):
                if process.poll() is not None:
                    raise SystemExit(f'Replica {index} exited. Check {logs[index]}')
            time.sleep(1)
    except KeyboardInterrupt:
        print('Stopping judge servers')
    finally:
        stop(processes)


if __name__ == '__main__':
    main()
