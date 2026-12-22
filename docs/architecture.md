# Architecture

## Layout

```text
src/koinon_schema/
    provenance.py   Provenance enum, combine(), requires_banner()
    models.py       Quantity, Location, Building, Assessment (pydantic v2)
    schema_io.py    export_schema(), detect_kind(), validate_record(), load_and_validate()
    cli.py          koinon-schema validate / export-schema
    __init__.py     re-exports the public names
```

![Schema relationships](_static/img/schema_diagram.svg)

## Dependency direction

```text
cli  ->  schema_io  ->  models  ->  provenance
```

Each module imports only from the ones to its right. `provenance` has no dependencies beyond
the standard library; `models` adds pydantic. The only runtime dependency of the package is
`pydantic>=2.0`.

## Data flow

1. A JSON file is read as UTF-8 and decoded to a dictionary (`load_and_validate`).
2. `detect_kind` decides between building and assessment from the presence of `building_id` or
   `id`.
3. The matching pydantic model validates field types and bounds, then runs its model-level
   validator.
4. For an `Assessment` the model-level validator computes the propagated provenance with
   `combine`, rejects a disagreeing `overall_provenance`, computes the content hash, and
   rejects a disagreeing `content_hash`.
5. The CLI prints one line per file and returns an exit status.

## Design choices

- **Pydantic v2 models.** They give strict validation and JSON Schema export from one
  definition, with no hand-written schema to keep in step.
- **Provenance is a string enumeration.** Members compare equal to their names and serialise
  to plain strings in JSON.
- **Everything optional except identity.** Only `Building.id` is required, so sparse
  inventories are first-class records. Missing means `None`, never a default number.
- **Uncertainty beside the value.** `Quantity` keeps the unit, tag and uncertainty together so
  that a number cannot be copied without them.
- **Canonical JSON for the hash.** Sorted keys, compact separators and ASCII escapes make the
  digest independent of formatting. See [Content hash](theory/content_hash.md).
- **No verdict language in package code.** A test scans `src/` for words that would present
  a record as a safety finding, because this package only describes data.
- **Jsonschema as an independent check.** It is a development dependency used by the tests to
  confirm that the exported schema accepts the examples.

## Extension points

- **New record kinds.** Add a model in `models.py`, a branch in `export_schema`,
  `detect_kind` and `validate_record`, a docs page and tests. Keep the kind detection
  unambiguous.
- **New tags.** Adding a `Provenance` member needs a rank in `_PRECEDENCE`, a decision on the
  banner rule, and a version bump, because stored records may carry the old set.
- **Downstream tools.** Wrap results in `Assessment`; do not subclass the models.

## Compatibility

The package is alpha. Fields may be added in a minor release; removing or renaming a field is
a breaking change that will be listed in the [changelog](changelog.md).
