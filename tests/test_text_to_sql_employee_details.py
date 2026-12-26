import runpy
import sys

import pytest

from capabilities.text_to_sql.evaluation.tests import utils


@pytest.mark.parametrize(
    ("rows", "passes"),
    [
        ([("Julia Clark",)], False),
        ([("Julia Clark", 64)], False),
        ([], False),
        ([("Julia Clark", 64, 0)], False),
        ([("Julia Clark", 64, 103699.17)], True),
        ([("Julia Clark", 64, 103699.17, "Engineering")], True),
    ],
)
def test_employee_details(project_root, monkeypatch, rows, passes):
    monkeypatch.setitem(sys.modules, "utils", utils)
    monkeypatch.setattr(utils, "execute_sql", lambda sql: rows)
    path = project_root / "capabilities/text_to_sql/evaluation/tests/test_employee_details.py"
    grade = runpy.run_path(str(path))["get_assert"]

    result = grade("<sql>SELECT * FROM employees</sql>", {})
    assert result["pass"] is passes
    assert result["score"] == int(passes)
    if not passes:
        assert "SQL executed successfully. Data does not match" in result["reason"]
