# MobileNetV2 Baseline Training Runbook (Issue #77)

1. Review dataset licenses in `ml/datasets/dataset_registry.json`.
2. Download TrashNet and/or TACO into `ml/datasets/raw/<dataset_id>/`.
3. Execute the full reproducible pipeline:
   ```bash
   python scripts/train_baseline.py --raw-dir ml/datasets/raw/trashnet --architecture mobilenet_v2 --epochs 20
   ```
4. Commit **only** the verified `evaluation_report.json` summary and generated plots — never raw images or unverified metrics.
