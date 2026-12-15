# Gallery

Every image is produced by a script in `scripts/figures/` from the package's own code.
All records are SYNTHETIC. Nothing here is real measured data.

## Schema relationships

![Schema diagram](_static/img/schema_diagram.svg)

`scripts/figures/make_schema_diagram.py`. Box contents are read from the Pydantic models.

## Provenance propagation

![Provenance propagation](_static/img/provenance_propagation.png)

`scripts/figures/make_provenance.py`. Left: the result of `combine(a, b)` for every pair of
tags. Right: an assessment whose overall tag is the least direct tag among its inputs and results.

## Validation pass and fail

![Validation demos](_static/img/validation_demo.png)

`scripts/figures/make_validation.py`. Four rejected records show the error text; the last
shows that editing a result after hashing is detected.
