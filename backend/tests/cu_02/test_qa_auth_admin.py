"""API de autenticación y administración con cuentas de prueba."""


import models


def test_cp09_registra_estudiante_institucional(api, db, google_identity):
    email = "nuevo@virtual.upt.pe"
    google_identity(email)
    with api() as client:
        login = client.post("/api/auth/login", json={"google_access_token": "qa-google-token"})
    assert login.status_code == 200
    assert login.json()["user"]["role"] == "student"
    assert db.query(models.DBUser).filter_by(email=email).one().name == "Cuenta OAuth QA"
