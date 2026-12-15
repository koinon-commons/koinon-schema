"""Figure: provenance propagation lattice and a worked assessment (SYNTHETIC)."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from koinon_schema import Assessment, Provenance, Quantity, combine

OUT = Path(__file__).resolve().parents[2] / "docs" / "_static" / "img"
ORDER = list(Provenance)
ORDER.sort(
    key=lambda t: ["MEASURED", "ASSUMED", "DEFAULT", "ILLUSTRATIVE", "SYNTHETIC"].index(t.value)
)
COLORS = {
    "MEASURED": "#2f855a",
    "ASSUMED": "#2b6cb0",
    "DEFAULT": "#718096",
    "ILLUSTRATIVE": "#b7791f",
    "SYNTHETIC": "#9b2c2c",
}

fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 5.2), gridspec_kw={"width_ratios": [1, 1.25]})
n = len(ORDER)
for i, r in enumerate(ORDER):
    for j, c in enumerate(ORDER):
        res = combine([r, c])
        a1.add_patch(
            plt.Rectangle((j, n - 1 - i), 1, 1, fc=COLORS[res.value], alpha=0.85, ec="white")
        )
        a1.text(
            j + 0.5,
            n - 1 - i + 0.5,
            res.value[:4],
            ha="center",
            va="center",
            color="white",
            fontsize=8,
            weight="bold",
        )
a1.set_xlim(0, n)
a1.set_ylim(0, n)
a1.set_xticks(
    [k + 0.5 for k in range(n)], [t.value for t in ORDER], rotation=40, ha="right", fontsize=8
)
a1.set_yticks([n - 1 - k + 0.5 for k in range(n)], [t.value for t in ORDER], fontsize=8)
a1.set_title("combine(a, b): least direct tag wins", fontsize=11)

q = {
    "freq_1": Quantity(value=3.2, unit="Hz", provenance=Provenance.SYNTHETIC, std_dev=0.08),
    "damping": Quantity(value=0.02, unit="1", provenance=Provenance.ASSUMED, interval=(0.01, 0.04)),
}
a = Assessment(
    building_id="SYN-001",
    method_name="demo",
    method_version="0.1.0",
    inputs={"accel": Provenance.MEASURED, "mass": Provenance.DEFAULT},
    results=q,
    seed=1,
    timestamp="2026-01-01T00:00:00Z",
)
a2.axis("off")
a2.set_title("Worked example (SYNTHETIC data)", fontsize=11)
rows = [(f"input {k}", v) for k, v in a.inputs.items()]
rows += [(f"result {k} = {v.value} {v.unit}", v.provenance) for k, v in a.results.items()]
for i, (lab, tag) in enumerate(rows):
    y = 0.85 - 0.14 * i
    a2.text(0.02, y, lab, fontsize=10, va="center", transform=a2.transAxes)
    a2.text(
        0.62,
        y,
        tag.value,
        fontsize=9,
        va="center",
        color="white",
        weight="bold",
        transform=a2.transAxes,
        bbox={"fc": COLORS[tag.value], "ec": "none", "pad": 3},
    )
a2.text(0.02, 0.1, "overall_provenance", fontsize=11, weight="bold", transform=a2.transAxes)
ov = a.overall_provenance
a2.text(
    0.62,
    0.1,
    ov.value,
    fontsize=10,
    color="white",
    weight="bold",
    transform=a2.transAxes,
    bbox={"fc": COLORS[ov.value], "ec": "none", "pad": 4},
)
a2.text(
    0.02,
    0.0,
    f"content_hash {a.content_hash[:24]}...",
    fontsize=8,
    family="monospace",
    transform=a2.transAxes,
)
OUT.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT / "provenance_propagation.png", dpi=130, bbox_inches="tight")
