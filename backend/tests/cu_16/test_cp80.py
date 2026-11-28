"""Límites del catálogo medidos sobre la API de CI con datos desechables."""


import models
from tests._measured_request import measured_request


def test_cp80_elimina_anuncio_en_menos_de_un_segundo(api, users, db):
    announcement = models.Announcement(teacher_id=users["teacher"].id, title="Aviso QA", content="Contenido de prueba")
    db.add(announcement)
    db.commit()
    announcement_id = announcement.id
    with api(users["teacher"]) as client:
        measured_request(client, "DELETE", f"/api/teacher/announcements/{announcement_id}", 1)
    assert db.query(models.Announcement).filter_by(id=announcement_id).count() == 0
