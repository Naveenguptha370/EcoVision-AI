# Model Card Template — EcoVision AI

- **Model Architecture:** `<mobilenet_v2 | efficientnet_b0 | resnet18>`
- **Checkpoint SHA-256:** `<digest>`
- **Training Date:** `<YYYY-MM-DD>`
- **Datasets & Licenses:** `<list upstream datasets and verified licenses>`
- **Split Ratios / Seed:** `<70/15/15, seed=42>`

## Evaluation Metrics (Held-Out Test Split Only)

| Metric | Value |
|---|---:|
| Accuracy | TBD |
| Macro Precision | TBD |
| Macro Recall | TBD |
| Macro F1 | TBD |
| Weighted F1 | TBD |

## Known Biases & Failure Modes

- Studio-background datasets generalize poorly to cluttered outdoor or dimly lit bins.
- Soiled or composite packaging cannot always be separated visually from recyclable counterparts.
