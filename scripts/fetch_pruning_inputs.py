"""Fetch the pinned source files into the expected build layout."""

import gzip
from pathlib import Path
from huggingface_hub import hf_hub_download
from build_pruned import ARCHIVE, OUT, TRAIN, VAL, digest
from package_pruned import REV
import json
import shutil


def main():
    names = list(VAL)
    for name in json.loads(Path("docs/pruning/stats.json").read_text()):
        names.extend([name, name.replace("ctx_", "qw_")])
    manifest = ARCHIVE / "dataset.sha256"
    checks = {
        n: h
        for h, n in (
            s.split(maxsplit=1)
            for s in Path("docs/pruning/source.sha256").read_text().splitlines()
        )
    }
    for name in [*names, "README.md"]:
        path = ARCHIVE / "dataset" / name
        if not path.exists():
            hf_hub_download(
                "wiiiktor/chopper_demo",
                name,
                revision=REV,
                repo_type="dataset",
                local_dir=ARCHIVE / "dataset",
            )
        if digest(path) != checks["dataset/" + name]:
            raise ValueError(f"Checksum failed for {path}")
        if name not in VAL:
            target = TRAIN / name
            target.parent.mkdir(exist_ok=True, parents=True)
            if not target.exists():
                shutil.copyfile(path, target)
            if digest(target) != digest(path):
                raise ValueError(f"Unexpected file {target}")
    if not manifest.exists():
        shutil.copyfile("docs/pruning/source.sha256", manifest)
    OUT.mkdir(exist_ok=True, parents=True)
    mask = gzip.decompress(Path("docs/pruning/flags.csv.gz").read_bytes())
    if (OUT / "flags.csv").exists() and (OUT / "flags.csv").read_bytes() != mask:
        raise ValueError("Existing removal list differs from the frozen version")
    (OUT / "flags.csv").write_bytes(mask)


if __name__ == "__main__":
    main()
