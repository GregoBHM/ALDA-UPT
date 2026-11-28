"""API de autenticación y administración con cuentas de prueba."""


from core.security import COOKIE_NAME


def test_cp04_cp09_integracion_login_con_token_y_dominio(api, users, google_identity):
    student = users["student"]
    google_identity(student.email)
    with api() as client:
        login = client.post("/api/auth/login", json={"google_access_token": "qa-google-token"})
        assert login.status_code == 200
        assert login.json()["user"]["id"] == str(student.id)
        assert COOKIE_NAME in login.cookies
        assert client.get("/api/auth/me").json()["id"] == str(student.id)

    google_identity("externo@example.test")
    with api() as client:
        login = client.post("/api/auth/login", json={"google_access_token": "qa-google-token"})
        assert login.status_code == 403
        assert COOKIE_NAME not in login.cookies
