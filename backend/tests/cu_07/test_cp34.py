import asyncio
from types import SimpleNamespace
from unittest.mock import Mock
from uuid import uuid4


def _db_contexto(laboratory_id, title, hidden_marker):
    """La ORM devuelve datos simulados; no abre conexión a PostgreSQL."""
    lab = SimpleNamespace(title=title, description="Calcular suma", difficulty="easy")
    visible = SimpleNamespace(is_hidden=False, input_data="4", expected_output="10")
    hidden = SimpleNamespace(is_hidden=True, input_data=hidden_marker, expected_output="999")
    q_lab, q_cases = Mock(), Mock()
    q_lab.filter.return_value.first.return_value = lab
    q_cases.filter.return_value.all.return_value = [visible, hidden]
    db = Mock()
    db.query.side_effect = [q_lab, q_cases]
    return db


def test_cp34_contexto_recuperado_no_expone_casos_ocultos(service, solicitud):
    lab_id = str(uuid4())
    ctx = service._get_lab_context(_db_contexto(lab_id, "Suma QA", "SECRETO-OCULTO"), lab_id)
    assert "Suma QA" in ctx
    assert "Entrada: '4'" in ctx
    assert "SECRETO-OCULTO" not in ctx
    contents, _ = service._build_contents(solicitud.messages, solicitud.code,
                                           solicitud.language, solicitud.terminal_output,
                                           lab_context=ctx)
    prompt = contents[-1]["parts"][0]["text"]
    assert "Suma QA" in prompt
    assert "NameError" in prompt
    assert "printsdsdsd" in prompt


def test_cp34_laboratorios_aislados_en_peticion(service, solicitud):
    id_a, id_b = str(uuid4()), str(uuid4())
    ctx_a = service._get_lab_context(_db_contexto(id_a, "LABORATORIO_A", "OCULTO-A"), id_a)
    ctx_b = service._get_lab_context(_db_contexto(id_b, "LABORATORIO_B", "OCULTO-B"), id_b)
    prompt_a = service._build_contents(solicitud.messages, solicitud.code,
                                        solicitud.language, solicitud.terminal_output,
                                        lab_context=ctx_a)[0][-1]["parts"][0]["text"]
    prompt_b = service._build_contents(solicitud.messages, solicitud.code,
                                        solicitud.language, solicitud.terminal_output,
                                        lab_context=ctx_b)[0][-1]["parts"][0]["text"]
    assert "LABORATORIO_A" in prompt_a and "LABORATORIO_B" not in prompt_a
    assert "LABORATORIO_B" in prompt_b and "LABORATORIO_A" not in prompt_b


def test_cp34_router_entrega_respuesta_stream_simulada(solicitud, monkeypatch):
    """Prueba conexión del router real con la interfaz del servicio, no con Gemini."""
    from routers import student
    fake_id = uuid4()
    db = Mock()
    recorded = []

    def fake_stream(db_arg, user_id, request):
        recorded.append((db_arg, user_id, request))
        return iter([b"Primera pista. ", b"Revisa el error."])

    monkeypatch.setattr(student._assistant_service, "ask_stream", fake_stream)
    response = student.ask_assistant_stream(
        solicitud, user=SimpleNamespace(id=fake_id), db=db
    )

    async def read_stream():
        data = b""
        async for chunk in response.body_iterator:
            data += chunk
        return data

    result = asyncio.run(read_stream())
    assert result.decode("utf-8") == "Primera pista. Revisa el error."
    assert recorded[0][0] is db
    assert recorded[0][1] == str(fake_id)
    assert recorded[0][2] is solicitud
