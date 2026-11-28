"""Pruebas de integración de aulas, progreso y reportes con datos aislados."""





def test_cp81_acepta_solo_extension_pdf_y_rechaza_pdf_corrupto(api, users):
    with api(users["teacher"]) as teacher:
        path = "/api/teacher/knowledge/upload-pdf"
        for file, status in [("apunte.txt", 400), ("apunte.pdf", 422)]:
            response = teacher.post(path, data={"title": "QA"}, files={"file": (file, b"contenido invalido")})
            assert response.status_code == status
