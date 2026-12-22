"""Figure: how many bits of the SHA-256 content hash change under tiny edits (SYNTHETIC record).

Run with ``uv run --with matplotlib python scripts/figures/make_avalanche.py``.
"""

import random
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from koinon_schema import Assessment, Provenance, Quantity

OUT = Path(__file__).resolve().parents[2] / "docs" / "_static" / "img"
N = 500
SEED = 20260101


def make(value: float, note: str = "base") -> Assessment:
    return Assessment(
        building_id="SYN-001",
        method_name="demo",
        method_version="0.1.0",
        inputs={"accel": Provenance.MEASURED},
        results={
            "freq_1": Quantity(
                value=value,
                unit="Hz",
                provenance=Provenance.SYNTHETIC,
                std_dev=0.08,
                source_note=note,
            )
        },
        seed=1,
        timestamp="2026-01-01T00:00:00Z",
    )


def bits_changed(a: str, b: str) -> int:
    return bin(int(a, 16) ^ int(b, 16)).count("1")


base = make(3.2)
rng = random.Random(SEED)
# Edit 1: the value moves by a random relative amount between 1e-12 and 1e-3.
value_edits = [
    bits_changed(base.content_hash, make(3.2 * (1 + 10 ** rng.uniform(-12, -3))).content_hash)
    for _ in range(N)
]
# Edit 2: one character of the source note changes.
note_edits = [
    bits_changed(
        base.content_hash, make(3.2, note="base" + chr(97 + i % 26) * (1 + i // 26)).content_hash
    )
    for i in range(N)
]

fig, ax = plt.subplots(figsize=(9, 4.4))
bins = range(90, 171, 4)
ax.hist(
    value_edits,
    bins=bins,
    alpha=0.7,
    color="#2b6cb0",
    label="value perturbed (1e-12 to 1e-3 relative)",
)
ax.hist(note_edits, bins=bins, alpha=0.6, color="#b7791f", label="source note extended")
ax.axvline(128, color="k", ls="--", lw=1, label="128 of 256 bits (ideal)")
ax.set_xlabel("bits of the 256-bit digest that differ from the original")
ax.set_ylabel(f"count (of {N} edits each)")
ax.set_title("Content hash sensitivity (SYNTHETIC record, seed %d)" % SEED, fontsize=10)
ax.legend(fontsize=8)
OUT.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT / "hash_avalanche.png", dpi=130, bbox_inches="tight")
print(
    "value edits: min %d mean %.1f max %d"
    % (min(value_edits), sum(value_edits) / N, max(value_edits))
)
print(
    "note edits: min %d mean %.1f max %d" % (min(note_edits), sum(note_edits) / N, max(note_edits))
)
