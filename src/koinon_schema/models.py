"""Core data models for Koinon Commons."""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from typing import Any

from pydantic import BaseModel, Field, model_validator

from koinon_schema.provenance import Provenance, combine


class Quantity(BaseModel):
    """A numeric value with unit, provenance, and uncertainty."""

    value: float
    unit: str = Field(min_length=1)
    provenance: Provenance
    std_dev: float | None = Field(default=None, ge=0.0)
    samples: list[float] | None = None
    interval: tuple[float, float] | None = None
    source_note: str | None = None

    @model_validator(mode="after")
    def _validate_uncertainty(self) -> Quantity:
        if self.samples is not None and len(self.samples) == 0:
            raise ValueError("samples must not be empty when provided.")
        if self.interval is not None and self.interval[0] > self.interval[1]:
            raise ValueError("interval lower bound must not exceed upper bound.")
        return self


class Location(BaseModel):
    """Geographic coordinates with explicit spatial precision."""

    latitude: float = Field(ge=-90.0, le=90.0)
    longitude: float = Field(ge=-180.0, le=180.0)
    precision_m: float = Field(default=10.0, gt=0.0)
    provenance: Provenance = Provenance.MEASURED


class Building(BaseModel):
    """Structural inventory record for a public building. Contains no personal data."""

    id: str = Field(min_length=1)
    location: Location | None = None
    year_built: int | None = Field(default=None, ge=1600, le=2100)
    storeys: int | None = Field(default=None, ge=1, le=200)
    structural_class: dict[str, float] | None = None
    floor_area: Quantity | None = None
    occupancy_count: Quantity | None = None
    field_provenance: dict[str, Provenance] = Field(default_factory=dict)
    field_history: dict[str, list[dict[str, Any]]] = Field(default_factory=dict)

    @model_validator(mode="after")
    def _validate_structural_class(self) -> Building:
        if self.structural_class is not None:
            if not self.structural_class:
                raise ValueError("structural_class mapping must not be empty when provided.")
            for cls_name, prob in self.structural_class.items():
                if not cls_name:
                    raise ValueError("structural_class key must be non-empty.")
                if prob < 0.0 or prob > 1.0:
                    raise ValueError(f"structural_class probability for {cls_name} out of [0, 1].")
            total = sum(self.structural_class.values())
            if abs(total - 1.0) > 1e-6:
                raise ValueError(f"structural_class probabilities must sum to 1.0, got {total}.")
        return self


def _canonical_json(payload: dict[str, Any]) -> str:
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


class Assessment(BaseModel):
    """Versioned, seeded structural assessment record with content hash."""

    building_id: str = Field(min_length=1)
    method_name: str = Field(min_length=1)
    method_version: str = Field(min_length=1)
    inputs: dict[str, Provenance]
    results: dict[str, Quantity]
    overall_provenance: Provenance | None = None
    seed: int | None = None
    timestamp: datetime = Field(default_factory=lambda: datetime.now(UTC))
    content_hash: str = ""

    @model_validator(mode="after")
    def _finalize_provenance_and_hash(self) -> Assessment:
        all_tags: list[Provenance] = list(self.inputs.values()) + [
            qty.provenance for qty in self.results.values()
        ]
        if not all_tags:
            raise ValueError("Assessment must have at least one input or result provenance tag.")
        computed_prov = combine(all_tags)
        if self.overall_provenance is not None and self.overall_provenance != computed_prov:
            raise ValueError(
                f"overall_provenance {self.overall_provenance.value} does not match "
                f"propagated provenance {computed_prov.value}."
            )
        self.overall_provenance = computed_prov

        expected_hash = self.compute_hash()
        if not self.content_hash:
            self.content_hash = expected_hash
        elif self.content_hash != expected_hash:
            raise ValueError("content_hash does not match assessment contents.")
        return self

    def compute_hash(self) -> str:
        """Compute deterministic SHA-256 content hash over all fields except content_hash."""
        data = self.model_dump(mode="json", exclude={"content_hash"})
        return hashlib.sha256(_canonical_json(data).encode("utf-8")).hexdigest()
