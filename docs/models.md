# Module: koinon_schema.models

## Purpose

Pydantic v2 data contracts shared by every Koinon repo: `Quantity`, `Location`,
`Building` and `Assessment`. Buildings describe structures, never people.

## Inputs

- `Quantity`: `value`, `unit`, `provenance`, and optional `std_dev`, `samples`,
  `interval`, `source_note`.
- `Building`: only `id` is required. Location, year, storeys, structural class
  probabilities (must sum to 1), floor area and occupancy count are optional.
- `Assessment`: building id, method name and version, input provenance map,
  result map of `Quantity`, optional seed and timestamp.

## Outputs

- An `Assessment` computes `overall_provenance` by propagating the tags of all
  inputs and results with `combine`, and a SHA-256 `content_hash` over its
  canonical JSON (every field except the hash itself). A wrong supplied hash or
  a wrong supplied provenance is rejected.
- Uncertainty is carried by `Quantity` as a standard deviation, samples or an
  interval, together with the value.

## Example

```python example
from koinon_schema import Assessment, Building, Provenance, Quantity

assert Building(id="SCH-001").id == "SCH-001"

result = Quantity(
    value=3.2, unit="Hz", provenance=Provenance.SYNTHETIC, interval=(3.05, 3.35)
)
a = Assessment(
    building_id="SCH-001",
    method_name="demo",
    method_version="0.1.0",
    inputs={"accel": Provenance.MEASURED},
    results={"freq_1": result},
    seed=1,
)
assert a.overall_provenance is Provenance.SYNTHETIC
assert len(a.content_hash) == 64
```
