"""Tests for POST /api/v1/classifications/batch endpoint."""

from tests.conftest import make_test_image


def test_batch_classification_mixed_valid_and_invalid(client):
    good = make_test_image(color=(40, 180, 50), size=(96, 96), fmt="PNG")
    res = client.post(
        "/api/v1/classifications/batch",
        files=[
            ("files", ("leaf.png", good, "image/png")),
            ("files", ("bad.png", b"not-an-image", "image/png")),
        ],
    )
    assert res.status_code == 200
    body = res.json()
    assert body["submitted"] == 2
    assert body["succeeded"] == 1
    assert body["failed"] == 1
