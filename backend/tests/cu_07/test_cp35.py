"""Mide la respuesta completa del endpoint del tutor con Gemini real."""

import os
from time import perf_counter

import pytest

import chroma_service
import models


def test_cp35_mide_diez_respuestas_completas_del_tutor(api, users, lab, db, monkeypatch):
    key = os.environ.get("ALDA_QA_GEMINI_API_KEY", "").strip()
    if not key:
        pytest.skip("Se requiere ALDA_QA_GEMINI_API_KEY para medir Gemini real.")

    db.add(models.SystemSetting(key="GEMINI_API_KEY", value=key))
    db.commit()
    # Este escenario mide el tutor sin material RAG previamente indexado.
    monkeypatch.setattr(chroma_service, "query_knowledge", lambda *args, **kwargs: [])
    prompts = [
        "¿Cómo puedo identificar un error de sintaxis en un programa de suma?",
        "¿Qué diferencia hay entre una variable y su valor?",
        "¿Cómo pruebo mi programa de suma con números negativos?",
        "¿Cómo puedo detectar un nombre de variable mal escrito?",
        "¿Qué debo revisar si tengo un error al leer la entrada?",
        "¿Cómo puedo saber si olvidé convertir un dato a entero?",
        "¿Qué caso de prueba usarías para una suma que incluye cero?",
        "¿Qué significa un error de sangría en Python?",
        "¿Cómo distingo un error de sintaxis de un error lógico?",
        "¿Cómo compruebo que mi resultado coincide con la salida esperada?",
    ]
    readings = []
    with api(users["student"]) as client:
        for index, prompt in enumerate(prompts, 1):
            start = perf_counter()
            response = client.post("/api/student/assistant/stream", json={
                "messages": [{"role": "user", "text": prompt}],
                "language": "python",
                "laboratory_id": str(lab.id),
            })
            elapsed = perf_counter() - start
            print(f"Gemini · respuesta completa {index}: {elapsed:.3f} s (límite 15 s)")
            reply = response.text.strip()
            if response.status_code != 200 or not reply or "[Error:" in reply:
                pytest.fail(f"El tutor no devolvió una respuesta válida en la consulta {index}.")
            excerpt = " ".join(reply.replace(key, "[redactado]").split())[:180]
            print(f"Respuesta {index}: {excerpt}")
            readings.append(elapsed)

    assert max(readings) < 15, f"La respuesta más lenta demoró {max(readings):.3f} s"
