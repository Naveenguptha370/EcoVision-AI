"""Shared pytest fixtures for EcoVision AI backend and ML tests."""

from __future__ import annotations

import io
import os
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from PIL import Image

os.environ.setdefault("DATABASE_URL", "sqlite:///./test_ecovision.db")
os.environ.setdefault("SECRET_KEY", "test-secret-key-for-pytest-only")

from backend.app.db.database import Base, SessionLocal, engine
from backend.app.db.seed import seed_database
from backend.app.main import app


@pytest.fixture(autouse=True)
def reset_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        seed_database(db)
    yield
    Base.metadata.drop_all(bind=engine)
    db_file = Path("test_ecovision.db")
    if db_file.exists():
        try:
            db_file.unlink()
        except OSError:
            pass


@pytest.fixture
def client() -> TestClient:
    with TestClient(app) as c:
        yield c


def make_test_image(color=(40, 180, 60), size=(128, 128), fmt="PNG") -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", size, color=color).save(buf, format=fmt)
    return buf.getvalue()
