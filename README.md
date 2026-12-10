# koinon-schema

[![CI](https://github.com/koinon-commons/koinon-schema/actions/workflows/ci.yml/badge.svg)](https://github.com/koinon-commons/koinon-schema/actions/workflows/ci.yml)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-blue)](LICENSE)
[![Code style: ruff](https://img.shields.io/badge/lint-ruff-261230)](https://docs.astral.sh/ruff/)
![Status: alpha](https://img.shields.io/badge/status-alpha-orange)

`koinon-schema` defines the shared data models, provenance tags, and JSON Schema contracts used across Koinon Commons structural screening and monitoring tools. It validates building inventories and assessment records with explicit uncertainty and content hashing.

**What it does not do:** It does not compute structural risk, collect field measurements, or issue safety verdicts about any building.

## Quickstart

```bash
uv sync
uv run koinon-schema validate examples/
```

### Install

This package has no sibling path dependencies, so a single clone is enough. Clone this
repository, run `uv sync`, and the `koinon-schema` command is available through `uv run`.
Other Koinon Commons tools depend on this package as an editable path dependency, so they
expect it in a sibling folder, side by side (for example `koinon-schema/` next to
`school-screen/`, referenced as `../koinon-schema`).

## Provenance Tags

Every quantity and assessment carries one of five provenance tags:
- `MEASURED`
- `ASSUMED`
- `DEFAULT`
- `SYNTHETIC`
- `ILLUSTRATIVE`

Results computed from `SYNTHETIC` or `ILLUSTRATIVE` inputs inherit that tag.

## Independence

Nothing in this repository requires a Phylas product, Phylas account, or Phylas data. All tools run locally and offline.

## Repository map

| Path | Contents |
|---|---|
| `src/koinon_schema/` | Package: provenance tags, models, JSON Schema export, CLI |
| `tests/` | Acceptance tests (S1 to S5, D1 to D4) and the no-verdict phrase test |
| `docs/` | Documentation pages, methods, decisions, dependencies, open source needs |
| `examples/` | Example building and assessment records that the quickstart validates |
| `scripts/` | `gate.py` (acceptance gate) and `license_gate.py` (licence check) |
| `sources/` | Source files supplied by the data owner for any transcribed constant |
| `gates.json` | Acceptance criteria run by the gate |
| `CHANGELOG.md` | Release notes |
