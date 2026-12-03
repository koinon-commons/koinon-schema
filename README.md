# koinon-schema

`koinon-schema` defines the shared data models, provenance tags, and JSON Schema contracts used across Koinon Commons structural screening and monitoring tools. It validates building inventories and assessment records with explicit uncertainty and content hashing.

**What it does not do:** It does not compute structural risk, collect field measurements, or issue safety verdicts about any building.

## Quickstart

```bash
uv sync
uv run koinon-schema validate examples/
```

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
