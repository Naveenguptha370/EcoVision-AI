"""Classification, upload validation, history, analytics, and education tests."""

from tests.conftest import make_test_image


def test_upload_classification_and_analytics_flow(client):
    img_bytes = make_test_image(color=(30, 180, 40), size=(128, 128), fmt="PNG")
    res = client.post(
        "/api/v1/classifications/predict",
        files={"file": ("leaf.png", img_bytes, "image/png")},
    )
    assert res.status_code == 201
    body = res.json()
    assert body["predicted_category"]
    assert 0.0 <= body["confidence"] <= 1.0
    assert len(body["top_predictions"]) == 3
    assert body["is_uncertain"] is True  # No trained weights bundled

    cid = body["id"]
    detail = client.get(f"/api/v1/classifications/{cid}")
    assert detail.status_code == 200

    fb = client.post(
        f"/api/v1/classifications/{cid}/feedback",
        json={"is_correct": True, "comment": "Looks reasonable"},
    )
    assert fb.status_code == 201

    hist = client.get("/api/v1/history")
    assert hist.status_code == 200
    assert hist.json()["total"] == 1

    analytics = client.get("/api/v1/analytics/summary")
    assert analytics.status_code == 200
    assert analytics.json()["total_analyzed"] == 1
    assert len(analytics.json()["weekly_trend"]) == 7


def test_invalid_image_upload_rejected(client):
    res = client.post(
        "/api/v1/classifications/predict",
        files={"file": ("fake.png", b"not-an-image-at-all", "image/png")},
    )
    assert res.status_code == 400
    assert res.json()["error"]["code"] == "invalid_image"


def test_unsupported_mime_type_rejected(client):
    res = client.post(
        "/api/v1/classifications/predict",
        files={"file": ("doc.txt", b"hello world", "text/plain")},
    )
    assert res.status_code == 400


def test_camera_endpoint(client):
    img_bytes = make_test_image(color=(200, 160, 80), size=(128, 128), fmt="JPEG")
    res = client.post(
        "/api/v1/classifications/camera",
        files={"file": ("frame.jpg", img_bytes, "image/jpeg")},
    )
    assert res.status_code == 201
    assert res.json()["source"] == "camera"


def test_education_rules_seeded(client):
    res = client.get("/api/v1/education/rules")
    assert res.status_code == 200
    assert len(res.json()) == 10
