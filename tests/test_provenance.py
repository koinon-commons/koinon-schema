"""Tests for provenance tags and propagation."""

import pytest

from koinon_schema.provenance import Provenance, combine, requires_banner


def test_combine_single_tags() -> None:
    for tag in Provenance:
        assert combine([tag]) == tag


def test_combine_propagates_synthetic_and_illustrative() -> None:
    assert combine([Provenance.MEASURED, Provenance.SYNTHETIC]) == Provenance.SYNTHETIC
    assert combine([Provenance.MEASURED, Provenance.ILLUSTRATIVE]) == Provenance.ILLUSTRATIVE
    assert combine([Provenance.MEASURED, Provenance.DEFAULT]) == Provenance.DEFAULT
    assert combine([Provenance.MEASURED, Provenance.ASSUMED]) == Provenance.ASSUMED


def test_combine_empty_raises() -> None:
    with pytest.raises(ValueError):
        combine([])


def test_requires_banner() -> None:
    assert requires_banner(Provenance.SYNTHETIC) is True
    assert requires_banner(Provenance.ILLUSTRATIVE) is True
    assert requires_banner(Provenance.MEASURED) is False
    assert requires_banner(Provenance.ASSUMED) is False
    assert requires_banner(Provenance.DEFAULT) is False
