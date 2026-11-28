"""Límites del catálogo medidos sobre la API de CI con datos desechables."""


import models
from tests._measured_request import measured_request


def test_cp105_cambio_de_rol_persiste_en_menos_de_un_segundo(api, users, db):
    uid = users["student"].id
    with api(users["admin"]) as client:
        changed = measured_request(client, "PUT", f"/api/admin/users/{uid}/role", 1, json={"role": "teacher"})
    assert changed["role"] == "teacher"
    assert db.get(models.DBUser, uid).role == models.UserRole.teacher
