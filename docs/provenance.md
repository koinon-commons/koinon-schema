# Module: koinon_schema.provenance

## Purpose

Defines the five provenance tags (`MEASURED`, `ASSUMED`, `DEFAULT`, `SYNTHETIC`,
`ILLUSTRATIVE`) and the rule that propagates them from inputs to results.

## Inputs

- `combine(tags)`: an iterable of `Provenance` values. Must not be empty.
- `requires_banner(tag)`: one `Provenance` value.

## Outputs

- `combine` returns the least-direct tag in the collection (a `Provenance`).
  Order from most to least direct: `MEASURED`, `ASSUMED`, `DEFAULT`,
  `ILLUSTRATIVE`, `SYNTHETIC`.
- `requires_banner` returns `True` for `SYNTHETIC` and `ILLUSTRATIVE`.

The module returns tags, not quantities, so it carries no uncertainty of its own.

## Example

```python example
from koinon_schema import Provenance, combine, requires_banner

tag = combine([Provenance.MEASURED, Provenance.SYNTHETIC])
assert tag is Provenance.SYNTHETIC
assert requires_banner(tag)
assert not requires_banner(Provenance.MEASURED)
```
