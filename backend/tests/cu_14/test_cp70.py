"""Límites del catálogo medidos sobre la API de CI con datos desechables."""


import models
from tests._measured_request import measured_request


def test_cp70_elimina_laboratorio_y_cincuenta_intentos_en_menos_de_dos_segundos(api, users, db):
    lab = models.Laboratory(title="Laboratorio para eliminar", teacher_id=users["teacher"].id)
    db.add(lab)
    db.flush()
    lab_id = lab.id
    db.add_all([
        models.Attempt(student_id=users["student"].id, laboratory_id=lab_id,
                       attempt_number=i, code_snapshot="print(2)")
        for i in range(1, 51)
    ])
    db.commit()
    with api(users["teacher"]) as client:
        measured_request(client, "DELETE", f"/api/teacher/labs/{lab_id}", 2)
    db.expire_all()
    assert db.query(models.Laboratory).filter_by(id=lab_id).count() == 0
    assert db.query(models.Attempt).filter_by(laboratory_id=lab_id).count() == 0
