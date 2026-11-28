"""Pruebas de integración de aulas, progreso y reportes con datos aislados."""


import models


def test_cp66_cp68_cp69_eliminar_propio_y_borrar_intentos_asociados(api, db, lab, users):
    lab_id = lab.id
    db.add(models.TestCase(laboratory_id=lab_id, input_data="1", expected_output="1"))
    db.commit()
    path = f"/api/teacher/labs/{lab_id}"
    with api(users["other_teacher"]) as other:
        assert other.delete(path).status_code == 403
    assert db.query(models.Attempt).filter_by(laboratory_id=lab_id).count() == 2
    with api(users["teacher"]) as teacher:
        assert teacher.delete(path).status_code == 200
    assert db.query(models.Attempt).filter_by(laboratory_id=lab_id).count() == 0
    assert db.query(models.TestCase).filter_by(laboratory_id=lab_id).count() == 0
