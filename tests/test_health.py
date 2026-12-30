"""Tests for root, health, model metadata, and categories endpoints."""


def test_root_endpoint(client):
    res = client.get("/")
    assert res.status_code == 200
    assert res.json()["app"] == "EcoVision AI"


def test_health_endpoint(client):
    res = client.get("/api/v1/health")
    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "ok"
    assert body["database"] == "connected"
    assert "model_loaded" in body


def test_categories_has_all_ten_classes(client):
    res = client.get("/api/v1/categories")
    assert res.status_code == 200
    cats = res.json()["categories"]
    assert len(cats) == 10
    keys = {c["key"] for c in cats}
    assert "plastic" in keys and "electronic_waste" in keys and "other_non_recyclable" in keys


def test_model_info_endpoint(client):
    res = client.get("/api/v1/model/info")
    assert res.status_code == 200
    assert res.json()["num_classes"] == 10
