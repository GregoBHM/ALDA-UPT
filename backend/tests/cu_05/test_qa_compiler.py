"""Pruebas del compilador con programas C++ de prueba y datos temporales."""


import models
import shutil
import pytest
from tests._evaluate import evaluate


pytestmark = pytest.mark.skipif(shutil.which("docker") is None, reason="Requiere Docker e imagen gcc:12")


def test_cp21_muestra_diagnostico_de_sintaxis_y_no_ejecuta(api, users, evaluation_lab, db):
    response = evaluate(api, users["student"], evaluation_lab, "int main() { return ; }")
    assert response.status_code == 200
    result = response.json()
    assert result["error"] == "compilation"
    assert "main.cpp" in result["message"]
    assert "error:" in result["message"]
    assert result["results"] == []
    assert db.query(models.Attempt).filter_by(laboratory_id=evaluation_lab).count() == 0
