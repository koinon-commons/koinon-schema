"""Acceptance tests S1-S5 for koinon-schema."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

import jsonschema

from koinon_schema import (
    Assessment,
    Building,
    Provenance,
    Quantity,
    detect_kind,
    export_schema,
    load_and_validate,
)

EXAMPLES_DIR = Path(__file__).resolve().parent.parent / "examples"


def test_S1_round_trip_all_examples() -> None:
    files = sorted(EXAMPLES_DIR.glob("*.json"))
    assert len(files) == 10
    for fpath in files:
        obj = load_and_validate(fpath)
        dumped = obj.model_dump_json()
        reloaded = type(obj).model_validate_json(dumped)
        assert reloaded == obj


def test_S2_synthetic_input_propagates_to_assessment() -> None:
    a = Assessment(
        building_id="SCH-S2",
        method_name="test",
        method_version="0.1.0",
        inputs={"hazard": Provenance.SYNTHETIC, "inventory": Provenance.MEASURED},
        results={
            "risk": Quantity(
                value=0.01,
                unit="1/year",
                provenance=Provenance.MEASURED,
                interval=(0.005, 0.02),
            )
        },
        seed=1,
        timestamp=datetime(2026, 1, 1, tzinfo=UTC),
    )
    assert a.overall_provenance == Provenance.SYNTHETIC


def test_S3_building_with_only_id_validates() -> None:
    b = Building.model_validate({"id": "ONLY-ID"})
    assert b.id == "ONLY-ID"


def test_S4_content_hash_sensitive_and_stable() -> None:
    ts = datetime(2026, 1, 1, tzinfo=UTC)
    kwargs = dict(
        building_id="SCH-S4",
        method_name="m",
        method_version="1.0",
        inputs={"i": Provenance.ASSUMED},
        seed=7,
        timestamp=ts,
    )
    a1 = Assessment(
        **kwargs,  # type: ignore[arg-type]
        results={
            "p": Quantity(
                value=0.1, unit="1/year", provenance=Provenance.ASSUMED, interval=(0.05, 0.15)
            )
        },
    )
    a2 = Assessment(
        **kwargs,  # type: ignore[arg-type]
        results={
            "p": Quantity(
                value=0.1, unit="1/year", provenance=Provenance.ASSUMED, interval=(0.05, 0.15)
            )
        },
    )
    a3 = Assessment(
        **kwargs,  # type: ignore[arg-type]
        results={
            "p": Quantity(
                value=0.2, unit="1/year", provenance=Provenance.ASSUMED, interval=(0.15, 0.25)
            )
        },
    )
    assert a1.content_hash == a2.content_hash
    assert a1.content_hash != a3.content_hash


def test_S5_exported_json_schema_validates_examples() -> None:
    building_schema = export_schema("building")
    assessment_schema = export_schema("assessment")
    files = sorted(EXAMPLES_DIR.glob("*.json"))
    assert len(files) == 10
    for fpath in files:
        raw = json.loads(fpath.read_text(encoding="utf-8"))
        kind = detect_kind(raw)
        schema = building_schema if kind == "building" else assessment_schema
        jsonschema.validate(instance=raw, schema=schema)
