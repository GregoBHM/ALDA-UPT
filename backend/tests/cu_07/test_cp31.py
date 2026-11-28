import json
from unittest.mock import Mock
import pytest
from fastapi import HTTPException
from schemas.student import AssistantRequest


def test_cp31_construye_contexto_codigo_consola_e_intencion(service, solicitud):
    contents, question = service._build_contents(
        solicitud.messages, solicitud.code, solicitud.language,
        solicitud.terminal_output, lab_context="[LABORATORIO ACTIVO]: Suma de 1 a N\n"
    )
    prompt = contents[-1]["parts"][0]["text"]
    assert contents[-1]["role"] == "user"
    assert question == "¿Por qué me da error?"
    for expected in (
        "Suma de 1 a N", "PYTHON", "printsdsdsd", "NameError",
        "¿Por qué me da error?", "CONTEXTO DE EJECUCIÓN",
    ):
        assert expected in prompt


@pytest.mark.parametrize("raw", [
    '{"text":"Revisa el nombre de la función","quick_replies":["¿Qué es NameError?"]}',
    '```json\n{"text":"Revisa el nombre de la función"}\n```',
    'Respuesta: {"text":"Revisa el nombre de la función"} final',
])
def test_cp31_interpreta_respuesta_json(service, raw):
    assert service._extract_json(raw)["text"] == "Revisa el nombre de la función"


def test_cp31_procesa_respuesta_simulada_sin_proveedor_real(service, solicitud, monkeypatch):
    provider = Mock(return_value=json.dumps({
        "text": "¿Qué función de Python permite mostrar texto en pantalla?",
        "quick_replies": ["¿Qué significa NameError?"],
        "interaction": None,
    }))
    monkeypatch.setattr(service, "_resolve_provider", lambda _db: ("gemini-2.5-flash", "fake-not-a-key", False))
    monkeypatch.setattr(service, "_get_lab_context", lambda _db, _id: "")
    monkeypatch.setattr(service, "_get_rag_context", lambda *_args: "")
    monkeypatch.setattr(service, "_call_gemini", provider)
    result = service.ask(Mock(), user_id="", req=solicitud)
    assert "¿Qué función" in result["reply"]
    assert result["quick_replies"] == ["¿Qué significa NameError?"]
    assert result["attempt_id"] is None
    provider.assert_called_once()


def test_cp31_rechaza_consulta_sin_mensajes(service):
    with pytest.raises(HTTPException) as err:
        service.ask(Mock(), user_id="", req=AssistantRequest(messages=[]))
    assert err.value.status_code == 400
    assert "al menos un mensaje" in err.value.detail


def test_cp31_manejo_respuesta_no_json_es_explicito(service, solicitud, monkeypatch):
    """El fallback es un texto sin sugerencias; NO certifica calidad socrática."""
    monkeypatch.setattr(service, "_resolve_provider", lambda _db: ("gemini-2.5-flash", "fake-not-a-key", False))
    monkeypatch.setattr(service, "_get_lab_context", lambda *_args: "")
    monkeypatch.setattr(service, "_get_rag_context", lambda *_args: "")
    monkeypatch.setattr(service, "_call_gemini", lambda *_args: "Revisa el nombre de la función.")
    result = service.ask(Mock(), user_id="", req=solicitud)
    assert result["reply"] == "Revisa el nombre de la función."
    assert result["quick_replies"] == []
    assert result["interaction"] is None
