"""Organize raw waste image folders into stratified train/val/test splits."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import random
import shutil
from typing import Dict, List, Tuple

from ml.categories import CATEGORY_KEYS

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def collect_images(source_dir: Path, label_map: Dict[str, str]) -> Dict[str, List[Path]]:
    grouped: Dict[str, List[Path]] = {key: [] for key in CATEGORY_KEYS}
    for subdir in sorted(source_dir.iterdir()):
        if not subdir.is_dir():
            continue
        raw_label = subdir.name.strip().lower()
        target_label = label_map.get(raw_label, raw_label)
        if target_label not in grouped:
            continue
        for file_path in sorted(subdir.rglob("*")):
            if file_path.is_file() and file_path.suffix.lower() in IMAGE_EXTENSIONS:
                grouped[target_label].append(file_path)
    return grouped


def stratified_split(
    grouped: Dict[str, List[Path]],
    train_ratio: float = 0.70,
    val_ratio: float = 0.15,
    seed: int = 42,
) -> Tuple[Dict[str, List[Path]], Dict[str, List[Path]], Dict[str, List[Path]]]:
    if not (0 < train_ratio < 1 and 0 < val_ratio < 1 and train_ratio + val_ratio < 1):
        raise ValueError("train_ratio and val_ratio must be in (0, 1) and sum to < 1")

    rng = random.Random(seed)
    train, val, test = {}, {}, {}
    for cls, items in grouped.items():
        items_copy = list(items)
        rng.shuffle(items_copy)
        n = len(items_copy)
        n_train = int(n * train_ratio)
        n_val = int(n * val_ratio)
        train[cls] = items_copy[:n_train]
        val[cls] = items_copy[n_train : n_train + n_val]
        test[cls] = items_copy[n_train + n_val :]
    return train, val, test


def copy_split(split_data: Dict[str, List[Path]], dest_root: Path, split_name: str) -> Dict[str, int]:
    counts: Dict[str, int] = {}
    for cls, paths in split_data.items():
        cls_dir = dest_root / split_name / cls
        cls_dir.mkdir(parents=True, exist_ok=True)
        for idx, src in enumerate(paths):
            dst = cls_dir / f"{cls}_{idx:05d}{src.suffix.lower()}"
            shutil.copy2(src, dst)
        counts[cls] = len(paths)
    return counts


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Organize waste images into train/val/test splits")
    parser.add_argument("--source", type=Path, required=True, help="Raw dataset directory")
    parser.add_argument("--output", type=Path, default=Path("ml/datasets/processed"))
    parser.add_argument("--train-ratio", type=float, default=0.70)
    parser.add_argument("--val-ratio", type=float, default=0.15)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args(argv)

    label_map = {"trash": "general_waste", "organic": "organic_waste", "e-waste": "electronic_waste"}
    grouped = collect_images(args.source, label_map)
    train, val, test = stratified_split(grouped, args.train_ratio, args.val_ratio, args.seed)

    summary = {
        "seed": args.seed,
        "train": copy_split(train, args.output, "train"),
        "val": copy_split(val, args.output, "val"),
        "test": copy_split(test, args.output, "test"),
    }
    args.output.mkdir(parents=True, exist_ok=True)
    with (args.output / "split_summary.json").open("w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(f"Split complete. Summary written to {args.output / 'split_summary.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
