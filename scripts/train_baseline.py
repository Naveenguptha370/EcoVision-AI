"""End-to-end reproducible runner for organizing, auditing, training, and evaluating EcoVision AI."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


def run_step(cmd: list[str]) -> None:
    print(f"> {' '.join(cmd)}", flush=True)
    subprocess.run(cmd, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run full EcoVision AI training & evaluation pipeline")
    parser.add_argument("--raw-dir", type=Path, required=True, help="Directory with licensed raw class folders")
    parser.add_argument("--processed-dir", type=Path, default=Path("ml/datasets/processed"))
    parser.add_argument("--output-dir", type=Path, default=Path("ml/models"))
    parser.add_argument("--architecture", default="mobilenet_v2", choices=["mobilenet_v2", "efficientnet_b0", "resnet18"])
    parser.add_argument("--epochs", type=int, default=20)
    args = parser.parse_args()

    py = sys.executable
    run_step([py, "-m", "ml.datasets.organize_dataset", "--source", str(args.raw_dir), "--output", str(args.processed_dir)])
    run_step([py, "-m", "ml.preprocessing.quality_check", "--data-dir", str(args.processed_dir / "train")])
    run_step([py, "-m", "ml.training.train", "--data-dir", str(args.processed_dir), "--output-dir", str(args.output_dir), "--architecture", args.architecture, "--epochs", str(args.epochs)])
    ckpt = args.output_dir / f"ecovision_{args.architecture}.pt"
    run_step([py, "-m", "ml.evaluation.evaluate", "--checkpoint", str(ckpt), "--test-dir", str(args.processed_dir / "test")])
    run_step([py, "-m", "ml.evaluation.visualize", "--report", "ml/evaluation/outputs/evaluation_report.json"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
