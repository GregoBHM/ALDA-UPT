"""API de autenticación y administración con cuentas de prueba."""


import pytest


def test_cp114_alta_y_baja_en_lista_blanca_afecta_login(api, users, google_identity):
    email = "invitado@example.test"
    google_identity(email)
    payload = {"google_access_token": "qa-google-token"}
    with api(users["admin"]) as admin, api() as client:
        assert client.post("/api/auth/login", json=payload).status_code == 403
        created = admin.post("/api/admin/allowed-emails", json={"email": email.upper()})
        assert created.status_code == 200
        assert created.json()["email"] == email
        assert client.post("/api/auth/login", json=payload).status_code == 200
        assert admin.delete(f"/api/admin/allowed-emails/{email}").status_code == 200
        assert client.post("/api/auth/login", json=payload).status_code == 403


@pytest.mark.xfail(strict=True, raises=AssertionError, reason="El endpoint no valida el formato del correo.")
def test_cp111_lista_blanca_rechaza_correo_sin_formato(api, users):
    with api(users["admin"]) as admin:
        response = admin.post("/api/admin/allowed-emails", json={"email": "correo-invalido"})
    assert response.status_code in (400, 422)
