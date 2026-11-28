"""Límites del catálogo medidos sobre la API de CI con datos desechables."""


from services.assistant_service import AssistantService
from tests._measured_request import measured_request


def test_cp120_configuracion_persistida_se_aplica_en_menos_de_un_segundo(api, users, db):
    with api(users["admin"]) as client:
        measured_request(client, "POST", "/api/admin/settings", 1,
                         json={"active_model": "gpt-qa", "openai_key": "valor-de-prueba"})
    model, _key, enabled = AssistantService()._resolve_provider(db)
    assert model == "gpt-qa"
    assert enabled is True
