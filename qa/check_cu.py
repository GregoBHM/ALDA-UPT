"""Publica los resultados de un CU por tipo desde la evidencia JUnit."""
import argparse
import os
import re
from pathlib import Path

from report import RESULT_LABELS, load_csv, markdown_cell, read_results
from seleccion import includes_case, normalize_selection, use_case_id
from visor import describe_verification, verification_details


TYPES = {
    "Unitarias": "Unitaria",
    "Funcionales": "Funcional",
    "Aceptación": "Aceptación",
    "Integración": "Integración",
    "No funcionales": "No funcionales",
}
REPLY_LINE = re.compile(r"^Respuesta \d+: .{1,180}$", re.MULTILINE)
TIMING_LINE = re.compile(r"^.{1,180}: \d+\.\d{3} s \(límite \d+(?:\.\d+)? s\)$", re.MULTILINE)


def case_status(case, matches):
    states = {RESULT_LABELS[test.status] for test in matches}
    for status in ("FAILED", "XFAIL", "SKIPPED", "PASSED"):
        if status in states:
            return status
    return "Pendiente" if case["modo_documentado"] == "Automatizada" else "Manual"


def verification_line(test, details, kind):
    title = markdown_cell(test.name)
    explanation = describe_verification(test.name, details) or ""
    status = RESULT_LABELS[test.status]
    duration = f" ({test.duration} s en el runner)" if test.duration else ""
    line = f"- **{status}** · `{title}`{duration}. {markdown_cell(explanation)}"
    if test.reason:
        line += f" Motivo: {markdown_cell(test.reason)[:220]}"
    if kind == "No funcionales":
        for reading in TIMING_LINE.findall(test.output):
            line += f" Medición: {markdown_cell(reading)}."
        for reply in REPLY_LINE.findall(test.output):
            line += f"\n  - {markdown_cell(reply)}"
    return line


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("backend", type=Path)
    parser.add_argument("browser", type=Path)
    parser.add_argument("caso")
    parser.add_argument("--tipo", choices=TYPES)
    parser.add_argument("--run-id", type=int)
    args = parser.parse_args()
    selected = normalize_selection(args.caso)
    if not selected:
        parser.error("Se requiere un CU o CP.")
    cu = selected if selected.startswith("CU-") else use_case_id(selected)
    use = load_csv("casos-de-uso.csv", "cu")[cu]
    catalog = load_csv("catalogo.csv", "id")
    cases = [row for code, row in catalog.items() if includes_case(selected, code)]
    storage = "PostgreSQL temporal" if os.environ.get("ALDA_TEST_DATABASE_URL") else "SQLite"
    backend = read_results(args.backend, f"Backend, {storage}")
    browser = read_results(args.browser, "Chromium, API simulada")
    tests = (backend or []) + (browser or [])
    details = verification_details()
    lines = [
        f"# {cu} · {use['caso_de_uso']}", "",
        "Cada estado corresponde a la evidencia de esta ejecución. **XFAIL** es un fallo esperado. "
        "**Manual** y **Pendiente** son casos sin ejecución automática registrada aquí.", "",
        f"[Catálogo y alcance del CU](https://github.com/GregoBHM/ALDA-UPT/blob/"
        f"{os.environ.get('GITHUB_SHA', 'main')}/qa/organizacion.md#{cu.lower()})", "",
    ]
    if args.run_id:
        lines.extend([
            f"[Ejecución de origen]({os.environ.get('GITHUB_SERVER_URL', 'https://github.com')}/"
            f"{os.environ.get('GITHUB_REPOSITORY', 'GregoBHM/ALDA-UPT')}/actions/runs/{args.run_id})",
            "",
        ])
    if backend is None and browser is None:
        lines.append("⚠️ Esta ejecución no entregó ningún archivo JUnit.")
    failed = False
    for title in (args.tipo,) if args.tipo else TYPES:
        kind = TYPES[title]
        section = [f"## {title}", ""]
        for case in cases:
            if case["tipo"] != kind:
                continue
            code = case["id"]
            matches = [test for test in tests if code in test.case_ids]
            status = case_status(case, matches)
            failed |= status == "FAILED"
            section.append(f"**{code} · {case['caso']} — {status}**")
            section.append("")
            section.extend(verification_line(test, details, kind) for test in matches)
            if not matches:
                section.append("Sin resultados automáticos para este caso en esta ejecución.")
            section.append("")
        if len(section) == 2:
            section.extend(["La selección no incluye casos de este tipo.", ""])
        lines.extend(section)
        print(f"::group::{cu} · {title}")
        for line in section[2:]:
            if line:
                print("  " + line.replace("**", "").replace("`", ""))
        print("::endgroup::")
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with Path(summary).open("a", encoding="utf-8") as report:
            report.write("\n".join(lines) + "\n")
    if failed or (backend is None and browser is None):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
