"""Pruebas de integración de aulas, progreso y reportes con datos aislados."""


from io import BytesIO
from openpyxl import load_workbook


def test_cp91_cp94_reporte_excel_refleja_intentos_persistidos(api, lab, users):
    with api(users["teacher"]) as teacher:
        response = teacher.get("/api/teacher/reports/export-excel")
    assert response.status_code == 200
    assert response.headers["content-type"].endswith("spreadsheetml.sheet")
    workbook = load_workbook(BytesIO(response.content), read_only=True)
    try:
        rows = list(workbook["Intentos Detallados"].values)
        assert [(row[1], row[2], row[5]) for row in rows[1:]] == [
            (users["student"].email, lab.title, "Sí"),
            (users["other_student"].email, lab.title, "No"),
        ]
    finally:
        workbook.close()
