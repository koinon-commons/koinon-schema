"""Figure: validation throughput of ``validate_record`` on generated SYNTHETIC records.

The numbers depend on the machine that runs the script. The title of the figure records the
Python version and platform. Run with
``uv run --with matplotlib python scripts/figures/make_scaling.py``.
"""

import platform
import random
import time
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from koinon_schema import validate_record

OUT = Path(__file__).resolve().parents[2] / "docs" / "_static" / "img"
SIZES = [100, 300, 1000, 3000, 10000]
REPEATS = 5


def building(i: int, rng: random.Random) -> dict:
    return {
        "id": f"SYN-{i:06d}",
        "location": {"latitude": rng.uniform(-60, 60), "longitude": rng.uniform(-170, 170)},
        "year_built": rng.randint(1900, 2020),
        "storeys": rng.randint(1, 12),
        "structural_class": {"A": 0.5, "B": 0.25, "C": 0.25},
        "floor_area": {"value": rng.uniform(200, 9000), "unit": "m2", "provenance": "SYNTHETIC"},
    }


def assessment(i: int, rng: random.Random) -> dict:
    return {
        "building_id": f"SYN-{i:06d}",
        "method_name": "demo",
        "method_version": "0.1.0",
        "inputs": {"x": "MEASURED", "y": "ASSUMED"},
        "timestamp": "2026-01-01T00:00:00Z",
        "results": {
            "f": {
                "value": rng.uniform(1, 8),
                "unit": "Hz",
                "provenance": "SYNTHETIC",
                "std_dev": 0.1,
            }
        },
    }


def best_rate(make) -> list[float]:
    rates = []
    for n in SIZES:
        rng = random.Random(7)
        recs = [make(i, rng) for i in range(n)]
        best = min(_time(recs) for _ in range(REPEATS))
        rates.append(n / best)
    return rates


def _time(recs: list[dict]) -> float:
    t0 = time.perf_counter()
    for r in recs:
        validate_record(r)
    return time.perf_counter() - t0


rb, ra = best_rate(building), best_rate(assessment)
fig, ax = plt.subplots(figsize=(8, 4.2))
ax.plot(SIZES, rb, "o-", color="#2b6cb0", label="Building")
ax.plot(SIZES, ra, "s-", color="#b7791f", label="Assessment (includes SHA-256 hash)")
ax.set_xscale("log")
ax.set_ylim(bottom=0)
ax.set_xlabel("records validated in one batch")
ax.set_ylabel("records per second (best of %d)" % REPEATS)
ax.set_title(
    f"validate_record throughput, Python {platform.python_version()}, {platform.system()} "
    f"{platform.machine()} (SYNTHETIC records)",
    fontsize=9,
)
ax.legend(fontsize=8)
OUT.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT / "validation_scaling.png", dpi=130, bbox_inches="tight")
for n, a, b in zip(SIZES, rb, ra, strict=True):
    print(f"n={n}: building {a:.0f}/s assessment {b:.0f}/s")
