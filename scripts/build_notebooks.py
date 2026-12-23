"""Build and execute the notebooks in notebooks/ so they are committed with real outputs.

Run with
``uv run --with nbformat --with nbclient --with ipykernel python scripts/build_notebooks.py``.
All records in the notebooks are SYNTHETIC.
"""

from __future__ import annotations

import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "notebooks"

NB1 = [
    (
        "md",
        "# Provenance propagation\n\nA runnable walk through the five provenance tags and "
        "`combine`. All records are SYNTHETIC. Run from the repository root with "
        "`uv run jupyter lab`, or execute the cells in any Python environment where "
        "`koinon_schema` is installed.",
    ),
    (
        "code",
        "from koinon_schema import Provenance, combine, requires_banner\n"
        "[t.value for t in Provenance]",
    ),
    (
        "md",
        "The propagation order is MEASURED, ASSUMED, DEFAULT, ILLUSTRATIVE, SYNTHETIC. "
        "`combine` returns the least direct tag in a collection.",
    ),
    (
        "code",
        "order = ['MEASURED', 'ASSUMED', 'DEFAULT', 'ILLUSTRATIVE', 'SYNTHETIC']\n"
        "tags = [Provenance(v) for v in order]\n"
        "table = {r.value: {c.value: combine([r, c]).value for c in tags} for r in tags}\n"
        "table['DEFAULT']",
    ),
    (
        "md",
        "Check the properties stated in the theory page over every triple of tags "
        "(125 combinations).",
    ),
    (
        "code",
        "from itertools import product\n"
        "rank = {t: i for i, t in enumerate(tags)}\n"
        "ok = all(\n"
        "    combine([combine([a, b]), c]) == combine([a, combine([b, c])])\n"
        "    and combine([a, b]) == combine([b, a])\n"
        "    for a, b, c in product(tags, repeat=3)\n"
        ")\n"
        "ok, len(list(product(tags, repeat=3)))",
    ),
    (
        "code",
        "from koinon_schema import Assessment, Quantity\n"
        "a = Assessment(\n"
        "    building_id='SYN-001', method_name='demo', method_version='0.1.0',\n"
        "    inputs={'accel': Provenance.MEASURED, 'mass': Provenance.DEFAULT},\n"
        "    results={'freq_1': Quantity(value=3.2, unit='Hz',\n"
        "                               provenance=Provenance.SYNTHETIC, std_dev=0.08)},\n"
        "    seed=1, timestamp='2026-01-01T00:00:00Z',\n"
        ")\n"
        "a.overall_provenance.value, requires_banner(a.overall_provenance)",
    ),
]

NB2 = [
    (
        "md",
        "# Tamper evidence and the JSON Schema\n\nHash behaviour and the limits of the exported "
        "JSON Schema, on SYNTHETIC records. Needs `jsonschema` (installed by `uv sync`).",
    ),
    (
        "code",
        "import json\n"
        "from koinon_schema import Assessment, Provenance, Quantity, validate_record\n"
        "a = Assessment(\n"
        "    building_id='SYN-001', method_name='demo', method_version='0.1.0',\n"
        "    inputs={'accel': Provenance.MEASURED},\n"
        "    results={'freq_1': Quantity(value=3.2, unit='Hz', provenance=Provenance.SYNTHETIC)},\n"
        "    seed=1, timestamp='2026-01-01T00:00:00Z',\n"
        ")\n"
        "a.content_hash",
    ),
    (
        "md",
        "Edit one result and validate again. The stored hash no longer matches.",
    ),
    (
        "code",
        "record = json.loads(a.model_dump_json())\n"
        "record['results']['freq_1']['value'] = 9.9\n"
        "try:\n"
        "    validate_record(record)\n"
        "except ValueError as exc:\n"
        "    print('rejected:', 'content_hash does not match' in str(exc))",
    ),
    (
        "md",
        "Sensitivity: flip the value by a tiny relative amount and count the digest bits "
        "that change (of 256).",
    ),
    (
        "code",
        "def make(v):\n"
        "    return Assessment(\n"
        "        building_id='SYN-001', method_name='demo', method_version='0.1.0',\n"
        "        inputs={'accel': Provenance.MEASURED},\n"
        "        results={'freq_1': Quantity(value=v, unit='Hz',\n"
        "                               provenance=Provenance.SYNTHETIC)},\n"
        "        seed=1, timestamp='2026-01-01T00:00:00Z')\n"
        "bits = lambda x, y: bin(int(x, 16) ^ int(y, 16)).count('1')\n"
        "[bits(a.content_hash, make(3.2 * (1 + 10.0**-k)).content_hash) for k in range(3, 13)]",
    ),
    ("md", "A record can pass the JSON Schema and still fail the Python models."),
    (
        "code",
        "import jsonschema\n"
        "from koinon_schema import Building, export_schema\n"
        "rec = {'id': 'SYN-9', 'structural_class': {'A': 0.5, 'B': 0.3}}\n"
        "jsonschema.validate(rec, export_schema('building'))\n"
        "try:\n"
        "    Building.model_validate(rec)\n"
        "except ValueError as exc:\n"
        "    print(exc.errors()[0]['msg'])",
    ),
]


