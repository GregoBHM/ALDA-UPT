"""Pruebas de integración de aulas, progreso y reportes con datos aislados."""


import pytest


@pytest.mark.parametrize(
    ("method", "path", "payload"),
    [
        ("POST", "/api/teacher/announcements", {"title": "Aviso", "content": "Aviso para el aula"}),
        ("GET", "/api/teacher/stats", None),
        ("GET", "/api/teacher/error-analytics", None),
        ("POST", "/api/teacher/knowledge", {"title": "Material", "content": "Apuntes de QA"}),
        ("DELETE", "/api/teacher/knowledge/knowledge_qa", None),
        ("GET", "/api/teacher/reports/export-excel", None),
    ],
    ids=["cp48-cp73", "cp53", "cp58", "cp83", "cp88", "cp93"],
)
def test_acceso_docente_restringido(api, users, method, path, payload):
    with api(users["student"]) as client:
        assert client.request(method, path, json=payload).status_code == 403
    with api() as client:
        assert client.request(method, path, json=payload).status_code == 401
