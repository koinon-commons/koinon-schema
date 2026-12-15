"""Draw the schema relationship diagram (SYNTHETIC illustration of the models) as SVG and PNG."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

from koinon_schema import Assessment, Building, Location, Quantity

OUT = Path(__file__).resolve().parents[2] / "docs" / "_static" / "img"
COL = {"Building": "#2b6cb0", "Location": "#2f855a", "Quantity": "#b7791f", "Assessment": "#9b2c2c"}


def box(ax, x, y, name, model, w=3.4):
    fields = [
        f"{n}: {('required' if f.is_required() else 'optional')}"
        for n, f in model.model_fields.items()
    ]
    h = 0.42 * (len(fields) + 1.6)
    ax.add_patch(
        FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05", fc="white", ec=COL[name], lw=2)
    )
    ax.add_patch(
        FancyBboxPatch(
            (x, y + h - 0.6), w, 0.6, boxstyle="round,pad=0.05", fc=COL[name], ec=COL[name]
        )
    )
    ax.text(
        x + w / 2,
        y + h - 0.3,
        name,
        ha="center",
        va="center",
        color="white",
        fontsize=11,
        weight="bold",
    )
    for i, line in enumerate(fields):
        ax.text(
            x + 0.15, y + h - 0.95 - 0.42 * i, line, fontsize=7.5, family="monospace", va="center"
        )
    return (x, y, w, h)


def arrow(ax, a, b, label):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=14, lw=1.4, color="#444"))
    ax.text(
        (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 0.2, label, fontsize=8, ha="center", color="#444"
    )


fig, ax = plt.subplots(figsize=(13, 8))
ax.set_xlim(0, 16)
ax.set_ylim(0, 10)
ax.axis("off")
bl = box(ax, 0.3, 2.6, "Building", Building)
lo = box(ax, 5.2, 6.6, "Location", Location)
qu = box(ax, 5.2, 0.2, "Quantity", Quantity)
asm = box(ax, 11.6, 3.0, "Assessment", Assessment)
arrow(ax, (bl[0] + bl[2] * 0.6, bl[1] + bl[3]), (lo[0], lo[1] + 1.0), "location (0..1)")
arrow(ax, (bl[0] + bl[2], bl[1] + 1.2), (qu[0], qu[1] + 2.4), "floor_area, occupancy_count")
arrow(ax, (asm[0], asm[1] + 1.4), (qu[0] + qu[2], qu[1] + 2.0), "results (map of Quantity)")
arrow(
    ax,
    (asm[0], asm[1] + asm[3] - 0.5),
    (bl[0] + bl[2], bl[1] + bl[3] - 0.4),
    "building_id refers to id",
)
ax.text(
    8,
    9.6,
    "koinon-schema data contracts (generated from the package's own models)",
    ha="center",
    fontsize=13,
    weight="bold",
)
ax.text(
    8,
    9.1,
    "Every Quantity and Location carries a provenance tag. "
    "SYNTHETIC illustration: no real building data.",
    ha="center",
    fontsize=9,
)
OUT.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT / "schema_diagram.svg", bbox_inches="tight")
fig.savefig(OUT / "schema_diagram.png", dpi=130, bbox_inches="tight")
