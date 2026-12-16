"""Verify the two release folders, then upload them to RockTheBoat with --publish."""

import argparse
import hashlib
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", action="store_true")
    args = parser.parse_args()
    packages = []
    for variant in ("dropped", "pruned"):
        folder = Path("results/huggingface") / (
            "chopper_wikimulti_decontaminated_" + variant
        )
        manifest = json.loads((folder / "manifest.json").read_text())
        if manifest["variant"] != variant or len(manifest["sha256"]) != 38:
            raise ValueError(f"Unexpected manifest for {folder}")
        for name, expected in manifest["sha256"].items():
            file = folder / name
            if not file.resolve().is_relative_to(folder.resolve()):
                raise ValueError(name)
            with file.open("rb") as f:
                if hashlib.file_digest(f, "sha256").hexdigest() != expected:
                    raise ValueError(f"Checksum failed for {file}")
        print("Verified", folder, manifest["training_rows"], "rows", flush=True)
        packages.append((folder, ["manifest.json", *manifest["sha256"]]))
    if args.publish:
        from huggingface_hub import HfApi

        api = HfApi()
        api.whoami()
        for folder, names in packages:
            repo = "RockTheBoat/" + folder.name
            api.create_repo(
                repo_id=repo, repo_type="dataset", private=False, exist_ok=True
            )
            existing = set(api.list_repo_files(repo, repo_type="dataset")) - {
                ".gitattributes"
            }
            if existing:
                if (
                    existing == set(names)
                    and Path(
                        api.hf_hub_download(repo, "manifest.json", repo_type="dataset")
                    ).read_bytes()
                    == (folder / "manifest.json").read_bytes()
                ):
                    print("Already published", repo)
                    continue
                raise RuntimeError(f"{repo} already contains different files")
            print(
                api.upload_folder(
                    repo_id=repo,
                    repo_type="dataset",
                    folder_path=folder,
                    allow_patterns=names,
                    commit_message="Publish filtered Chopper training data and audit manifest",
                )
            )


if __name__ == "__main__":
    main()
