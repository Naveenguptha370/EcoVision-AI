# Contributing to EcoVision AI

Thank you for your interest in improving **EcoVision AI**!

## Development Workflow

1. Fork or branch from `main`.
2. Create a feature branch using a clear prefix:
   - `feat/...` for new features
   - `fix/...` for bug fixes
   - `docs/...` for documentation
   - `test/...` for tests
   - `ml/...` for machine learning pipeline changes
   - `refactor/...` for code restructuring
   - `chore/...` for maintenance
3. Follow **Conventional Commits** for commit messages.
4. Ensure tests and linters pass before opening a pull request.
5. Open a PR using the repository PR template and link related issues.

## Code Quality Standards

- **Backend (Python 3.11+ / FastAPI):** Type hints, Pydantic validation, `ruff`/`flake8` clean, `pytest` passing.
- **Frontend (React / TypeScript):** Strict TypeScript, ESLint + Prettier clean, `vitest` passing.
- **ML Pipeline:** Reproducible seeds, documented dataset licenses, honest evaluation metrics. Never commit fabricated weights, metrics, or large raw datasets.
- **Security:** Never commit `.env` files, API keys, passwords, or private tokens.

## Reporting Bugs & Suggesting Features

Use the GitHub Issue Templates in `.github/ISSUE_TEMPLATE/`.
