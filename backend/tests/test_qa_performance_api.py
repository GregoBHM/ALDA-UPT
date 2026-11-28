"""Límites del catálogo medidos sobre la API de CI con datos desechables."""
from time import perf_counter
from uuid import UUID

import models
from services.assistant_service import AssistantService


def measured_request(client, method, path, limit, **kwargs):
    start = perf_counter()
    response = client.request(method, path, **kwargs)
    elapsed = perf_counter() - start
    print(f"{method} {path}: {elapsed:.3f} s (límite {limit} s)")
    assert response.status_code == 200, response.text
    assert elapsed < limit, f"{elapsed:.3f} s supera el límite de {limit} s"
    return response.json()


def test_cp65_crea_diez_casos_en_menos_de_tres_segundos(api, users, db):
    payload = {
        "title": "Laboratorio de rendimiento",
        "test_cases": [{"input_data": str(i), "expected_output": str(i * 2)} for i in range(10)],
    }
    with api(users["teacher"]) as client:
        created = measured_request(client, "POST", "/api/teacher/labs", 3, json=payload)
    lab_id = UUID(created["id"])
    assert db.query(models.TestCase).filter_by(laboratory_id=lab_id).count() == 10


def test_cp70_elimina_laboratorio_y_cincuenta_intentos_en_menos_de_dos_segundos(api, users, db):
    lab = models.Laboratory(title="Laboratorio para eliminar", teacher_id=users["teacher"].id)
    db.add(lab)
    db.flush()
    lab_id = lab.id
    db.add_all([
        models.Attempt(student_id=users["student"].id, laboratory_id=lab_id,
                       attempt_number=i, code_snapshot="print(2)")
        for i in range(1, 51)
    ])
    db.commit()
    with api(users["teacher"]) as client:
        measured_request(client, "DELETE", f"/api/teacher/labs/{lab_id}", 2)
    db.expire_all()
    assert db.query(models.Laboratory).filter_by(id=lab_id).count() == 0
    assert db.query(models.Attempt).filter_by(laboratory_id=lab_id).count() == 0


def test_cp80_elimina_anuncio_en_menos_de_un_segundo(api, users, db):
    announcement = models.Announcement(teacher_id=users["teacher"].id, title="Aviso QA", content="Contenido de prueba")
    db.add(announcement)
    db.commit()
    announcement_id = announcement.id
    with api(users["teacher"]) as client:
        measured_request(client, "DELETE", f"/api/teacher/announcements/{announcement_id}", 1)
    assert db.query(models.Announcement).filter_by(id=announcement_id).count() == 0


def test_cp105_cambio_de_rol_persiste_en_menos_de_un_segundo(api, users, db):
    uid = users["student"].id
    with api(users["admin"]) as client:
        changed = measured_request(client, "PUT", f"/api/admin/users/{uid}/role", 1, json={"role": "teacher"})
    assert changed["role"] == "teacher"
    assert db.get(models.DBUser, uid).role == models.UserRole.teacher


def test_cp110_suspension_y_reactivacion_tardan_menos_de_un_segundo(api, users, db):
    uid = users["student"].id
    with api(users["admin"]) as client:
        for active in (False, True):
            changed = measured_request(client, "PUT", f"/api/admin/users/{uid}/status", 1, json={"is_active": active})
            assert changed["is_active"] is active
            db.expire_all()
            assert db.get(models.DBUser, uid).is_active is active


def test_cp115_alta_y_baja_de_lista_blanca_son_inmediatas(api, users, db):
    email = "rendimiento@qa.example"
    path = "/api/admin/allowed-emails"
    with api(users["admin"]) as client:
        added = measured_request(client, "POST", path, 1, json={"email": email})
        assert added["email"] == email
        assert db.query(models.AllowedEmail).filter_by(email=email).count() == 1
        measured_request(client, "DELETE", f"{path}/{email}", 1)
    assert db.query(models.AllowedEmail).filter_by(email=email).count() == 0


def test_cp120_configuracion_persistida_se_aplica_en_menos_de_un_segundo(api, users, db):
    with api(users["admin"]) as client:
        measured_request(client, "POST", "/api/admin/settings", 1,
                         json={"active_model": "gpt-qa", "openai_key": "valor-de-prueba"})
    model, _key, enabled = AssistantService()._resolve_provider(db)
    assert model == "gpt-qa"
    assert enabled is True
