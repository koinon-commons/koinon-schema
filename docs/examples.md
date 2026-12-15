# Worked examples

All records are SYNTHETIC. The code blocks are executed by the test suite
(`tests/test_docs_gate.py`).

## Provenance tracking and the content hash

```python example
from koinon_schema import Assessment, Provenance, Quantity

a = Assessment(
    building_id="SYN-001",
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
print(a.content_hash)
assert a.overall_provenance is Provenance.SYNTHETIC
```

Output:

```text
SYNTHETIC
da6ff760e82391e92c97b718137f9f58cc68f0701b7142280d5778791a35ae68
```

One SYNTHETIC result makes the whole assessment SYNTHETIC, even though one input was `MEASURED`.

## Detecting an edit

```python example
from koinon_schema import Assessment, Provenance, Quantity, validate_record

a = Assessment(
    building_id="SYN-001",
    method_name="demo",
    method_version="0.1.0",
    inputs={"x": Provenance.MEASURED},
    results={"f": Quantity(value=3.0, unit="Hz", provenance=Provenance.SYNTHETIC)},
    timestamp="2026-01-01T00:00:00Z",
)
record = a.model_dump(mode="json")
record["results"]["f"]["value"] = 9.9
try:
    validate_record(record)
except ValueError as exc:
    print("rejected:", "content_hash does not match" in str(exc))
```

Output:

```text
rejected: True
```

## Validation from the command line

```bash
uv run koinon-schema validate examples/
uv run koinon-schema export-schema
```

The `examples/` folder holds ten records (complete, sparse, mixed provenance) that the
quickstart validates. See the [gallery](gallery.md) for pass and fail cases.
