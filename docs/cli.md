# Module: koinon_schema.cli

## Purpose

The `koinon-schema` command line tool.

## Inputs

- `koinon-schema validate TARGET [--kind auto|building|assessment]`: a JSON file
  or a directory of `*.json` files.
- `koinon-schema export-schema {building,assessment} [--out FILE]`.

## Outputs

`validate` prints `OK: <path>` per valid file and `FAIL: <path>: <reason>` to
stderr otherwise; exit code 0 only if every file is valid. `export-schema`
writes sorted-key JSON Schema to stdout or the file. No numerical results are
produced, so no uncertainty applies.

## Example

```python example
from koinon_schema.cli import main

assert main(["validate", "examples/"]) == 0
```
