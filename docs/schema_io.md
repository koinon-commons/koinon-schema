# Module: koinon_schema.schema_io

## Purpose

Export JSON Schema for `Building` and `Assessment`, and validate JSON records
against them.

## Inputs

- `export_schema(kind)`: `"building"` or `"assessment"`.
- `detect_kind(data)`: a dict; `building_id` means assessment, `id` means building.
- `validate_record(data, kind="auto")`: a dict.
- `load_and_validate(path, kind="auto")`: path to a JSON file holding one object.

## Outputs

A JSON Schema dict, a kind string, or a validated `Building` or `Assessment`.
Invalid input raises `ValueError` or a pydantic `ValidationError`. Provenance
and uncertainty are those of the validated record.

## Example

```python example
from koinon_schema import detect_kind, export_schema, validate_record

assert "properties" in export_schema("building")
record = {"id": "SCH-002"}
assert detect_kind(record) == "building"
assert validate_record(record).id == "SCH-002"
```
