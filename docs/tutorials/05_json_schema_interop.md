# Tutorial 5: JSON Schema for other languages and tools

`export_schema` produces a JSON Schema for each record kind so that tools written in other
languages can check the shape of a record. This tutorial exports a schema, validates the
repository examples with the independent `jsonschema` library, and shows which rules the
schema cannot express. See [Schema contract](../theory/schema_contract.md).

The `jsonschema` package is a development dependency; `uv sync` installs it.

## Export

```python example
from koinon_schema import export_schema

schema = export_schema("building")
print(schema["title"], sorted(schema["properties"]))
print("required:", schema["required"])
```

Output:

```text
Building ['field_history', 'field_provenance', 'floor_area', 'id', 'location', 'occupancy_count', 'storeys', 'structural_class', 'year_built']
required: ['id']
```

## Validate the examples with a second validator

```python example
import json
from pathlib import Path

import jsonschema

from koinon_schema import detect_kind, export_schema

ok = 0
for path in sorted(Path("examples").glob("*.json")):
    data = json.loads(path.read_text(encoding="utf-8"))
    schema = export_schema(detect_kind(data))
    jsonschema.validate(data, schema)
    ok += 1
print(ok, "example files pass the exported JSON Schema")
```

Output:

```text
10 example files pass the exported JSON Schema
```

## What the JSON Schema cannot check

Two rules live in Python validators and do not appear in the exported schema: probabilities
must sum to 1, and the content hash must match. A record can therefore pass the JSON Schema
and still be rejected by the Python models.

```python example
import jsonschema

from koinon_schema import Building, export_schema

record = {"id": "SYN-9", "structural_class": {"A": 0.5, "B": 0.3}}
jsonschema.validate(record, export_schema("building"))
print("JSON Schema: accepted")
try:
    Building.model_validate(record)
except ValueError as exc:
    print("Python models: rejected,", exc.errors()[0]["msg"])
```

Output:

```text
JSON Schema: accepted
Python models: rejected, Value error, structural_class probabilities must sum to 1.0, got 0.8.
```

A consumer in another language should reimplement these two rules; both are described in
[Theory](../theory.md).

## Export from the command line

```bash
uv run koinon-schema export-schema assessment --out assessment.schema.json
```
