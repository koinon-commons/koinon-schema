"""The table in docs/theory/schema_contract.md must match real validator behaviour."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import jsonschema
import pytest

from koinon_schema import export_schema, validate_record

ASSESS: dict[str, Any] = {
    "building_id": "a",
    "method_name": "m",
    "method_version": "1",
    "inputs": {"x": "MEASURED"},
}


def _res(**over: Any) -> dict[str, Any]:
    f = {"value": 1, "unit": "Hz", "provenance": "MEASURED", **over}
    return {**ASSESS, "results": {"f": f}}


# label in the docs table -> (kind, record, json schema accepts, python accepts)
CASES: dict[str, tuple[str, dict[str, Any], bool, bool]] = {
    "building with empty `id`": ("building", {"id": ""}, False, False),
    "latitude 123": (
        "building",
        {"id": "a", "location": {"latitude": 123, "longitude": 0}},
        False,
        False,
    ),
    "`storeys` 0": ("building", {"id": "a", "storeys": 0}, False, False),
    "unit is an empty string": ("assessment", _res(unit=""), False, False),
    "negative `std_dev`": ("assessment", _res(std_dev=-1), False, False),
    "unknown provenance tag": (
        "assessment",
        {**ASSESS, "inputs": {"x": "GUESS"}, "results": {}},
        False,
        False,
    ),
    "class probabilities sum to 0.8": (
        "building",
        {"id": "a", "structural_class": {"A": 0.5, "B": 0.3}},
        True,
        False,
    ),
    "class probability 1.5": ("building", {"id": "a", "structural_class": {"A": 1.5}}, True, False),
    "empty `structural_class`": ("building", {"id": "a", "structural_class": {}}, True, False),
    "interval lower bound above upper": ("assessment", _res(interval=[2, 1]), True, False),
    "empty `samples` list": ("assessment", _res(samples=[]), True, False),
    "wrong `content_hash`": ("assessment", {**_res(), "content_hash": "abc"}, True, False),
    "`overall_provenance` weaker than its inputs": (
        "assessment",
        {**_res(provenance="SYNTHETIC"), "overall_provenance": "MEASURED"},
        True,
        False,
    ),
    "assessment with no inputs and no results": (
        "assessment",
        {**ASSESS, "inputs": {}, "results": {}},
        True,
        False,
    ),
}

PAGE = Path(__file__).resolve().parent.parent / "docs" / "theory" / "schema_contract.md"


@pytest.mark.parametrize("label", list(CASES))
def test_behaviour_matches_table(label: str) -> None:
    kind, record, json_ok, py_ok = CASES[label]
    try:
        jsonschema.validate(record, export_schema(kind))
        got_json = True
    except jsonschema.ValidationError:
        got_json = False
    try:
        validate_record(record, kind)
        got_py = True
    except ValueError:
        got_py = False
    assert (got_json, got_py) == (json_ok, py_ok)
    row = f"| {label} | {'accept' if json_ok else 'reject'} | {'accept' if py_ok else 'reject'} |"
    assert row in PAGE.read_text(encoding="utf-8")


def test_unknown_keys_are_dropped_by_both_validators() -> None:
    record = {"id": "a", "bogus": 1}
    jsonschema.validate(record, export_schema("building"))
    assert "bogus" not in validate_record(record, "building").model_dump()
