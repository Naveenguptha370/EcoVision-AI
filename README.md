# EcoVision AI — Intelligent Waste Classification & Management System

[![Backend CI](https://github.com/Naveenguptha370/EcoVision-AI/actions/workflows/backend-ci.yml/badge.svg)](https://github.com/Naveenguptha370/EcoVision-AI/actions/workflows/backend-ci.yml)
[![Frontend CI](https://github.com/Naveenguptha370/EcoVision-AI/actions/workflows/frontend-ci.yml/badge.svg)](https://github.com/Naveenguptha370/EcoVision-AI/actions/workflows/frontend-ci.yml)
[![Docker Build](https://github.com/Naveenguptha370/EcoVision-AI/actions/workflows/docker-ci.yml/badge.svg)](https://github.com/Naveenguptha370/EcoVision-AI/actions/workflows/docker-ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 1. Project Description

**EcoVision AI** is a full-stack computer vision platform that identifies waste materials and guides users on proper segregation across **10 primary waste categories** while clearly distinguishing *material identification* from *recyclability*.

## 2. Problem Statement

Incorrect waste sorting ("wish-cycling", food contamination, and confusion over composite or hazardous materials) degrades recycling streams worldwide. Individuals, schools, and facilities need accessible tools that identify materials **and** communicate uncertainty and local recycling caveats honestly.

## 3. Objectives

- Classify uploaded images and live camera frames across 10 waste categories.
- Communicate confidence, Top-K alternatives, and uncertainty warnings clearly.
- Separate *material identity* from *recyclability* (`recyclable`, `conditional`, `non_recyclable`).
- Provide real-data analytics dashboards, classification history, and recycling education.
- Deliver a secure, tested, Docker-ready full-stack application with automated CI/CD.

## 4. Primary Classification Categories

| ID | Category | Default Recyclability | Suggested Bin |
|---:|---|---|---|
| 0 | Plastic | Conditional | Blue |
| 1 | Paper | Recyclable | Blue |
| 2 | Cardboard | Recyclable | Blue |
| 3 | Glass | Recyclable | Green |
| 4 | Metal | Recyclable | Yellow |
| 5 | Organic Waste | Non-Recyclable (Compostable) | Brown |
| 6 | Electronic Waste | Conditional (Certified E-Waste) | Purple |
| 7 | General Waste | Non-Recyclable | Black |
| 8 | Other Recyclable Materials | Conditional (Drop-Off) | Teal |
| 9 | Other Non-Recyclable Materials | Non-Recyclable | Gray |

## 5. Key Features

- **AI Waste Detection:** Image upload, magic-byte validation, preprocessing, Top-K predictions, confidence meter, and uncertainty warnings.
- **Real-Time Camera Detection:** Webcam/mobile camera capture with permission handling, pause/resume controls, and instant feedback.
- **Real-Data Dashboard & Analytics:** Total analyzed, recyclable/conditional/non-recyclable counts, material distribution, weekly/monthly trends.
- **Recycling Education:** Disposal guidance, contamination warnings, and environmental facts for all 10 categories.
- **User Management & Auth:** Registration, login, logout, profile editing, PBKDF2-HMAC-SHA256 hashing, JWT bearer auth.
- **Admin Dashboard:** RBAC-protected user overview, usage statistics, model status, dataset registry inspection, and system health.

## 6. Technology Stack

- **ML / Computer Vision:** Python 3.12, PyTorch, torchvision (`MobileNetV2`, `EfficientNet-B0`, `ResNet18`), OpenCV, NumPy, Pandas, scikit-learn, Matplotlib, Pillow.
- **Backend:** FastAPI, SQLAlchemy 2.0, Pydantic v2, SQLite (dev) / PostgreSQL (prod), PyJWT.
- **Frontend:** React 18, TypeScript, Vite, Tailwind CSS, Recharts, Lucide Icons, React Router.
- **Testing & Quality:** Pytest, HTTPX, Ruff, Vitest, Testing Library, ESLint, Prettier.
- **DevOps:** Docker, Docker Compose, Nginx, GitHub Actions CI/CD.

## 7. Architecture Diagram

```mermaid
flowchart LR
    U[User / Browser / Mobile Camera] --> FE[React + TypeScript + Tailwind UI]
    FE -->|REST JSON / Multipart| API[FastAPI Backend API]
    API --> AUTH[JWT + PBKDF2 + RBAC]
    API --> PREP[Image Validation & Preprocessing]
    PREP --> INF[Inference Service]
    INF -->|PyTorch checkpoint if present| ML[ml/ Transfer Learning Pipeline]
    API --> DB[(SQLite / PostgreSQL)]
    DB --> AN[Real-Data Analytics Service]
    DB --> ED[Recycling Education Rules]
```

## 8. Repository Structure

```text
EcoVision-AI/
├── frontend/               # React + TypeScript + Vite + Tailwind app (12 pages)
├── backend/                # FastAPI REST API, ORM models, services, RBAC security
├── ml/
│   ├── categories.py       # Canonical 10-class waste ontology
│   ├── datasets/           # Registry, license notes, downloader, stratified splitter
│   ├── preprocessing/      # Transforms, augmentation, image quality audit
│   ├── training/           # Model factory, class-weighted losses, train loop, export
│   ├── evaluation/         # Metrics calculator & Matplotlib visualization
│   ├── inference/          # Standalone CLI predictor
│   └── models/             # Target folder for trained checkpoints (not committed)
├── tests/                  # Pytest unit & integration suite
├── docs/                   # Architecture, API, deployment, and security guides
├── scripts/                # DB seed and dev startup helpers
├── docker/                 # Backend/Frontend Dockerfiles and Nginx config
├── .github/                # CI/CD workflows, issue templates, PR template
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
└── LICENSE
```

## 9. Installation & Local Setup

```bash
git clone https://github.com/Naveenguptha370/EcoVision-AI.git
cd EcoVision-AI
cp .env.example .env

# Backend
python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt -r backend/requirements-dev.txt scikit-learn
uvicorn backend.app.main:app --reload --port 8000

# Frontend (new terminal)
cd frontend
npm install
npm run dev
```

Or run with Docker Compose:

```bash
docker compose up --build
```

## 10. Configuration

Copy `.env.example` to `.env` and configure `SECRET_KEY`, `DATABASE_URL`, `MAX_UPLOAD_SIZE_MB`, `MODEL_PATH`, `MODEL_CONFIDENCE_THRESHOLD`, `CORS_ORIGINS`, optional `INITIAL_ADMIN_EMAIL`/`INITIAL_ADMIN_PASSWORD`, and `VITE_API_BASE_URL`.

## 11. API Documentation

Interactive Swagger UI is served at `http://localhost:8000/docs`. Full endpoint reference: [docs/api.md](docs/api.md).

## 12. Dataset Information & Model Training

Raw datasets and trained weights are **never** committed to Git. Verified public datasets and licenses are documented in [`ml/datasets/dataset_registry.json`](ml/datasets/dataset_registry.json) (TrashNet, TACO `CC BY 4.0`, Waste Classification Data).

```bash
# Inspect registered datasets & licenses
python -m ml.datasets.download_datasets --list

# Organize & split into train/val/test
python -m ml.datasets.organize_dataset --source ml/datasets/raw/trashnet --output ml/datasets/processed

# Audit image quality & class balance
python -m ml.preprocessing.quality_check --data-dir ml/datasets/processed/train

# Train MobileNetV2
python -m ml.training.train --data-dir ml/datasets/processed --output-dir ml/models --architecture mobilenet_v2 --epochs 20

# Evaluate & plot confusion matrix / per-class F1
python -m ml.evaluation.evaluate --checkpoint ml/models/ecovision_mobilenetv2.pt --test-dir ml/datasets/processed/test
python -m ml.evaluation.visualize --report ml/evaluation/outputs/evaluation_report.json
```

## 13. Model Evaluation Policy & Limitations

- **Zero fabricated metrics:** No pre-bundled model accuracy, precision, recall, or F1 claims are included because no dataset training run was executed in this repository environment.
- **Transparent baseline mode:** When no trained checkpoint exists at `MODEL_PATH`, the API sets `model_loaded: false`, flags `is_uncertain: true`, and displays a visible **Demo Baseline Mode** banner in the UI.
- **Real-world caveats:** Recyclability depends on food contamination, resin codes, composite materials, and municipal rules.

## 14. Future Scope

- Multi-object YOLO bounding-box detection in both upload and live camera modes.
- Batch image upload and CSV/JSON history export.
- Municipal location-based recycling rule integrations.
- Model drift monitoring and active learning feedback loop.

## 15. Contributing & License

See [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), and [SECURITY.md](SECURITY.md). Licensed under the [MIT License](LICENSE).
