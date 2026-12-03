"""Provenance tags and propagation rules for Koinon Commons."""

from __future__ import annotations

from collections.abc import Iterable
from enum import Enum


class Provenance(str, Enum):
    """Data provenance tag carried by every quantity and assessment."""

    MEASURED = "MEASURED"
    ASSUMED = "ASSUMED"
    DEFAULT = "DEFAULT"
    SYNTHETIC = "SYNTHETIC"
    ILLUSTRATIVE = "ILLUSTRATIVE"


_PRECEDENCE: dict[Provenance, int] = {
    Provenance.MEASURED: 0,
    Provenance.ASSUMED: 1,
    Provenance.DEFAULT: 2,
    Provenance.ILLUSTRATIVE: 3,
    Provenance.SYNTHETIC: 4,
}


def combine(tags: Iterable[Provenance]) -> Provenance:
    """Combine provenance tags by propagating the least-direct tag."""
    tag_list = list(tags)
    if not tag_list:
        raise ValueError("Cannot combine an empty collection of provenance tags.")
    return max(tag_list, key=lambda tag: _PRECEDENCE[tag])


def requires_banner(tag: Provenance) -> bool:
    """Return True when a report displaying this provenance must show a warning banner."""
    return tag in (Provenance.SYNTHETIC, Provenance.ILLUSTRATIVE)
