"""Límites del catálogo medidos sobre la API de CI con datos desechables."""


import models
from tests._measured_request import measured_request


def test_cp110_suspension_y_reactivacion_tardan_menos_de_un_segundo(api, users, db):
    uid = users["student"].id
    with api(users["admin"]) as client:
        for active in (False, True):
            changed = measured_request(client, "PUT", f"/api/admin/users/{uid}/status", 1, json={"is_active": active})
            assert changed["is_active"] is active
            db.expire_all()
            assert db.get(models.DBUser, uid).is_active is active
