# Tutorial 1: Quickstart

This tutorial installs the package, validates the ten example records that ship with the
repository, and builds a first record in Python. Every code block marked as an example is run
by the test suite, and the output shown is what the code prints. All records are SYNTHETIC.

## Install

The package has no sibling dependencies. Clone the repository and let `uv` create the
environment.

```bash
git clone https://github.com/koinon-commons/koinon-schema
cd koinon-schema
uv sync
```

## Validate the examples

```python example
import contextlib
import io

from koinon_schema.cli import main

buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    status = main(["validate", "examples/"])
print(buf.getvalue().replace("\\", "/"), end="")
print("exit status:", status)
```

Output:

```text
OK: examples/01_building_complete.json
OK: examples/02_building_sparse_id_only.json
OK: examples/03_building_partial_location.json
OK: examples/04_building_uncertain_class.json
OK: examples/05_building_synthetic.json
OK: examples/06_assessment_measured.json
OK: examples/07_assessment_assumed.json
OK: examples/08_assessment_illustrative.json
OK: examples/09_assessment_synthetic.json
OK: examples/10_assessment_mixed_provenance.json
exit status: 0
```

The same command line is `uv run koinon-schema validate examples/`. On Windows the paths print with backslashes; the block above normalises them to forward
slashes so the output is the same everywhere. The exit status is 0 only if every file is valid.

## Build a building record

Only the identifier is required. Everything else is optional, so a record can be as sparse as
the data you have.

```python example
from koinon_schema import Building, Location, Provenance

b = Building(
    id="SYN-A1",
    year_built=1974,
    storeys=3,
    location=Location(latitude=36.75, longitude=3.06, precision_m=25.0),
    structural_class={"RC_frame": 0.6, "masonry": 0.4},
)
print(b.id, b.year_built, b.storeys)
print(b.location.provenance.value, b.location.precision_m)
print(b.structural_class)
```

Output:

```text
SYN-A1 1974 3
MEASURED 25.0
{'RC_frame': 0.6, 'masonry': 0.4}
```

Note that `Location.provenance` defaults to `MEASURED`. The default is a convenience of the
model, not a claim by the package that your coordinates were measured. If your coordinates
are an assumption, say so: `Location(..., provenance=Provenance.ASSUMED)`.

## Build an assessment

An assessment records the output of some method together with the provenance of its inputs.
The package computes the overall tag and a content hash for you.

```python example
from koinon_schema import Assessment, Provenance, Quantity

a = Assessment(
    building_id="SYN-A1",
    method_name="demo",
    method_version="0.1.0",
    inputs={"accel": Provenance.MEASURED, "mass": Provenance.DEFAULT},
    results={
        "freq_1": Quantity(value=3.2, unit="Hz", provenance=Provenance.SYNTHETIC, std_dev=0.08)
    },
    seed=1,
    timestamp="2026-01-01T00:00:00Z",
)
print(a.overall_provenance.value)
print(a.content_hash[:16])
```

Output:

```text
SYNTHETIC
4244f971ecec759b
```

Next: [Tutorial 2](02_provenance.md) explains how the overall tag is chosen.
