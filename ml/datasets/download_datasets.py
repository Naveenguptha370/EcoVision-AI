"""Reproducible dataset registry inspector and download helper for EcoVision AI.

Raw datasets are never committed to Git. This script helps users download
legitimate public datasets into ml/datasets/raw/ after acknowledging licenses.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys
import urllib.request

REGISTRY_PATH = Path(__file__).resolve().parent / "dataset_registry.json"
RAW_DIR = Path(__file__).resolve().parent / "raw"


def load_registry() -> dict:
    with REGISTRY_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def list_datasets() -> None:
    registry = load_registry()
    print("Registered public waste datasets:")
    for ds in registry["datasets"]:
        print(f"  - {ds['id']}: {ds['name']}")
        print(f"    URL:     {ds['url']}")
        print(f"    License: {ds['license']}")
        print(f"    Notes:   {ds['limitations']}")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def download_file(url: str, destination: Path) -> Path:
    destination.parent.mkdir(parents=True, exist_ok=True)
    urllib.request.urlretrieve(url, destination)
    return destination


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="EcoVision AI dataset download helper")
    parser.add_argument("--list", action="store_true", help="List registered datasets and licenses")
    parser.add_argument("--dataset", type=str, help="Dataset ID to inspect or download")
    parser.add_argument("--url", type=str, help="Optional direct archive URL approved by user")
    parser.add_argument("--output-dir", type=Path, default=RAW_DIR, help="Destination directory")
    parser.add_argument("--accept-license", action="store_true", help="Confirm dataset license acceptance")
    args = parser.parse_args(argv)

    if args.list or not args.dataset:
        list_datasets()
        return 0

    registry = load_registry()
    matches = [d for d in registry["datasets"] if d["id"] == args.dataset]
    if not matches:
        print(f"Unknown dataset ID: {args.dataset}", file=sys.stderr)
        return 1

    ds = matches[0]
    print(f"Selected dataset: {ds['name']} ({ds['url']})")
    print(f"License: {ds['license']}")

    if not args.accept_license:
        print("Pass --accept-license after reviewing the dataset license to proceed.")
        return 0

    if args.url:
        target = args.output_dir / ds["id"] / Path(args.url).name
        print(f"Downloading from {args.url} -> {target}")
        download_file(args.url, target)
        print(f"Downloaded successfully. SHA-256: {sha256_file(target)}")
    else:
        print(
            f"Manual download recommended from {ds['url']}.\n"
            f"Place extracted class folders inside: {args.output_dir / ds['id']}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
