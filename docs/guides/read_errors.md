# How to read validation errors

Validation failures raise `pydantic.ValidationError`, which is a subclass of `ValueError`.
Catch `ValueError` if you do not want to import pydantic. The `errors()` method returns a
structured list; the CLI prints the full text.

## Structured errors

```python example
from koinon_schema import Building

try:
    Building(id="", storeys=0, location={"latitude": 123, "longitude": 0})
except ValueError as exc:
    for err in exc.errors():
        print(err["loc"], err["type"])
```

Output:

```text
('id',) string_too_short
('location', 'latitude') less_than_equal
('storeys',) greater_than_equal
```

Each error has a location path `loc`, a machine-readable `type`, and a human message `msg`.

## Errors from model validators

Rules that involve several fields (class probabilities, interval order, the content hash) are
raised as `value_error` with the explanation in `msg`.

```python example
from koinon_schema import Provenance, Quantity

try:
    Quantity(value=1.0, unit="m", provenance=Provenance.ASSUMED, interval=(5.0, 1.0))
except ValueError as exc:
    err = exc.errors()[0]
    print(err["type"], "|", err["msg"])
```

Output:

```text
value_error | Value error, interval lower bound must not exceed upper bound.
```

## Errors from the helpers

`detect_kind` and `validate_record` raise plain `ValueError` for problems outside the models.

```python example
from koinon_schema import detect_kind, validate_record

for call in (lambda: detect_kind({"name": "x"}), lambda: validate_record({"id": "x"}, kind="bad")):
    try:
        call()
    except ValueError as exc:
        print(exc)
```

Output:

```text
Cannot infer record kind: expected 'id' or 'building_id'.
Unknown schema kind: 'bad'.
```
