"""Pruebas del compilador con programas C++ de prueba y datos temporales."""


from time import perf_counter
import pytest
import models
import shutil
from tests._evaluate import evaluate


pytestmark = pytest.mark.skipif(shutil.which("docker") is None, reason="Requiere Docker e imagen gcc:12")


@pytest.mark.parametrize("operator,expected", [("*", True), ("+", False)], ids=["correcta", "incorrecta"])
def test_cp26_cp29_evaluacion_registra_el_veredicto_en_historial(api, users, evaluation_lab, db, operator, expected):
    code = (
        "#include <iostream>\n"
        f"int main() {{ int n; std::cin >> n; std::cout << n {operator} 2; }}"
    )
    response = evaluate(api, users["student"], evaluation_lab, code)
    assert response.status_code == 200
    result = response.json()
    assert result["all_passed"] is expected
    assert len(result["results"]) == 2
    hidden, = [item for item in result["results"] if item["is_hidden"]]
    assert hidden["input"] is None and hidden["expected"] is None and hidden["actual"] is None
    assert hidden["passed"] is expected
    attempt = db.query(models.Attempt).filter_by(laboratory_id=evaluation_lab).one()
    assert attempt.student_id == users["student"].id
    assert attempt.code_snapshot == (code if expected else "")
    assert ("✅ APROBADO" if expected else "❌ NO APROBADO") in attempt.ai_feedback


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
