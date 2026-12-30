"""Dataset quality verification: corrupt images, dimensions, and class balance."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List

from PIL import Image

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def inspect_directory(root_dir: Path, min_size: int = 64) -> Dict[str, Any]:
    class_counts: Dict[str, int] = {}
    corrupt_files: List[str] = []
    small_files: List[str] = []
    widths: List[int] = []
    heights: List[int] = []

    for cls_dir in sorted(p for p in root_dir.iterdir() if p.is_dir()):
        valid = 0
        for img_path in sorted(cls_dir.rglob("*")):
            if not img_path.is_file() or img_path.suffix.lower() not in IMAGE_EXTENSIONS:
                continue
            try:
                with Image.open(img_path) as img:
                    img.verify()
                with Image.open(img_path) as img:
                    w, h = img.size
                if w < min_size or h < min_size:
                    small_files.append(str(img_path))
                widths.append(w)
                heights.append(h)
                valid += 1
            except Exception:
                corrupt_files.append(str(img_path))
        class_counts[cls_dir.name] = valid

    non_zero = [c for c in class_counts.values() if c > 0]
    imbalance_ratio = round(max(non_zero) / min(non_zero), 2) if len(non_zero) >= 2 else 1.0

    return {
        "root_dir": str(root_dir),
        "class_counts": class_counts,
        "total_valid_images": sum(class_counts.values()),
        "corrupt_count": len(corrupt_files),
        "corrupt_files": corrupt_files[:50],
        "small_image_count": len(small_files),
        "avg_width": round(sum(widths) / len(widths), 1) if widths else 0,
        "avg_height": round(sum(heights) / len(heights), 1) if heights else 0,
        "imbalance_ratio": imbalance_ratio,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect waste dataset image quality")
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--min-size", type=int, default=64)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args(argv)

    report = inspect_directory(args.data_dir, min_size=args.min_size)
    text = json.dumps(report, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
