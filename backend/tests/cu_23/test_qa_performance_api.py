"""Límites del catálogo medidos sobre la API de CI con datos desechables."""


import models
from tests._measured_request import measured_request


def test_cp115_alta_y_baja_de_lista_blanca_son_inmediatas(api, users, db):
    email = "rendimiento@qa.example"
    path = "/api/admin/allowed-emails"
    with api(users["admin"]) as client:
        added = measured_request(client, "POST", path, 1, json={"email": email})
        assert added["email"] == email
        assert db.query(models.AllowedEmail).filter_by(email=email).count() == 1
        measured_request(client, "DELETE", f"{path}/{email}", 1)
    assert db.query(models.AllowedEmail).filter_by(email=email).count() == 0
