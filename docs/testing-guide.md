# Testing & Quality Assurance Guide

## Backend & ML Tests

```bash
pip install -r backend/requirements.txt -r backend/requirements-dev.txt scikit-learn
ruff check backend ml tests
pytest -v
```

## Frontend Tests, Lint & Build

```bash
cd frontend
npm install
npm run lint
npm test
npm run build
```

## Docker Build Verification

```bash
docker build -f docker/backend.Dockerfile -t ecovision-backend:test .
docker build -f docker/frontend.Dockerfile -t ecovision-frontend:test .
```

## End-to-End Tests (Playwright)

```bash
cd frontend
npx playwright install chromium
npx playwright test
```
