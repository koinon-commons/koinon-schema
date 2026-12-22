"""Exhaustive checks of the algebraic properties of ``combine`` stated in the theory page."""

from __future__ import annotations

from itertools import product

from koinon_schema import Provenance, combine, requires_banner

ORDER = [
    Provenance.MEASURED,
    Provenance.ASSUMED,
    Provenance.DEFAULT,
    Provenance.ILLUSTRATIVE,
    Provenance.SYNTHETIC,
]
TAGS = list(Provenance)


def rank(t: Provenance) -> int:
    return ORDER.index(t)


def test_domain_is_the_five_documented_tags() -> None:
    assert set(ORDER) == set(TAGS)
    assert len(TAGS) == 5


def test_commutative_over_all_25_pairs() -> None:
    assert len(list(product(TAGS, TAGS))) == 25
    for s, t in product(TAGS, TAGS):
        assert combine([s, t]) == combine([t, s])


def test_associative_over_all_125_triples() -> None:
    assert len(list(product(TAGS, TAGS, TAGS))) == 125
    for a, b, c in product(TAGS, TAGS, TAGS):
        assert combine([combine([a, b]), c]) == combine([a, combine([b, c])]) == combine([a, b, c])


def test_idempotent() -> None:
    for t in TAGS:
        assert combine([t, t]) == t


def test_result_is_never_more_direct_than_any_input() -> None:
    for a, b, c in product(TAGS, TAGS, TAGS):
        out = combine([a, b, c])
        assert all(rank(t) <= rank(out) for t in (a, b, c))
        assert out in (a, b, c)


def test_monotone_in_each_argument() -> None:
    for a, b, c in product(TAGS, TAGS, TAGS):
        if rank(b) <= rank(c):
            assert rank(combine([a, b])) <= rank(combine([a, c]))


def test_banner_needed_exactly_when_some_input_needs_it() -> None:
    for a, b, c in product(TAGS, TAGS, TAGS):
        assert requires_banner(combine([a, b, c])) == any(requires_banner(t) for t in (a, b, c))
