"""JSON Schema export and validation helpers for Koinon Commons."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from koinon_schema.models import Assessment, Building

ModelType = type[Building] | type[Assessment]


def export_schema(kind: str) -> dict[str, Any]:
    """Return the JSON Schema dictionary for 'building' or 'assessment'."""
    if kind == "building":
        return Building.model_json_schema()
    if kind == "assessment":
        return Assessment.model_json_schema()
    raise ValueError(f"Unknown schema kind: {kind!r}. Expected 'building' or 'assessment'.")


def detect_kind(data: dict[str, Any]) -> str:
    """Infer whether a JSON object represents a Building or an Assessment."""
    if "building_id" in data:
        return "assessment"
    if "id" in data:
        return "building"
    raise ValueError("Cannot infer record kind: expected 'id' or 'building_id'.")


def validate_record(data: dict[str, Any], kind: str = "auto") -> Building | Assessment:
    """Validate a dictionary against Building or Assessment."""
    resolved = detect_kind(data) if kind == "auto" else kind
    if resolved == "building":
        return Building.model_validate(data)
    if resolved == "assessment":
        return Assessment.model_validate(data)
    raise ValueError(f"Unknown schema kind: {resolved!r}.")


def load_and_validate(path: Path, kind: str = "auto") -> Building | Assessment:
    """Load a JSON file and validate it."""
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError(f"{path} must contain a JSON object.")
    return validate_record(raw, kind=kind)
