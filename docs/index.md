# koinon-schema

**Shared data contracts for buildings, quantities with provenance, and verifiable assessments.**

<p align="center"><img src="_static/img/schema_diagram.svg" alt="Schema relationship diagram (SYNTHETIC illustration)" width="90%"></p>

koinon-schema defines the shared records used across Koinon Commons: buildings,
assessments, provenance tags, and their JSON Schema.

## What it is

- Data contracts with explicit uncertainty and provenance on every quantity.
- A content hash on every assessment so published records can be checked.
- A small CLI to validate JSON files and export JSON Schema.

## What it is not

- It computes no structural risk and collects no measurements.
- It never states or implies that a building is safe or unsafe. Tools built on
  it prioritise inspection by an engineer.
- It holds no personal data and needs no Phylas product, account or data.

All figures on this site are generated from the package's own code on SYNTHETIC records.

## Pages

- [Gallery](gallery.md): generated figures.
- [Theory](theory.md): provenance propagation, content hashing, uncertainty.
- [Worked examples](examples.md): executed, with outputs shown.
- [Field reference](field_reference.md): generated from the model code.
- API: [provenance](provenance.md), [models](models.md), [schema_io](schema_io.md), [cli](cli.md)
- [METHODS](METHODS.md), [DECISIONS](DECISIONS.md), [DEPENDENCIES](DEPENDENCIES.md),
  [NEEDS_SOURCES](NEEDS_SOURCES.md)
- [Status](status.md)
