"""Pruebas de integración de aulas, progreso y reportes con datos aislados."""





def test_cp51_cp54_estadisticas_calculadas_con_intentos_persistidos(api, lab, users):
    with api(users["teacher"]) as teacher:
        response = teacher.get("/api/teacher/stats")
    assert response.status_code == 200
    data = response.json()
    assert data["total_students"] == 2
    assert data["total_labs"] == 1
    assert data["total_attempts"] == 2
