"""Authentication, profile, and RBAC tests."""


def test_register_login_and_profile_flow(client):
    reg = client.post(
        "/api/v1/auth/register",
        json={
            "email": "user@example.com",
            "full_name": "Eco Tester",
            "password": "StrongPassword123!",
            "location": "Hyderabad",
        },
    )
    assert reg.status_code == 201
    assert reg.json()["email"] == "user@example.com"
    assert "hashed_password" not in reg.json()

    dup = client.post(
        "/api/v1/auth/register",
        json={"email": "user@example.com", "full_name": "Dup", "password": "StrongPassword123!"},
    )
    assert dup.status_code == 409

    login = client.post(
        "/api/v1/auth/login",
        json={"email": "user@example.com", "password": "StrongPassword123!"},
    )
    assert login.status_code == 200
    token = login.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    me = client.get("/api/v1/users/me", headers=headers)
    assert me.status_code == 200
    assert me.json()["location"] == "Hyderabad"

    upd = client.patch("/api/v1/users/me", json={"full_name": "Eco Updated"}, headers=headers)
    assert upd.status_code == 200
    assert upd.json()["full_name"] == "Eco Updated"

    # Standard user cannot access admin routes
    admin_res = client.get("/api/v1/admin/overview", headers=headers)
    assert admin_res.status_code == 403


def test_unauthenticated_protected_routes_fail(client):
    assert client.get("/api/v1/users/me").status_code == 401
    assert client.get("/api/v1/admin/overview").status_code == 401
    assert client.get("/api/v1/admin/users").status_code == 401


def test_invalid_login_rejected(client):
    res = client.post(
        "/api/v1/auth/login",
        json={"email": "missing@example.com", "password": "wrong"},
    )
    assert res.status_code == 401
