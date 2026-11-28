"""Pruebas de integración de aulas, progreso y reportes con datos aislados."""


import models


def test_cp36_calificacion_se_guarda_solo_para_el_propio_intento(api, db, lab, users):
    attempt = db.query(models.Attempt).filter_by(student_id=users["student"].id).one()
    path = f"/api/student/attempts/{attempt.id}/rate"
    with api(users["other_student"]) as other:
        assert other.put(path, json={"rating": 1, "comment": "QA"}).status_code == 404
    with api(users["student"]) as client:
        assert client.put(path, json={"rating": 5}).status_code in (400, 422)
        response = client.put(path, json={"rating": 1, "comment": "QA"})
    assert response.status_code == 200
    db.refresh(attempt)
    assert attempt.ai_rating == 1
    assert attempt.ai_rating_comment == "QA"
