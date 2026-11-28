"""Pruebas de integración de aulas, progreso y reportes con datos aislados."""


import pytest


@pytest.mark.parametrize(
    ("title", "content"),
    [("", "Aviso válido de QA"), ("   ", "Aviso válido de QA"), ("Aviso QA", "Corto")],
    ids=["titulo-vacio", "titulo-espacios", "contenido-corto"],
)
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="El esquema acepta anuncios inválidos.")
def test_cp46_rechaza_anuncios_invalidos(api, users, title, content):
    with api(users["teacher"]) as teacher:
        response = teacher.post("/api/teacher/announcements", json={"title": title, "content": content})
    assert response.status_code == 422
