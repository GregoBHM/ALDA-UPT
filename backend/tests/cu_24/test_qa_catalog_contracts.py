"""Comprueba reglas faltantes o sin cobertura del catálogo de QA."""


import pytest


@pytest.mark.parametrize("settings", [
    {"gemini_key": "", "active_model": "gemini-2.5-flash"},
    {"gemini_key": "valor-de-prueba", "active_model": "modelo-inexistente"},
], ids=["clave-vacia", "modelo-invalido"])
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="El backend guarda estas configuraciones sin validarlas.")
def test_cp116_rechaza_clave_vacia_o_modelo_invalido(api, users, settings):
    with api(users["admin"]) as client:
        response = client.post("/api/admin/settings", json=settings)
    assert response.status_code in (400, 422)
