"""Pruebas de integración de aulas, progreso y reportes con datos aislados."""


import models


def test_cp11_cp13_cp14_progreso_agrupa_e_isla_intentos(api, db, lab, users):
    student = users["student"]
    other_student = users["other_student"]
    own_attempt = db.query(models.Attempt).filter_by(student_id=student.id).one()
    with api(student) as client:
        progress = client.get(f"/api/student/progress/{other_student.email}")
    assert progress.status_code == 200
    data = progress.json()
    assert data["total_attempts"] == 1
    assert data["solved_count"] == 1
    assert data["total_labs"] == 1
    assert [item["id"] for item in data["recent_activity"]] == [str(own_attempt.id)]
