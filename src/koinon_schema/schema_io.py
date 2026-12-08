"""JSON Schema export and validation helpers for Koinon Commons.

Exports JSON Schemas for ``Building`` and ``Assessment`` and validates JSON
records against them. Values are passed through unchanged, so units, provenance
tags and uncertainty are those of the records validated; nothing is computed.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from koinon_schema.models import Assessment, Building

ModelType = type[Building] | type[Assessment]


def export_schema(kind: str) -> dict[str, Any]:
    """Return the JSON Schema dictionary for 'building' or 'assessment'.

    Parameters
    ----------
    kind : str
        Either ``"building"`` or ``"assessment"``.

    Returns
    -------
    dict
        JSON Schema describing the model. It lists the unit, provenance and
        uncertainty fields but holds no data values, so it has no provenance
        tag or uncertainty of its own.

    Raises
    ------
    ValueError
        If ``kind`` is not recognised.
    """
    if kind == "building":
        return Building.model_json_schema()
    if kind == "assessment":
        return Assessment.model_json_schema()
    raise ValueError(f"Unknown schema kind: {kind!r}. Expected 'building' or 'assessment'.")


def detect_kind(data: dict[str, Any]) -> str:
    """Infer whether a JSON object represents a Building or an Assessment.

    Parameters
    ----------
    data : dict
        Decoded JSON object. A ``building_id`` key marks an assessment; an
        ``id`` key marks a building.

    Returns
    -------
    str
        ``"assessment"`` or ``"building"``. A label; no units, provenance or
        uncertainty.

    Raises
    ------
    ValueError
        If neither key is present.
    """
    if "building_id" in data:
        return "assessment"
    if "id" in data:
        return "building"
    raise ValueError("Cannot infer record kind: expected 'id' or 'building_id'.")


def validate_record(data: dict[str, Any], kind: str = "auto") -> Building | Assessment:
    """Validate a dictionary against Building or Assessment.

    Parameters
    ----------
    data : dict
        Decoded JSON object, with units as stated inside it.
    kind : str, default "auto"
        ``"building"``, ``"assessment"`` or ``"auto"`` to infer from ``data``.

    Returns
    -------
    Building or Assessment
        The validated record. Its provenance tags and uncertainty are exactly
        those in ``data``; none are added or altered, except that an
        ``Assessment`` fills in its propagated provenance and content hash.

    Raises
    ------
    ValueError
        If ``kind`` is unknown or ``data`` fails validation.
    """
    resolved = detect_kind(data) if kind == "auto" else kind
    if resolved == "building":
        return Building.model_validate(data)
    if resolved == "assessment":
        return Assessment.model_validate(data)
    raise ValueError(f"Unknown schema kind: {resolved!r}.")


def load_and_validate(path: Path, kind: str = "auto") -> Building | Assessment:
    """Load a JSON file and validate it.

    Parameters
    ----------
    path : Path
        JSON file holding one object, UTF-8 encoded.
    kind : str, default "auto"
        ``"building"``, ``"assessment"`` or ``"auto"``.

    Returns
    -------
    Building or Assessment
        The validated record, with provenance tags and uncertainty exactly as
        stored in the file (see ``validate_record``).

    Raises
    ------
    ValueError
        If the file does not hold a JSON object or fails validation.
    """
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise ValueError(f"{path} must contain a JSON object.")
    return validate_record(raw, kind=kind)
