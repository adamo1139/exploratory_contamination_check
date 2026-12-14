"""Shared paths and settings for the staged GPU audit."""

import os
from pathlib import Path

JUDGE = 'Avesed/Qwen3.6-35B-A3B-INT8-W8A8'
REVISION = '9a5bd5125646113872188f79993e244768b2d42d'
GPU_PAIRS = ((0, 1), (2, 3), (4, 5), (6, 7))
FIRST_PORT = 8000


def data_dir():
    return Path(os.getenv('CHOPPER_DATA', 'data'))


def model_cache():
    return Path(os.getenv('AUDIT_MODEL_CACHE', data_dir() / 'models'))


def require_embeddings(*names, root=Path('results')):
    for name in names:
        for path in (
            root / f'{name}_top20.npz',
            root / f'{name}_belebele.csv',
            data_dir() / 'vectors' / f'{name}.npy',
        ):
            if not path.is_file() or not path.stat().st_size:
                raise SystemExit(f'Missing {path}. Finish the {name} embedding stage first.')
