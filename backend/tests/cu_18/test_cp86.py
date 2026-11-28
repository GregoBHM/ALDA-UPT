"""Comprueba reglas faltantes o sin cobertura del catálogo de QA."""


from unittest.mock import Mock, patch
import pytest
from fastapi import HTTPException
from services.knowledge_service import KnowledgeService


@pytest.mark.xfail(strict=True, raises=AssertionError, reason="La eliminación vectorial se intenta antes de comprobar si existe el material.")
def test_cp86_material_ausente_no_solicita_borrado_vectorial():
    db = Mock()
    db.query.return_value.filter.return_value.first.return_value = None
    with patch("services.knowledge_service.chroma_service.delete_document") as remove_vector:
        with pytest.raises(HTTPException) as result:
            KnowledgeService().delete_item(db, "material-inexistente")
        assert result.value.status_code == 404
        remove_vector.assert_not_called()
