# EcoVision AI Architecture

EcoVision AI follows a clean layered architecture separating computer vision ML workflows, the FastAPI REST API, and the React/TypeScript web application.

## Layers

1. **Presentation Layer (`frontend/`)** — React 18, TypeScript, Tailwind CSS, Recharts.
2. **API Layer (`backend/app/api/routes/`)** — FastAPI routers for auth, classification, history, analytics, education, and RBAC admin.
3. **Service Layer (`backend/app/services/`)** — Upload validation, preprocessing, pluggable inference, SQL analytics, and recycling rule resolution.
4. **Data Layer (`backend/app/db/`)** — SQLAlchemy 2.0 ORM supporting SQLite (dev) and PostgreSQL (prod).
5. **ML Pipeline (`ml/`)** — Dataset registry, license-aware download helper, stratified splitter, augmentation transforms, transfer learning models, evaluation, and export.
