# Gallery

Every image is produced by a script in `scripts/figures/` from the package's own code or from
the committed `examples/` folder. All records are SYNTHETIC. Nothing here is real measured
data. Scripts that need matplotlib run with `uv run --with matplotlib python <script>`.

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

## Field presence in the example records

![Field presence in examples](_static/img/example_completeness.png)

`scripts/figures/make_completeness.py`. Case: the ten JSON files in `examples/`, read as
committed (five buildings, five assessments). Blue cells are fields that carry a value.
The right-hand labels show the overall provenance stored in each assessment. Provenance: the
records are SYNTHETIC illustrations written for this repository.

## Content hash sensitivity

![Hash avalanche](_static/img/hash_avalanche.png)

`scripts/figures/make_avalanche.py`. Case: one SYNTHETIC assessment (3.2 Hz, standard
deviation 0.08, seed 1); 500 random relative edits to the value between 1e-12 and 1e-3, and
500 one-character extensions of the source note. Each histogram shows how many of the 256
digest bits changed. Random seed 20260101. See [Content hash](theory/content_hash.md).

## Validation throughput

![Validation throughput](_static/img/validation_scaling.png)

`scripts/figures/make_scaling.py`. Case: generated SYNTHETIC buildings and assessments,
100 to 10000 per batch, best of five timings, Python 3.12.9 on Windows AMD64. Machine
dependent; see [Performance](performance.md).
