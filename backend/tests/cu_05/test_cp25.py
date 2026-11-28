"""Mide el recorrido WebSocket y Docker de un programa Python."""

import shutil
from time import perf_counter

import pytest
from starlette.websockets import WebSocketDisconnect


FIBONACCI = [
    0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377,
    610, 987, 1597, 2584, 4181, 6765, 10946, 17711, 28657, 46368,
    75025, 121393, 196418, 317811, 514229,
]

PROGRAM = """a, b = 0, 1
terms = []
for _ in range(30):
    terms.append(a)
    a, b = b, a + b
print(*terms)
"""


@pytest.mark.skipif(shutil.which("docker") is None, reason="Requiere Docker e imagen python:3.10-alpine")
def test_cp25_ejecuta_fibonacci_en_menos_de_cinco_segundos(api, users):
    messages = []
    with api(users["student"]) as client:
        start = perf_counter()
        with client.websocket_connect("wss://testserver/api/student/ws/compile") as socket:
            socket.send_json({"language": "python", "code": PROGRAM})
            with pytest.raises(WebSocketDisconnect) as disconnect:
                while True:
                    messages.append(socket.receive_json())
        elapsed = perf_counter() - start

    print(f"Ejecución de Fibonacci en Docker: {elapsed:.3f} s (límite 5 s)")
    assert disconnect.value.code == 1000
    assert not [message for message in messages if message["type"] == "error"]
    output = "".join(message["text"] for message in messages if message["type"] == "stdout")
    assert [int(term) for term in output.split()] == FIBONACCI
    assert elapsed < 5
