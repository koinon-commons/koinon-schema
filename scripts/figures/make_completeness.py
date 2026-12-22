"""Figure: which fields are present in each of the ten records in ``examples/``.

Reads the committed example files. They are SYNTHETIC illustrations written for this
repository, not field data. Run with
``uv run --with matplotlib python scripts/figures/make_completeness.py``.
"""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "_static" / "img"
B_FIELDS = [
    "location",
    "year_built",
    "storeys",
    "structural_class",
    "floor_area",
    "occupancy_count",
]
A_FIELDS = ["inputs", "results", "overall_provenance", "seed", "timestamp", "content_hash"]
COLORS = {
    "MEASURED": "#2f855a",
    "ASSUMED": "#2b6cb0",
    "DEFAULT": "#718096",
    "ILLUSTRATIVE": "#b7791f",
    "SYNTHETIC": "#9b2c2c",
}


def load(prefix: str) -> list[tuple[str, dict]]:
    out = []
    for p in sorted((ROOT / "examples").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        if ("building_id" in d) == (prefix == "assessment"):
            out.append((p.stem, d))
    return out


def present(d: dict, f: str) -> bool:
    return d.get(f) not in (None, {}, [])


fig, (a1, a2) = plt.subplots(1, 2, figsize=(13, 4.2))
for ax, recs, fields, title in (
    (a1, load("building"), B_FIELDS, "Building records"),
    (a2, load("assessment"), A_FIELDS, "Assessment records"),
):
    for i, (name, d) in enumerate(recs):
        for j, f in enumerate(fields):
            ok = present(d, f)
            ax.add_patch(
                plt.Rectangle((j, -i - 1), 1, 1, fc="#2b6cb0" if ok else "#edf2f7", ec="white")
            )
        if "overall_provenance" in d and d["overall_provenance"]:
            tag = d["overall_provenance"]
            ax.text(
                len(fields) + 0.1,
                -i - 0.5,
                tag,
                color=COLORS.get(tag, "k"),
                va="center",
                fontsize=8,
                weight="bold",
            )
    ax.set_xlim(0, len(fields) + 1.8)
    ax.set_ylim(-len(recs) - 0.2, 0.2)
    ax.set_xticks([j + 0.5 for j in range(len(fields))])
    ax.set_xticklabels(fields, rotation=35, ha="right", fontsize=8)
    ax.set_yticks([-i - 0.5 for i in range(len(recs))])
    ax.set_yticklabels([n for n, _ in recs], fontsize=8)
    ax.set_title(title + " (blue = field present)", fontsize=10)
    for s in ax.spines.values():
        s.set_visible(False)
fig.suptitle("Field presence in examples/ (SYNTHETIC illustrative records)", fontsize=11)
OUT.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT / "example_completeness.png", dpi=130, bbox_inches="tight")
