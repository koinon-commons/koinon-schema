# How to record data you only partly have

Real inventories are incomplete. Only `Building.id` is required, and the schema never fills in
a missing field with an invented value.

## Leave unknown fields out

```python example
from koinon_schema import Building

b = Building(id="SYN-SPARSE")
print(b.year_built, b.storeys, b.location, b.structural_class)
```

Output:

```text
None None None None
```

`None` means "not recorded". It does not mean zero, and it does not mean "not applicable".

## Say how you know what you know

`field_provenance` maps a field name to a tag. The model does not check that the names are
real fields, so keep them in step with your own conventions.

```python example
from koinon_schema import Building, Provenance

b = Building(
    id="SYN-2",
    year_built=1965,
    storeys=2,
    field_provenance={"year_built": Provenance.ASSUMED, "storeys": Provenance.MEASURED},
)
print({k: v.value for k, v in b.field_provenance.items()})
```

Output:

```text
{'year_built': 'ASSUMED', 'storeys': 'MEASURED'}
```

## Keep a short audit trail

`field_history` holds prior values per field, as free-form dictionaries.

```python example
from koinon_schema import Building

b = Building(
    id="SYN-3",
    storeys=4,
    field_history={"storeys": [{"value": 3, "note": "corrected after site visit (demo)"}]},
)
print(b.field_history["storeys"][0]["value"], "->", b.storeys)
```

Output:

```text
3 -> 4
```

## Express classification uncertainty

When you do not know the structural class, give a probability for each candidate class. The
probabilities must sum to 1 within 1e-6.

```python example
from koinon_schema import Building

b = Building(id="SYN-4", structural_class={"masonry": 0.5, "RC_frame": 0.3, "timber": 0.2})
print(sum(b.structural_class.values()))
try:
    Building(id="SYN-5", structural_class={"masonry": 0.5, "RC_frame": 0.3})
except ValueError as exc:
    print(exc.errors()[0]["msg"])
```

Output:

```text
1.0
Value error, structural_class probabilities must sum to 1.0, got 0.8.
```

## Coordinates with a stated precision

`Location.precision_m` is the stated positional uncertainty in metres. Use a large value for a
coordinate taken from a town centroid rather than from the building.

```python example
from koinon_schema import Location, Provenance

loc = Location(latitude=36.75, longitude=3.06, precision_m=2000.0, provenance=Provenance.ASSUMED)
print(loc.precision_m, loc.provenance.value)
```

Output:

```text
2000.0 ASSUMED
```