NB3 = [
    (
        "md",
        "# Carrying uncertainty\n\nA `Quantity` stores a value, a unit, a provenance tag and at "
        "most one description of its uncertainty. All records are SYNTHETIC.",
    ),
    (
        "code",
        "from koinon_schema import Provenance, Quantity\n"
        "q = Quantity(value=3.2, unit='Hz', provenance=Provenance.SYNTHETIC, std_dev=0.08)\n"
        "q.value, q.unit, q.std_dev",
    ),
    ("md", "A negative standard deviation is rejected."),
    (
        "code",
        "try:\n"
        "    Quantity(value=3.2, unit='Hz', provenance=Provenance.SYNTHETIC, std_dev=-0.1)\n"
        "except ValueError as exc:\n"
        "    print(exc.errors()[0]['type'], exc.errors()[0]['loc'])",
    ),
    ("md", "Samples are stored as given; the package only checks that the list is not empty."),
    (
        "code",
        "import statistics\n"
        "draws = [3.11, 3.25, 3.19, 3.30, 3.15, 3.22, 3.18]\n"
        "qs = Quantity(\n"
        "    value=statistics.mean(draws), unit='Hz', provenance=Provenance.SYNTHETIC,\n"
        "    samples=draws,\n"
        ")\n"
        "round(qs.value, 4), len(qs.samples), round(statistics.stdev(qs.samples), 4)",
    ),
    ("md", "An interval is a lower and an upper bound. Coverage goes in `source_note`."),
    (
        "code",
        "qi = Quantity(\n"
        "    value=3.2, unit='Hz', provenance=Provenance.SYNTHETIC, interval=(3.05, 3.35),\n"
        "    source_note='95 percent interval, demo',\n"
        ")\n"
        "print(qi.interval, qi.source_note)\n"
        "try:\n"
        "    Quantity(value=3.2, unit='Hz', provenance=Provenance.SYNTHETIC, interval=(3.4, 3.0))\n"
        "except ValueError as exc:\n"
        "    print(exc.errors()[0]['msg'])",
    ),
    (
        "md",
        "The three forms are independent of each other and of `value`. The schema checks shape, "
        "not consistency.",
    ),
    (
        "code",
        "odd = Quantity(\n"
        "    value=10.0, unit='Hz', provenance=Provenance.SYNTHETIC, std_dev=0.5,\n"
        "    interval=(1.0, 2.0),\n"
        ")\n"
        "odd.value, odd.interval",
    ),
]


def build(name: str, cells: list[tuple[str, str]]) -> None:
    """Create, execute and write one notebook."""
    nb = nbformat.v4.new_notebook()
    nb.cells = [
        nbformat.v4.new_markdown_cell(src) if kind == "md" else nbformat.v4.new_code_cell(src)
        for kind, src in cells
    ]
    nb.metadata["kernelspec"] = {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3",
    }
    NotebookClient(
        nb, timeout=120, kernel_name="python3", resources={"metadata": {"path": str(ROOT)}}
    ).execute()
    nbformat.write(nb, OUT / name)
    sys.stdout.write(f"wrote {name}\n")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build("01_provenance_propagation.ipynb", NB1)
    build("02_tamper_evidence_and_schema.ipynb", NB2)
    build("03_uncertainty.ipynb", NB3)
