"""Comprueba reglas faltantes o sin cobertura del catálogo de QA."""


import pytest
from fastapi import HTTPException
import models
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
