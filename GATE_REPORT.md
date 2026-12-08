# Gate Report: koinon-schema

| ID | Status | Description |
| --- | --- | --- |
| ruff-check | PASS | Ruff lint check |
| ruff-format | PASS | Ruff format check |
| pyright | PASS | Pyright basic type check |
| pytest | PASS | Full test suite (20 passed) |
| license-gate | PASS | Permissive license check |
| S1 | PASS | round trip (object to JSON to object) is exact for all examples. |
| S2 | PASS | an assessment built from one SYNTHETIC input is tagged SYNTHETIC. |
| S3 | PASS | a Building with only an id validates. |
| S4 | PASS | the content hash changes when any result changes and is stable across runs and platforms. |
| S5 | PASS | the exported JSON Schema validates the examples using a second, independent validator (jsonschema). |
| D1 | PASS | every module under src/ has a docs/ page. |
| D2 | PASS | every code block marked as an example in docs/ runs. |
| D3 | PASS | CHANGELOG.md has a section for every tag and the pyproject.toml version matches the latest tag. |
| D4 | PASS | no commit subject lacks an allowed prefix or contains an attribution trailer. |

## Illustrative or Stubbed Items
- None. `koinon-schema` defines only data contracts and provenance rules; examples `05`, `08`, `09`, `10` contain synthetic/illustrative values clearly tagged as such.

## Notes / Open Questions
- `Building.field_provenance` and `Building.field_history` were included as optional defaulting dicts to support `field-kit` merging without breaking minimal `Building(id=...)` validation.

- D1 to D4 were added in a catch-up unit (see docs/DECISIONS.md): D4 checks subjects only after `cf165ae`. Criteria passed: 9 of 9 listed S1-S5, D1-D4; nothing here is measured, and the example records are synthetic or illustrative where tagged.
