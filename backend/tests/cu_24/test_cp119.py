"""API de autenticación y administración con cuentas de prueba."""


from services.assistant_service import AssistantService


def test_cp119_configuracion_persistida_selecciona_proveedor_del_tutor(api, users, db):
    with api(users["admin"]) as admin:
        response = admin.post(
            "/api/admin/settings", json={"active_model": "gpt-qa", "openai_key": "clave-ficticia"}
        )
    assert response.status_code == 200
    model, key, is_openai = AssistantService()._resolve_provider(db)
    assert model == "gpt-qa"
    assert key == "clave-ficticia"
    assert is_openai is True
