"""Pruebas del compilador con programas C++ de prueba y datos temporales."""


from time import perf_counter
import pytest
import models
import shutil
from tests._evaluate import evaluate


pytestmark = pytest.mark.skipif(shutil.which("docker") is None, reason="Requiere Docker e imagen gcc:12")


def test_cp30_evalua_diez_casos_en_menos_de_quince_segundos(api, users, evaluation_lab, db):
    db.add_all([
        models.TestCase(laboratory_id=evaluation_lab, input_data=str(i),
                        expected_output=str(i * 2), is_hidden=i >= 8)
        for i in range(4, 12)
    ])
    db.commit()
    code = "#include <iostream>\nint main() { int n; std::cin >> n; std::cout << n * 2; }"
    start = perf_counter()
    response = evaluate(api, users["student"], evaluation_lab, code)
    elapsed = perf_counter() - start
    print(f"Evaluación de diez casos: {elapsed:.3f} s (límite 15 s)")
    assert response.status_code == 200, response.text
    result = response.json()
    assert result["all_passed"] is True, result
    assert len(result["results"]) == 10
    assert sum(item["is_hidden"] for item in result["results"]) == 5
    assert elapsed < 15
