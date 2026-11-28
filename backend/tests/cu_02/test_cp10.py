"""Mide la validación de dominio bajo 50 solicitudes simultáneas."""

from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from time import perf_counter

from fastapi import HTTPException
from sqlalchemy.orm import Session

from schemas.auth import GoogleIdentity
from services.auth_service import AuthService


def test_cp10_valida_50_solicitudes_en_menos_de_200_milisegundos(engine, monkeypatch):
    count = 50
    limit = 0.2
    ready = Barrier(count)
    service = AuthService()
    monkeypatch.delenv("BOOTSTRAP_ADMIN_EMAIL", raising=False)

    def check(index):
        permitted = index % 2 == 0
        domain = "virtual.upt.pe" if permitted else "example.net"
        user = GoogleIdentity(email=f"qa-{index}@{domain}", name="Cuenta QA")
        with Session(engine) as db:
            ready.wait(timeout=20)
            start = perf_counter()
            try:
                status = 200 if service.validate_email_eligibility(db, user) else 500
            except HTTPException as error:
                status = error.status_code
            elapsed = perf_counter() - start
        return status, 200 if permitted else 403, elapsed

    with ThreadPoolExecutor(max_workers=count) as pool:
        results = list(pool.map(check, range(count)))
    longest = max(elapsed for _, _, elapsed in results)
    print(f"Validación simultánea de dominio (máximo de 50): {longest:.3f} s (límite {limit} s)")
    assert all(actual == expected for actual, expected, _ in results)
    assert longest < limit, f"La solicitud más lenta demoró {longest * 1000:.1f} ms"
