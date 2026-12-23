# Limitations and honesty

This page lists what the package does not do, and what the evidence in this repository does
and does not show.

## Scope

- It defines records. It computes no structural risk, collects no measurements and issues no
  safety verdicts. Tools built on it prioritise inspection by an engineer.
- All example records, figures and benchmark numbers in this repository are SYNTHETIC. No
  field data is used anywhere. Nothing here validates the schema against a real inventory.

## Technical limits

- **Units are labels.** They are not parsed, converted or compared.
- **Uncertainty fields are not cross-checked.** A value may lie outside its interval and
  `std_dev` may disagree with `samples`.
- **The content hash is not a signature.** It detects edits that do not recompute the hash.
- **The hash form is Python specific.** Float formatting follows Python's JSON encoder; see
  [Content hash](theory/content_hash.md).
- **JSON Schema is weaker than the models.** Eight rules are enforced only in Python; see
  [Schema contract](theory/schema_contract.md).
- **Free-text fields are not screened.** `source_note`, `field_history` and `method_name`
  accept any text, including text that should not be stored.
- **Unknown fields are ignored.** A key that is not a model field is dropped on validation, not
  rejected, so a misspelt optional field disappears silently and is not covered by the content
  hash. Check spelling against the [field reference](field_reference.md).
- **Timestamps without an offset are stored without one.**
- **The provenance order is a design rule,** not a standard. Two distinct weak inputs
  collapse to one tag.
- **One tag per input, not per element.** Inputs are named, not versioned.

## Evidence limits

- The hash sensitivity figure checks one record and 1000 edits. It supports the expectation
  from the SHA-256 design, not a security claim.
- The throughput figure is a single run on one machine and varies by hardware and load.
  See [Performance](performance.md).
- CI runs on Linux with Python 3.12 only. Windows behaviour is covered by local runs by the
  maintainer, not by CI.
- No real data is shipped. This package defines a data contract, so its examples need only the
  shape of a record, not measured values. Bundling a real building assessment would add no test
  of the contract, and a real record would need its own source URL, licence and retrieval date
  recorded. All records are tagged SYNTHETIC. Real-data examples belong in the packages that
  produce measurements, not in the schema.

## Status

Alpha. The set of fields may grow. See [Status](status.md) and the [changelog](changelog.md).
