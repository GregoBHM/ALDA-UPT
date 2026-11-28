"""Sirve el frontend compilado y la API real con datos desechables de QA."""

import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import uvicorn
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "backend"))

import models
from core.dependencies import get_db
from core.security import COOKIE_NAME, create_session_token
from main import app
from tests.conftest import isolated_engine


def seed(db):
    students = [
        models.DBUser(email=f"student-{index}@virtual.upt.pe", name=f"Estudiante QA {index}", role=models.UserRole.student)
        for index in range(1, 31)
    ]
    teacher = models.DBUser(email="teacher@virtual.upt.pe", name="Docente QA", role=models.UserRole.teacher)
    db.add_all([*students, teacher])
    db.flush()
    labs = [
        models.Laboratory(teacher_id=teacher.id, title=f"Reto de rendimiento {index:02}", difficulty="easy")
        for index in range(1, 51)
    ]
    db.add_all(labs)
    db.flush()
    db.add(models.TestCase(laboratory_id=labs[0].id, input_data="", expected_output="Hola Mundo"))
    now = datetime.now(timezone.utc)
    db.add_all([
        models.Attempt(
            student_id=students[0].id if index < 200 else students[1 + index % 29].id,
            laboratory_id=labs[0].id if index < 200 else labs[index % 10].id,
            code_snapshot="print(",
            ai_feedback="❌ NO APROBADO. Error de sintaxis.",
            attempt_number=index + 1,
            created_at=now + timedelta(seconds=index),
        )
        for index in range(500)
    ])
    db.add_all([
        models.Announcement(
            teacher_id=teacher.id,
            title=f"Aviso de rendimiento {index:02}",
            content="Comunicado sintético de QA.",
            created_at=now - timedelta(minutes=20 - index),
        )
        for index in range(1, 21)
    ])
    if key := os.environ.get("ALDA_QA_GEMINI_API_KEY"):
        db.add(models.SystemSetting(key="GEMINI_API_KEY", value=key))
    db.commit()
    return {
        name: {
            "id": str(user.id),
            "name": user.name,
            "email": user.email,
            "role": user.role.value,
            "is_active": user.is_active,
            "cookie": {"name": COOKIE_NAME, "value": create_session_token(str(user.id))},
        }
        for name, user in (("student", students[0]), ("student_editor", students[1]), ("teacher", teacher))
    }


def main():
    os.environ["SESSION_SECRET"] = os.urandom(32).hex()
    dist = Path(os.environ.get("ALDA_BROWSER_DIST", ROOT / "frontend" / "dist"))

    @app.get("/dashboard", include_in_schema=False)
    def dashboard():
        return FileResponse(dist / "index.html")

    app.mount("/", StaticFiles(directory=dist, html=True))
    with TemporaryDirectory() as temp, isolated_engine(Path(temp)) as engine:
        def browser_db():
            with Session(engine) as session:
                yield session

        app.dependency_overrides[get_db] = browser_db
        with Session(engine) as db:
            credentials = seed(db)
        path = Path(os.environ["ALDA_BROWSER_ACCOUNTS"])
        with os.fdopen(os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w") as output:
            json.dump(credentials, output)
        try:
            uvicorn.run(app, host="127.0.0.1", port=int(os.environ.get("ALDA_BROWSER_PORT", "4173")), lifespan="off")
        finally:
            path.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
