"""Ejecuta solamente los nodos de pytest asociados al CP o CU seleccionado."""
import sys
from pathlib import Path

import pytest

from seleccion import includes_case, normalize_selection, test_case_ids


class CaseSelection:
    def __init__(self, selection):
        self.selection = selection

    def pytest_collection_modifyitems(self, config, items):
        chosen, deselected = [], []
        for item in items:
            case_ids = test_case_ids(item.name, item.path.stem)
            bucket = chosen if any(includes_case(self.selection, code) for code in case_ids) else deselected
            bucket.append(item)
        items[:] = chosen
        config.hook.pytest_deselected(items=deselected)


if __name__ == "__main__":
    selection = normalize_selection(sys.argv[1])
    # El proyecto importa models y routers desde la raíz del backend.
    sys.path.insert(0, str(Path.cwd()))
    plugins = [CaseSelection(selection)] if selection else []
    result = pytest.main(sys.argv[2:], plugins=plugins)
    if selection and result == pytest.ExitCode.NO_TESTS_COLLECTED:
        print(f"pytest: {selection} no tiene verificaciones en esta suite.")
        result = pytest.ExitCode.OK
    raise SystemExit(result)
