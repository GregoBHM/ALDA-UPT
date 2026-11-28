"""Pruebas de integración de aulas, progreso y reportes con datos aislados."""


import pytest


@pytest.mark.xfail(strict=True, raises=AssertionError, reason="El esquema permite retos sin casos de prueba.")
def test_cp63_laboratorio_requiere_como_minimo_un_caso(api, users):
    with api(users["teacher"]) as teacher:
        response = teacher.post("/api/teacher/labs", json={"title": "Reto sin casos", "test_cases": []})
    assert response.status_code == 422
