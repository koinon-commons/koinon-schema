# Methods

## Provenance propagation

Let `T` be the tags of all assessment inputs and all result quantities, and let
`r(t)` be the precedence rank: MEASURED 0, ASSUMED 1, DEFAULT 2, ILLUSTRATIVE 3,
SYNTHETIC 4. The overall tag is

    overall = argmax over t in T of r(t)

so any SYNTHETIC input makes the whole assessment SYNTHETIC. A banner is required
when overall is SYNTHETIC or ILLUSTRATIVE. The ranking is a design rule, not a
literature constant; no source file applies.

## Content hash

    content_hash = SHA-256( canonical_json( assessment without content_hash ) )

where canonical JSON has sorted keys, separators `,` and `:`, and ASCII escaping.
Symbols: `assessment` is the JSON-mode dump of the model. No numerical constants
are involved.

## Structural class probabilities

A `Building.structural_class` mapping p_c must satisfy 0 <= p_c <= 1 and
|sum_c p_c - 1| <= 1e-6. The tolerance 1e-6 is a numerical choice (DEFAULT), not
taken from a source.
