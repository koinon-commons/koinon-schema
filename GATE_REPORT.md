# Gate Report: koinon-schema

| ID | Status | Description |
| --- | --- | --- |
| ruff-check | PASS | Ruff lint check |
| ruff-format | PASS | Ruff format check |
| pyright | PASS | Pyright basic type check |
| pytest | PASS | Full test suite (15 passed) |
| license-gate | PASS | Permissive license check |
| S1 | PASS | round trip (object to JSON to object) is exact for all examples. |
| S2 | PASS | an assessment built from one SYNTHETIC input is tagged SYNTHETIC. |
| S3 | PASS | a Building with only an id validates. |
| S4 | PASS | the content hash changes when any result changes and is stable across runs and platforms. |
| S5 | PASS | the exported JSON Schema validates the examples using a second, independent validator (jsonschema). |

## Illustrative or Stubbed Items
- None. `koinon-schema` defines only data contracts and provenance rules; examples `05`, `08`, `09`, `10` contain synthetic/illustrative values clearly tagged as such.

## Notes / Open Questions
- `Building.field_provenance` and `Building.field_history` were included as optional defaulting dicts to support `field-kit` merging without breaking minimal `Building(id=...)` validation.
