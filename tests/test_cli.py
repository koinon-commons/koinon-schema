"""Tests for schema export and CLI."""

import json
from pathlib import Path

from koinon_schema.cli import main
from koinon_schema.schema_io import export_schema


def test_export_schema_contains_definitions() -> None:
    b_schema = export_schema("building")
    a_schema = export_schema("assessment")
    assert "properties" in b_schema
    assert "id" in b_schema["properties"]
    assert "properties" in a_schema
    assert "content_hash" in a_schema["properties"]


def test_cli_export_and_validate(tmp_path: Path) -> None:
    schema_out = tmp_path / "building.schema.json"
    assert main(["export-schema", "building", "--out", str(schema_out)]) == 0
    loaded = json.loads(schema_out.read_text(encoding="utf-8"))
    assert loaded["title"] == "Building"

    rec = tmp_path / "b1.json"
    rec.write_text('{"id": "B-100"}', encoding="utf-8")
    assert main(["validate", str(rec)]) == 0
