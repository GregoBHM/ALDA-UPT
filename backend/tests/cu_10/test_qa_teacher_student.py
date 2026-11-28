"""Pruebas de integración de aulas, progreso y reportes con datos aislados."""


import pytest


def test_cp49_cp74_cp78_cp79_anuncio_publicado_y_retirado(api, users):
    payload = {"title": "Aviso QA", "content": "Material de la próxima clase"}
    with api(users["teacher"]) as teacher, api(users["student"]) as student:
        published = teacher.post("/api/teacher/announcements", json=payload)
        assert published.status_code == 200
        announcement_id = published.json()["id"]
        own_announcements = teacher.get("/api/teacher/announcements").json()
        assert any(item["id"] == announcement_id for item in own_announcements)
        announcements = student.get("/api/student/announcements").json()
        assert [(item["id"], item["content"]) for item in announcements] == [(announcement_id, payload["content"])]

        path = f"/api/teacher/announcements/{announcement_id}"
        with api(users["other_teacher"]) as other:
            assert other.delete(path).status_code == 404
        assert teacher.delete(path).status_code == 200
        assert student.get("/api/student/announcements").json() == []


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
