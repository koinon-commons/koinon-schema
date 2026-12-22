# Schema contract: what is enforced where

Records are checked in two places. The Python models run every rule. The exported JSON Schema
carries the rules that JSON Schema can express: types, required fields, numeric bounds, string
length and the closed set of provenance tags.

The table was produced by running each record through both validators; the test
`tests/test_schema_contract.py` repeats the run and fails if this page and the behaviour
disagree.

| Case | JSON Schema | Python models |
|---|---|---|
| building with empty `id` | reject | reject |
| latitude 123 | reject | reject |
| `storeys` 0 | reject | reject |
| unit is an empty string | reject | reject |
| negative `std_dev` | reject | reject |
| unknown provenance tag | reject | reject |
| class probabilities sum to 0.8 | accept | reject |
| class probability 1.5 | accept | reject |
| empty `structural_class` | accept | reject |
| interval lower bound above upper | accept | reject |
| empty `samples` list | accept | reject |
| wrong `content_hash` | accept | reject |
| `overall_provenance` weaker than its inputs | accept | reject |
| assessment with no inputs and no results | accept | reject |

## Consequences

- A record that passes the JSON Schema is not necessarily valid. Use the Python models, or the
  CLI, as the authority.
- A tool in another language that checks only the JSON Schema will accept records that this
  package rejects. It must reimplement the last eight rows.
- The Python models are the source of the JSON Schema, so the two cannot drift apart in the
  rules they share.

## Unknown keys

A key that is not a model field is dropped by the Python models, so a record that carries one
is accepted and the key is absent from the validated object. The exported JSON Schema does not
forbid extra keys either. Both validators therefore accept `{"id": "a", "bogus": 1}`.
