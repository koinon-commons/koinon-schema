"""Tests for core schema models."""

from datetime import UTC, datetime

import pytest

from koinon_schema.models import Assessment, Building, Location, Quantity
from koinon_schema.provenance import Provenance


def test_minimal_building_validates() -> None:
    b = Building(id="SCH-001")
    assert b.id == "SCH-001"
    assert b.location is None


def test_building_structural_class_validation() -> None:
    with pytest.raises(ValueError):
        Building(id="SCH-002", structural_class={"URM": 0.5, "RC": 0.2})

    b = Building(
        id="SCH-003",
        location=Location(latitude=37.77, longitude=-122.42, precision_m=100.0),
        year_built=1968,
        storeys=2,
        structural_class={"URM": 0.7, "RC": 0.3},
        occupancy_count=Quantity(value=320.0, unit="persons", provenance=Provenance.ASSUMED),
    )
    assert b.storeys == 2


def test_assessment_propagates_provenance_and_hashes() -> None:
    ts = datetime(2026, 1, 15, 12, 0, 0, tzinfo=UTC)
    a1 = Assessment(
        building_id="SCH-001",
        method_name="test-method",
        method_version="0.1.0",
        inputs={"hazard": Provenance.SYNTHETIC, "inventory": Provenance.MEASURED},
        results={
            "annual_prob": Quantity(
                value=0.01,
                unit="1/year",
                provenance=Provenance.SYNTHETIC,
                interval=(0.005, 0.02),
            )
        },
        seed=42,
        timestamp=ts,
    )
    assert a1.overall_provenance == Provenance.SYNTHETIC
    assert len(a1.content_hash) == 64

    a2 = Assessment(
        building_id="SCH-001",
        method_name="test-method",
        method_version="0.1.0",
        inputs={"hazard": Provenance.SYNTHETIC, "inventory": Provenance.MEASURED},
        results={
            "annual_prob": Quantity(
                value=0.02,
                unit="1/year",
                provenance=Provenance.SYNTHETIC,
                interval=(0.005, 0.03),
            )
        },
        seed=42,
        timestamp=ts,
    )
    assert a1.content_hash != a2.content_hash
