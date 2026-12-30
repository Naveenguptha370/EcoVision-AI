"""Inspect metadata inside a saved EcoVision AI PyTorch checkpoint."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict


def summarize_checkpoint(checkpoint_path: Path) -> Dict[str, Any]:
    import torch

    if not checkpoint_path.exists():
        raise FileNotFoundError(f"Checkpoint not found: {checkpoint_path}")
    ckpt = torch.load(checkpoint_path, map_location="cpu", weights_only=True)
    classes = ckpt.get("classes", [])
    return {
        "path": str(checkpoint_path),
        "file_size_mb": round(checkpoint_path.stat().st_size / (1024 * 1024), 2),
        "architecture": ckpt.get("architecture", "unknown"),
        "image_size": ckpt.get("image_size", 224),
        "num_classes": len(classes),
        "classes": classes,
        "best_val_loss": ckpt.get("best_val_loss"),
        "best_val_acc": ckpt.get("best_val_acc"),
        "seed": ckpt.get("seed"),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect EcoVision AI checkpoint metadata")
    parser.add_argument("checkpoint", type=Path)
    args = parser.parse_args()
    print(json.dumps(summarize_checkpoint(args.checkpoint), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
