# How to use the schema from another tool

A downstream tool takes inputs, runs its own method, and wraps the numbers it produced in an
`Assessment`. The schema then carries the provenance and a content hash with them.

## Wrap results

```python example
from koinon_schema import Assessment, Provenance, Quantity, requires_banner

# The numbers come from your own method. Here they are made up for the demonstration.
result = Quantity(value=2.9, unit="Hz", provenance=Provenance.SYNTHETIC, std_dev=0.12)
assessment = Assessment(
    building_id="SYN-77",
    method_name="my_method",
    method_version="1.0.0",
    inputs={"geometry": Provenance.ASSUMED, "stiffness": Provenance.DEFAULT},
    results={"f1": result},
    seed=42,
    timestamp="2026-01-01T00:00:00Z",
)
print(assessment.overall_provenance.value, requires_banner(assessment.overall_provenance))
```

Output:

```text
SYNTHETIC True
```

## Show the banner

If `requires_banner` is true, your report must say that the values are SYNTHETIC or
ILLUSTRATIVE. The package supplies the rule, not the wording.

## Write the record to disk and read it back

```python example
import tempfile
from pathlib import Path

from koinon_schema import Assessment, Provenance, Quantity, load_and_validate

a = Assessment(
    building_id="SYN-77",
    method_name="my_method",
    method_version="1.0.0",
    inputs={"geometry": Provenance.ASSUMED},
    results={"f1": Quantity(value=2.9, unit="Hz", provenance=Provenance.SYNTHETIC)},
    timestamp="2026-01-01T00:00:00Z",
)
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp, "a.json")
    path.write_text(a.model_dump_json(indent=2), encoding="utf-8")
    back = load_and_validate(path)
print(back == a, back.content_hash == a.content_hash)
```

Output:

```text
True True
```

## Depend on the package

Tools in the same collection use a path dependency to a sibling clone, for example
`koinon-schema = { path = "../koinon-schema", editable = true }` under `[tool.uv.sources]`.
Pin the version you tested against and re-run your tests when you update.

## Do not put verdicts in records

The schema describes data. Do not encode statements that a building is acceptable or not
inside `method_name`, `source_note` or result names. Tools built on this schema prioritise
inspection by an engineer; they do not replace it.
