# Convenience root Dockerfile targeting the EcoVision AI backend API
FROM python:3.12-slim
WORKDIR /app
COPY backend/requirements.txt ./backend/requirements.txt
RUN pip install --no-cache-dir -r backend/requirements.txt
COPY backend ./backend
COPY ml/__init__.py ./ml/__init__.py
COPY ml/categories.py ./ml/categories.py
COPY ml/datasets/dataset_registry.json ./ml/datasets/dataset_registry.json
EXPOSE 8000
CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
