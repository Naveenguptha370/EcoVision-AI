# Changelog

All notable changes to **EcoVision AI** are documented in this file.

## [1.0.0] - 2026-12-30

### Added
- Canonical 10-class waste taxonomy separating material identification from recyclability.
- Reproducible ML pipeline (`ml/`) with dataset registry, stratified splitting, augmentation, MobileNetV2/EfficientNet-B0/ResNet18 training, TorchScript/ONNX export, evaluation, and Matplotlib reporting.
- FastAPI backend (`backend/`) with PBKDF2-HMAC-SHA256 hashing, JWT auth, RBAC admin console, secure image validation, pluggable inference with transparent baseline mode, real-data SQL analytics, and recycling education rules.
- React 18 + TypeScript + Tailwind CSS frontend (`frontend/`) with all 12 required pages and webcam detection.
- Docker Compose, Nginx configuration, pytest/Vitest test suites, and green GitHub Actions CI/CD workflows.
