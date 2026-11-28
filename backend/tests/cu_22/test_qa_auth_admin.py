"""API de autenticación y administración con cuentas de prueba."""





def test_cp109_suspension_durante_login_y_reactivacion(api, users, google_identity):
    student = users["student"]
    google_identity(student.email)
    path = f"/api/admin/users/{student.id}/status"
    payload = {"google_access_token": "qa-google-token"}
    with api(users["admin"]) as admin, api() as client:
        assert client.post("/api/auth/login", json=payload).status_code == 200
        blocked = admin.put(path, json={"is_active": False})
        assert blocked.status_code == 200
        assert blocked.json()["is_active"] is False
        rejected = client.post("/api/auth/login", json=payload)
        assert rejected.status_code == 403
        assert rejected.json()["detail"] == "BANNED_USER"
        assert client.get("/api/auth/me").status_code == 401
        assert admin.put(path, json={"is_active": True}).status_code == 200
        assert client.post("/api/auth/login", json=payload).status_code == 200
