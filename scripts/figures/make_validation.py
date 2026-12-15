"""Figure: validation pass/fail demos and tamper detection (SYNTHETIC records)."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from koinon_schema import Provenance, Quantity, validate_record

OUT = Path(__file__).resolve().parents[2] / "docs" / "_static" / "img"
good_a = {
    "building_id": "SYN-1",
    "method_name": "demo",
    "method_version": "0.1.0",
    "inputs": {"x": "MEASURED"},
    "timestamp": "2026-01-01T00:00:00Z",
    "results": {"f": {"value": 3.0, "unit": "Hz", "provenance": "SYNTHETIC"}},
}
good = validate_record(good_a)
tampered = {**good.model_dump(mode="json")}
tampered["results"]["f"]["value"] = 9.9
cases = [
    ("Building with id only", {"id": "SYN-1"}),
    ("Assessment, hash computed", good_a),
    ("Class probabilities sum to 0.8", {"id": "SYN-2", "structural_class": {"A": 0.5, "B": 0.3}}),
    ("Latitude 123", {"id": "SYN-3", "location": {"latitude": 123, "longitude": 0}}),
    (
        "Interval lower > upper",
        {
            "building_id": "SYN-4",
            "method_name": "m",
            "method_version": "1",
            "inputs": {"x": "ASSUMED"},
            "results": {
                "f": {"value": 1, "unit": "Hz", "provenance": "ASSUMED", "interval": [2, 1]}
            },
        },
    ),
    ("Result edited after hashing", tampered),
]
fig, ax = plt.subplots(figsize=(11, 4.6))
ax.axis("off")
ax.set_title(
    "Validation demos (SYNTHETIC records, run by scripts/figures/make_validation.py)", fontsize=11
)
for i, (name, rec) in enumerate(cases):
    try:
        validate_record(rec)
        ok, msg = True, "accepted"
    except ValueError as exc:
        ok, msg = (
            False,
            str(exc).splitlines()[-2].strip()[:70] if "\n" in str(exc) else str(exc)[:70],
        )
        errs = str(exc).splitlines()
        msg = next(
            (e.strip() for e in errs if e.strip().startswith(("Value error", "Input should"))), msg
        )[:78]
    y = 0.9 - i * 0.15
    ax.text(
        0.0,
        y,
        "PASS" if ok else "FAIL",
        color="white",
        weight="bold",
        fontsize=9,
        transform=ax.transAxes,
        va="center",
        bbox={"fc": "#2f855a" if ok else "#9b2c2c", "ec": "none", "pad": 3},
    )
    ax.text(0.07, y, name, fontsize=10, transform=ax.transAxes, va="center")
    ax.text(0.42, y, msg, fontsize=8, family="monospace", transform=ax.transAxes, va="center")
OUT.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT / "validation_demo.png", dpi=130, bbox_inches="tight")
_ = (Provenance, Quantity)
