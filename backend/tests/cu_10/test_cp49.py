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
