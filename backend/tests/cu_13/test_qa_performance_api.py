"""Límites del catálogo medidos sobre la API de CI con datos desechables."""


from uuid import UUID
import models
from tests._measured_request import measured_request


def test_cp65_crea_diez_casos_en_menos_de_tres_segundos(api, users, db):
    payload = {
        "title": "Laboratorio de rendimiento",
        "test_cases": [{"input_data": str(i), "expected_output": str(i * 2)} for i in range(10)],
    }
    with api(users["teacher"]) as client:
        created = measured_request(client, "POST", "/api/teacher/labs", 3, json=payload)
    lab_id = UUID(created["id"])
    assert db.query(models.TestCase).filter_by(laboratory_id=lab_id).count() == 10
