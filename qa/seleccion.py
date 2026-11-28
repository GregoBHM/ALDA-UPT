"""Asociación compartida entre la selección de pruebas y el reporte."""
import re
from pathlib import Path


CASE_ID = re.compile(r"\bcp[-_]?(\d{2,3})\b", re.IGNORECASE)


def test_case_ids(name, module=""):
    codes = CASE_ID.findall(name.replace("_", " ")) or CASE_ID.findall(module.replace("_", " "))
    return tuple(dict.fromkeys(f"CP-{int(number):02d}" for number in codes))


def use_case_id(case_id):
    return f"CU-{(int(case_id.split('-')[1]) - 1) // 5 + 1:02d}"


def normalize_selection(value):
    value = value.strip().upper()
    if not value:
        return ""
    match = re.fullmatch(r"(CP|CU)[- ]?(\d{1,3})", value)
    if match:
        kind, number = match.groups()
        number = int(number)
        if 1 <= number <= (120 if kind == "CP" else 24):
            return f"{kind}-{number:02d}"
    raise ValueError("Escribe un código de CP-01 a CP-120 o de CU-01 a CU-24.")


def includes_case(selection, case_id):
    return not selection or selection in (case_id, use_case_id(case_id))


def chromium_pattern(selection):
    if selection.startswith("CU"):
        number = int(selection[3:])
        codes = range(5 * number - 4, 5 * number + 1)
    else:
        codes = (int(selection[3:]),)
    return r"\bCP-(?:" + "|".join(f"{code:02d}" for code in codes) + r")\b"


def chromium_files(selection):
    pattern = chromium_pattern(selection)
    suites = Path(__file__).with_name("browser").glob("*.test.cjs")
    declarations = re.compile(r"""(?m)^test\(['"]([^'"]+)""")
    return [
        f"qa/browser/{suite.name}"
        for suite in sorted(suites)
        if any(re.search(pattern, title) for title in declarations.findall(suite.read_text(encoding="utf-8")))
    ]


if __name__ == "__main__":
    import argparse

    cli = argparse.ArgumentParser()
    cli.add_argument("selection")
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument("--chromium", action="store_true")
    mode.add_argument("--chromium-files", action="store_true")
    cli.add_argument("--cu", default="")
    args = cli.parse_args()
    try:
        selection = normalize_selection(args.selection)
        owner = normalize_selection(args.cu)
        if owner:
            if not owner.startswith("CU-"):
                raise ValueError("El workflow debe pertenecer a un CU.")
            if selection and (not selection.startswith("CP-") or use_case_id(selection) != owner):
                raise ValueError(f"Selecciona un CP que pertenezca a {owner}.")
            selection = selection or owner
    except ValueError as exc:
        cli.error(str(exc))
    if args.chromium_files and selection:
        print("\n".join(chromium_files(selection)))
    elif args.chromium and selection:
        print(chromium_pattern(selection))
    else:
        print(selection)
