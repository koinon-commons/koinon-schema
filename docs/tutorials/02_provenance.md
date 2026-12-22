# Tutorial 2: Provenance tags and propagation

Every quantity and every assessment carries a tag saying where it came from. This tutorial
shows the five tags, how `combine` picks the tag of a computed result, and when a report must
show a warning banner. The theory is in [Provenance order](../theory/provenance_order.md).

## The five tags

```python example
from koinon_schema import Provenance

for tag in Provenance:
    print(tag.value)
```

Output:

```text
MEASURED
ASSUMED
DEFAULT
SYNTHETIC
ILLUSTRATIVE
```

The enumeration lists the tags in declaration order. That is not the order used for
propagation; the propagation order is MEASURED, ASSUMED, DEFAULT, ILLUSTRATIVE, SYNTHETIC.

## Combining tags

`combine` returns the least direct tag present.

```python example
from koinon_schema import Provenance as P
from koinon_schema import combine

print(combine([P.MEASURED, P.ASSUMED]).value)
print(combine([P.MEASURED, P.DEFAULT, P.ASSUMED]).value)
print(combine([P.DEFAULT, P.ILLUSTRATIVE]).value)
print(combine([P.ILLUSTRATIVE, P.SYNTHETIC, P.MEASURED]).value)
```

Output:

```text
ASSUMED
DEFAULT
ILLUSTRATIVE
SYNTHETIC
```

An empty collection has no meaningful tag, so it raises an error instead of guessing.

```python example
from koinon_schema import combine

try:
    combine([])
except ValueError as exc:
    print(exc)
```

Output:

```text
Cannot combine an empty collection of provenance tags.
```

## The full pairwise table

The figure in the [gallery](../gallery.md) shows `combine(a, b)` for every pair. The table
below is computed here from the same function.

```python example
from koinon_schema import Provenance as P
from koinon_schema import combine

order = [P.MEASURED, P.ASSUMED, P.DEFAULT, P.ILLUSTRATIVE, P.SYNTHETIC]
print("row/col  " + " ".join(f"{t.value[:5]:>5}" for t in order))
for r in order:
    print(f"{r.value[:5]:<8} " + " ".join(f"{combine([r, c]).value[:5]:>5}" for c in order))
```

Output:

```text
row/col  MEASU ASSUM DEFAU ILLUS SYNTH
MEASU    MEASU ASSUM DEFAU ILLUS SYNTH
ASSUM    ASSUM ASSUM DEFAU ILLUS SYNTH
DEFAU    DEFAU DEFAU DEFAU ILLUS SYNTH
ILLUS    ILLUS ILLUS ILLUS ILLUS SYNTH
SYNTH    SYNTH SYNTH SYNTH SYNTH SYNTH
```

## Assessments inherit the tag automatically

```python example
from koinon_schema import Assessment, Provenance, Quantity

kwargs = dict(
    building_id="SYN-1",
    method_name="demo",
    method_version="0.1.0",
    timestamp="2026-01-01T00:00:00Z",
)
measured = Assessment(
    inputs={"x": Provenance.MEASURED},
    results={"f": Quantity(value=1.0, unit="Hz", provenance=Provenance.MEASURED)},
    **kwargs,
)
mixed = Assessment(
    inputs={"x": Provenance.MEASURED},
    results={"f": Quantity(value=1.0, unit="Hz", provenance=Provenance.ILLUSTRATIVE)},
    **kwargs,
)
print(measured.overall_provenance.value, mixed.overall_provenance.value)
```

Output:

```text
MEASURED ILLUSTRATIVE
```

If you pass `overall_provenance` yourself and it disagrees with the computed tag, validation
fails. This stops a record from claiming to be more direct than its inputs.

```python example
from koinon_schema import Assessment, Provenance, Quantity

try:
    Assessment(
        building_id="SYN-1",
        method_name="demo",
        method_version="0.1.0",
        inputs={"x": Provenance.MEASURED},
        results={"f": Quantity(value=1.0, unit="Hz", provenance=Provenance.SYNTHETIC)},
        overall_provenance=Provenance.MEASURED,
    )
except ValueError as exc:
    print(exc.errors()[0]["msg"])
```

Output:

```text
Value error, overall_provenance MEASURED does not match propagated provenance SYNTHETIC.
```

## When a banner is required

```python example
from koinon_schema import Provenance, requires_banner

print({t.value: requires_banner(t) for t in Provenance})
```

Output:

```text
{'MEASURED': False, 'ASSUMED': False, 'DEFAULT': False, 'SYNTHETIC': True, 'ILLUSTRATIVE': True}
```

`requires_banner` is a rule for tools that display results: anything derived from SYNTHETIC
or ILLUSTRATIVE inputs must say so on screen.

Next: [Tutorial 3](03_uncertainty.md).
