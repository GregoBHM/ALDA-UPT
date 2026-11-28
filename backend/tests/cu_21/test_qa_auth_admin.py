"""API de autenticación y administración con cuentas de prueba."""





def test_cp104_rol_actualizado_en_api_y_permisos(api, users):
    student = users["student"]
    with api(student) as client, api(users["admin"]) as admin:
        assert client.get("/api/teacher/stats").status_code == 403
        result = admin.put(f"/api/admin/users/{student.id}/role", json={"role": "teacher"})
        assert result.status_code == 200
        assert result.json()["role"] == "teacher"
        assert client.get("/api/auth/me").json()["role"] == "teacher"
        assert client.get("/api/teacher/stats").status_code == 200
