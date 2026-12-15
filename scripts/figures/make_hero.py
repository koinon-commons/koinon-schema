"""Social-preview style hero image (1280x640, SYNTHETIC illustration)."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parents[2] / "docs" / "_static" / "img"
fig = plt.figure(figsize=(12.8, 6.4), facecolor="#1a202c")
ax = fig.add_axes((0, 0, 1, 1))
ax.axis("off")
ax.set_xlim(0, 12.8)
ax.set_ylim(0, 6.4)
ax.text(0.8, 4.4, "koinon-schema", color="white", fontsize=44, weight="bold")
ax.text(0.8, 3.5, "Shared data contracts for buildings, quantities,", color="#cbd5e0", fontsize=18)
ax.text(0.8, 3.0, "provenance tags and verifiable assessments.", color="#cbd5e0", fontsize=18)
tags = [
    ("MEASURED", "#2f855a"),
    ("ASSUMED", "#2b6cb0"),
    ("DEFAULT", "#718096"),
    ("ILLUSTRATIVE", "#b7791f"),
    ("SYNTHETIC", "#9b2c2c"),
]
for i, (t, c) in enumerate(tags):
    ax.text(
        0.8 + 2.2 * i,
        1.6,
        t,
        color="white",
        fontsize=12,
        weight="bold",
        bbox={"fc": c, "ec": "none", "pad": 8},
    )
ax.text(
    0.8,
    0.5,
    "Illustrative graphic. It computes no risk and issues no verdicts.",
    color="#a0aec0",
    fontsize=11,
)
fig.savefig(OUT / "social_preview.png", dpi=100)
