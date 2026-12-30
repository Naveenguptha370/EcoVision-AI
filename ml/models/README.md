# Trained Model Weights

Trained PyTorch checkpoints (`*.pt`, `*.pth`, `*.onnx`) are **not** committed to this repository.

## Why No Pre-bundled Accuracy Claims?

EcoVision AI follows strict scientific integrity: we never fabricate training runs, datasets, weights, or evaluation metrics.

## How to Train Your Own Weights

1. Review dataset licenses in `ml/datasets/dataset_registry.json`.
2. Download and extract datasets into `ml/datasets/raw/`.
3. Organize and split images:
   ```bash
   python -m ml.datasets.organize_dataset --source ml/datasets/raw/trashnet --output ml/datasets/processed
   ```
4. Check image quality:
   ```bash
   python -m ml.preprocessing.quality_check --data-dir ml/datasets/processed/train
   ```
5. Train MobileNetV2:
   ```bash
   python -m ml.training.train --data-dir ml/datasets/processed --output-dir ml/models --architecture mobilenet_v2 --epochs 20
   ```
6. Evaluate on the unseen test split:
   ```bash
   python -m ml.evaluation.evaluate --checkpoint ml/models/ecovision_mobilenetv2.pt --test-dir ml/datasets/processed/test
   ```
