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

## Where to start

| If you want to | Go to |
|---|---|
| Run something in five minutes | [Tutorial 1: Quickstart](tutorials/01_quickstart.md) |
| Understand provenance tags | [Tutorial 2](tutorials/02_provenance.md) and [Provenance order](theory/provenance_order.md) |
| Carry uncertainty | [Tutorial 3](tutorials/03_uncertainty.md) |
| Check that a record was not edited | [Tutorial 4](tutorials/04_tamper_evidence.md) |
| Use the JSON Schema from another tool | [Tutorial 5](tutorials/05_json_schema_interop.md) |
| Do a specific job | [How-to guides](guides/validate_in_ci.md) |
| Look up a function or field | [API reference](api_reference.md), [Field reference](field_reference.md) |
| See the figures | [Gallery](gallery.md) |
| Know what it does not do | [Limitations](limitations.md), [FAQ](faq.md) |

## Notebooks

Three executed notebooks with stored outputs are in the repository under
[`notebooks/`](https://github.com/koinon-commons/koinon-schema/tree/main/notebooks).

## Pages

- Tutorials: five, executed with outputs shown.
- Concepts: [Architecture](architecture.md), [Theory](theory.md) and the pages under it.
- Reference: [API reference](api_reference.md), [Field reference](field_reference.md), module
  pages [provenance](provenance.md), [models](models.md), [schema_io](schema_io.md),
  [cli](cli.md).
- Project: [METHODS](METHODS.md), [DEPENDENCIES](DEPENDENCIES.md),
  [NEEDS_SOURCES](NEEDS_SOURCES.md), [Glossary](glossary.md), [Performance](performance.md),
  [Changelog](changelog.md), [Status](status.md).
