"""Pruebas de integración de aulas, progreso y reportes con datos aislados."""





def test_cp28_cp64_casos_ocultos_se_excluyen_del_catalogo(api, users):
    cases = [
        {"input_data": "1 2", "expected_output": "3"},
        {"input_data": "9 1", "expected_output": "10", "is_hidden": True},
    ]
    with api(users["teacher"]) as teacher:
        created = teacher.post("/api/teacher/labs", json={"title": "Sumar", "test_cases": cases})
        assert created.status_code == 200
    with api(users["student"]) as student:
        response = student.get("/api/student/labs")
    assert response.status_code == 200
    visible, = response.json()
    assert visible["id"] == created.json()["id"]
    assert visible["test_cases"] == cases[:1]
    assert visible["total_test_cases"] == 2
