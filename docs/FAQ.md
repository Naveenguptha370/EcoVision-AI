# EcoVision AI — FAQ

## Setup & Environment
- **Can I run EcoVision AI locally without a GPU?** Yes. CPU inference works for development and testing; configure GPU acceleration only when running high-throughput PyTorch training or batch inference.
- **Where should secrets and environment settings live?** Copy `.env.example` to `.env` locally and never commit `.env` to Git.

## Computer Vision & Classification
- **What if model weights are missing?** Check `docs/training-runbook.md` for dataset setup, training commands, and weight placement.
- **How should API changes be verified?** See `docs/api.md` and `docs/testing-guide.md`.

## Contributions
- Follow `CONTRIBUTING.md` and open changes via a feature branch and Pull Request.
