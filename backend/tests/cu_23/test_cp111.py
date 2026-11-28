"""API de autenticación y administración con cuentas de prueba."""


import pytest


@pytest.mark.xfail(strict=True, raises=AssertionError, reason="El endpoint no valida el formato del correo.")
def test_cp111_lista_blanca_rechaza_correo_sin_formato(api, users):
    with api(users["admin"]) as admin:
        response = admin.post("/api/admin/allowed-emails", json={"email": "correo-invalido"})
    assert response.status_code in (400, 422)
