# Tutorial 4: Tamper evidence with the content hash

Every `Assessment` carries a SHA-256 hash of its own contents. This tutorial shows how the
hash is computed, that it does not depend on key order, and what it does and does not prove.
Theory: [Content hash](../theory/content_hash.md).

## A record and its hash

```python example
from koinon_schema import Assessment, Provenance, Quantity

a = Assessment(
    building_id="SYN-001",
    method_name="demo",
    method_version="0.1.0",
    inputs={"accel": Provenance.MEASURED},
    results={"freq_1": Quantity(value=3.2, unit="Hz", provenance=Provenance.SYNTHETIC)},
    seed=1,
    timestamp="2026-01-01T00:00:00Z",
)
print(a.content_hash)
print(a.compute_hash() == a.content_hash)
```

Output:

```text
05642a3266c5c40e8e5aacdf01535ab1cc4470067deb0bfee5168b3889d969e2
True
```

## Key order does not matter

The hash is computed over canonical JSON with sorted keys, so reordering the keys of a
stored record leaves the hash unchanged.

```python example
import json

from koinon_schema import Assessment, Provenance, Quantity, validate_record

a = Assessment(
    building_id="SYN-001",
    method_name="demo",
    method_version="0.1.0",
    inputs={"accel": Provenance.MEASURED},
    results={"freq_1": Quantity(value=3.2, unit="Hz", provenance=Provenance.SYNTHETIC)},
    seed=1,
    timestamp="2026-01-01T00:00:00Z",
)
record = json.loads(a.model_dump_json())
reordered = dict(reversed(list(record.items())))
print(list(record)[:3], list(reordered)[:3])
print(validate_record(reordered).content_hash == a.content_hash)
```

Output:

```text
['building_id', 'method_name', 'method_version'] ['content_hash', 'timestamp', 'seed']
True
```

## Editing a result is detected

```python example
import json

from koinon_schema import Assessment, Provenance, Quantity, validate_record

a = Assessment(
    building_id="SYN-001",
    method_name="demo",
    method_version="0.1.0",
    inputs={"accel": Provenance.MEASURED},
    results={"freq_1": Quantity(value=3.2, unit="Hz", provenance=Provenance.SYNTHETIC)},
    seed=1,
    timestamp="2026-01-01T00:00:00Z",
)
record = json.loads(a.model_dump_json())
record["results"]["freq_1"]["value"] = 9.9
try:
    validate_record(record)
except ValueError as exc:
    print("rejected:", "content_hash does not match" in str(exc))
```

Output:

```text
rejected: True
```

## What the hash does not prove

Someone who edits a record can also recompute the hash. The hash detects silent or accidental
edits; it is not a signature and says nothing about who wrote the record.

```python example
import json

from koinon_schema import Assessment, Provenance, Quantity, validate_record

a = Assessment(
    building_id="SYN-001",
    method_name="demo",
    method_version="0.1.0",
    inputs={"accel": Provenance.MEASURED},
    results={"freq_1": Quantity(value=3.2, unit="Hz", provenance=Provenance.SYNTHETIC)},
    seed=1,
    timestamp="2026-01-01T00:00:00Z",
)
record = json.loads(a.model_dump_json())
record["results"]["freq_1"]["value"] = 9.9
record["content_hash"] = ""  # ask the model to recompute it
forged = validate_record(record)
print("accepted with new hash:", forged.content_hash != a.content_hash)
```

Output:

```text
accepted with new hash: True
```

If you need to show who produced a record, sign the record or its hash with a tool built for
that, outside this package.

Next: [Tutorial 5](05_json_schema_interop.md).
