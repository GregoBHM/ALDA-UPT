"""Pruebas de integración de aulas, progreso y reportes con datos aislados."""





def test_cp56_cp59_analisis_agrupa_errores_desde_el_historial(api, lab, users):
    with api(users["teacher"]) as teacher:
        response = teacher.get("/api/teacher/error-analytics")
    assert response.status_code == 200
    data = response.json()
    assert data["total_analyzed"] == 2
    assert {"pattern": "Errores de sintaxis", "count": 1} in data["error_patterns"]
