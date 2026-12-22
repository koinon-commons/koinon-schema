"""Properties of the assessment content hash."""

from __future__ import annotations

import json

from koinon_schema import Assessment, Provenance, Quantity, validate_record


def make(**over: object) -> Assessment:
    kwargs: dict[str, object] = {
        "building_id": "SYN-001",
        "method_name": "demo",
        "method_version": "0.1.0",
        "inputs": {"accel": Provenance.MEASURED, "mass": Provenance.DEFAULT},
        "results": {
            "freq_1": Quantity(value=3.2, unit="Hz", provenance=Provenance.SYNTHETIC, std_dev=0.08)
        },
        "seed": 1,
        "timestamp": "2026-01-01T00:00:00Z",
    }
    kwargs.update(over)
    return Assessment(**kwargs)  # type: ignore[arg-type]


def test_hash_is_64_lowercase_hex() -> None:
    h = make().content_hash
    assert len(h) == 64 and h == h.lower() and int(h, 16) >= 0


def test_hash_is_stable_across_constructions() -> None:
    assert make().content_hash == make().content_hash


def test_hash_independent_of_key_order_in_stored_json() -> None:
    record = json.loads(make().model_dump_json())
    reordered = dict(reversed(list(record.items())))
    reordered["inputs"] = dict(reversed(list(record["inputs"].items())))
    assert getattr(validate_record(reordered), "content_hash") == make().content_hash


def test_hash_changes_for_each_field() -> None:
    base = make().content_hash
    variants = [
        make(building_id="SYN-002"),
        make(method_name="demo2"),
        make(method_version="0.1.1"),
        make(seed=2),
        make(timestamp="2026-01-01T00:00:01Z"),
        make(inputs={"accel": Provenance.MEASURED, "mass": Provenance.ASSUMED}),
        make(
            results={
                "freq_1": Quantity(
                    value=3.2000001, unit="Hz", provenance=Provenance.SYNTHETIC, std_dev=0.08
                )
            }
        ),
        make(
            results={
                "freq_1": Quantity(
                    value=3.2, unit="hz", provenance=Provenance.SYNTHETIC, std_dev=0.08
                )
            }
        ),
    ]
    hashes = {v.content_hash for v in variants}
    assert base not in hashes
    assert len(hashes) == len(variants)


def test_hash_covers_non_ascii_text() -> None:
    a = make(method_name="m\u00e9thode")
    assert a.content_hash != make().content_hash
    again = validate_record(json.loads(a.model_dump_json()))
    assert getattr(again, "content_hash") == a.content_hash


def test_known_vector_matches_documented_example() -> None:
    a = make(inputs={"accel": Provenance.MEASURED, "mass": Provenance.DEFAULT})
    assert a.content_hash.startswith("da6ff760e82391e9")
