"""API de autenticación y administración con cuentas de prueba."""


import pytest


@pytest.mark.parametrize(
    ("method", "path", "payload"),
    [
        ("PUT", "/api/admin/users/{id}/role", {"role": "teacher"}),
        ("PUT", "/api/admin/users/{id}/status", {"is_active": False}),
        ("POST", "/api/admin/allowed-emails", {"email": "externo@example.test"}),
        ("POST", "/api/admin/settings", {"active_model": "gemini-2.5-flash"}),
    ],
    ids=["cp103", "cp108", "cp113", "cp118"],
)
def test_operaciones_admin_restringidas(api, users, method, path, payload):
    path = path.format(id=users["student"].id)
    for role in ("student", "teacher"):
        with api(users[role]) as client:
            assert client.request(method, path, json=payload).status_code == 403
    with api() as client:
        assert client.request(method, path, json=payload).status_code == 401
