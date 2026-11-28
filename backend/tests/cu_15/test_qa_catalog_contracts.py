"""Comprueba reglas faltantes o sin cobertura del catálogo de QA."""


import pytest


@pytest.mark.parametrize("title,content", [("QA", "Contenido válido"), ("Aviso QA", "")],
                         ids=["titulo-corto", "contenido-vacio"])
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="El backend guarda el anuncio sin validar estos campos.")
def test_cp71_rechaza_anuncios_fuera_de_los_limites(api, users, title, content):
    with api(users["teacher"]) as client:
        response = client.post("/api/teacher/announcements", json={"title": title, "content": content})
    assert response.status_code == 422
