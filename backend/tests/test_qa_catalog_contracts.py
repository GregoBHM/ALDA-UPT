"""Comprueba reglas faltantes o sin cobertura del catálogo de QA."""
from unittest.mock import Mock, patch
from uuid import uuid4

import pytest
from fastapi import HTTPException

import models
from services.knowledge_service import KnowledgeService
from services.teacher_service import TeacherService


def test_cp76_docente_debe_ser_autor_para_eliminar_su_anuncio(db, users):
    service = TeacherService()
    author = users["teacher"].id
    other = users["other_teacher"].id
    created = service.create_announcement(db, author, "Aviso QA", "Contenido de prueba")
    with pytest.raises(HTTPException) as result:
        service.delete_announcement(db, other, created["id"], is_admin=False)
    assert result.value.status_code == 404
    assert db.query(models.Announcement).count() == 1
    service.delete_announcement(db, author, created["id"], is_admin=False)
    assert db.query(models.Announcement).count() == 0


@pytest.mark.parametrize("title,content", [("QA", "Contenido válido"), ("Aviso QA", "")],
                         ids=["titulo-corto", "contenido-vacio"])
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="El backend guarda el anuncio sin validar estos campos.")
def test_cp71_rechaza_anuncios_fuera_de_los_limites(api, users, title, content):
    with api(users["teacher"]) as client:
        response = client.post("/api/teacher/announcements", json={"title": title, "content": content})
    assert response.status_code == 422


@pytest.mark.xfail(strict=True, raises=AssertionError, reason="La eliminación vectorial se intenta antes de comprobar si existe el material.")
def test_cp86_material_ausente_no_solicita_borrado_vectorial():
    db = Mock()
    db.query.return_value.filter.return_value.first.return_value = None
    with patch("services.knowledge_service.chroma_service.delete_document") as remove_vector:
        with pytest.raises(HTTPException) as result:
            KnowledgeService().delete_item(db, "material-inexistente")
        assert result.value.status_code == 404
        remove_vector.assert_not_called()


@pytest.mark.parametrize("settings", [
    {"gemini_key": "", "active_model": "gemini-2.5-flash"},
    {"gemini_key": "valor-de-prueba", "active_model": "modelo-inexistente"},
], ids=["clave-vacia", "modelo-invalido"])
@pytest.mark.xfail(strict=True, raises=AssertionError, reason="El backend guarda estas configuraciones sin validarlas.")
def test_cp116_rechaza_clave_vacia_o_modelo_invalido(api, users, settings):
    with api(users["admin"]) as client:
        response = client.post("/api/admin/settings", json=settings)
    assert response.status_code in (400, 422)
