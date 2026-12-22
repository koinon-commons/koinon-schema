# Tutorial 3: Carrying uncertainty

A `Quantity` stores a value, a unit, a provenance tag and, optionally, one description of
its uncertainty: a standard deviation, a list of samples, or an interval. This tutorial shows
each form and what the package does and does not check. Background:
[Uncertainty representations](../theory/uncertainty.md).

## Standard deviation

```python example
from koinon_schema import Provenance, Quantity

q = Quantity(value=3.2, unit="Hz", provenance=Provenance.SYNTHETIC, std_dev=0.08)
print(q.value, q.unit, q.std_dev)
```

Output:

```text
3.2 Hz 0.08
```

A negative standard deviation is rejected.

```python example
from koinon_schema import Provenance, Quantity

try:
    Quantity(value=3.2, unit="Hz", provenance=Provenance.SYNTHETIC, std_dev=-0.1)
except ValueError as exc:
    print(exc.errors()[0]["type"], exc.errors()[0]["loc"])
```

Output:

```text
greater_than_equal ('std_dev',)
```

## Samples

Samples are draws that represent the uncertainty of the value. The package stores them and
checks only that the list is not empty. Summaries are yours to compute.

```python example
import statistics

from koinon_schema import Provenance, Quantity

draws = [3.11, 3.25, 3.19, 3.30, 3.15, 3.22, 3.18]
q = Quantity(
    value=statistics.mean(draws), unit="Hz", provenance=Provenance.SYNTHETIC, samples=draws
)
print(round(q.value, 4), len(q.samples))
print("sample std dev:", round(statistics.stdev(q.samples), 4))

try:
    Quantity(value=1.0, unit="Hz", provenance=Provenance.SYNTHETIC, samples=[])
except ValueError as exc:
    print("empty samples rejected:", exc.errors()[0]["msg"])
```

Output:

```text
3.2 7
sample std dev: 0.0632
empty samples rejected: Value error, samples must not be empty when provided.
```

## Interval

An interval is a lower and an upper bound in the unit of the value. The coverage level is not
a field; put it in `source_note`.

```python example
from koinon_schema import Provenance, Quantity

q = Quantity(
    value=3.2,
    unit="Hz",
    provenance=Provenance.SYNTHETIC,
    interval=(3.05, 3.35),
    source_note="95 percent interval, demo",
)
print(q.interval, q.source_note)

try:
    Quantity(value=3.2, unit="Hz", provenance=Provenance.SYNTHETIC, interval=(3.4, 3.0))
except ValueError as exc:
    print(exc.errors()[0]["msg"])
```

Output:

```text
(3.05, 3.35) 95 percent interval, demo
Value error, interval lower bound must not exceed upper bound.
```

## What is not checked

The three forms are independent of each other and of `value`. The schema checks that each is
well formed, not that they are mutually consistent.

```python example
from koinon_schema import Provenance, Quantity

q = Quantity(
    value=10.0,
    unit="Hz",
    provenance=Provenance.SYNTHETIC,
    std_dev=0.5,
    interval=(1.0, 2.0),
)
print("accepted although value lies outside interval:", q.value, q.interval)
```

Output:

```text
accepted although value lies outside interval: 10.0 (1.0, 2.0)
```

This is deliberate: the schema is a contract about shape, and consistency rules belong to the
tool that produces the numbers. See [Limitations](../limitations.md). Units are free text;
`"Hz"` and `"hz"` are different strings to the schema.

Next: [Tutorial 4](04_tamper_evidence.md).
