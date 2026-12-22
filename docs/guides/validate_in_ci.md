# How to validate records in continuous integration

Use the command line tool as a gate on any folder of JSON records. The exit status is 0 only
when every file passes, so a failing record fails the job.

## A GitHub Actions step

```yaml
- uses: astral-sh/setup-uv@v5
- name: Validate records
  run: uvx --from koinon-schema koinon-schema validate data/records/
```

If the package is not published to an index you use, install it from a clone with
`uv sync` and run `uv run koinon-schema validate data/records/`.

## What the exit status means

```python example
import contextlib
import io
import json
import tempfile
from pathlib import Path

from koinon_schema.cli import main


def quiet(argv):
    """Run the CLI and return its status, hiding the per-file lines."""
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        return main(argv)


with tempfile.TemporaryDirectory() as tmp:
    Path(tmp, "good.json").write_text(json.dumps({"id": "SYN-1"}), encoding="utf-8")
    print("good only:", quiet(["validate", tmp]))
    Path(tmp, "bad.json").write_text(json.dumps({"id": ""}), encoding="utf-8")
    print("with a bad file:", quiet(["validate", tmp]))
    with tempfile.TemporaryDirectory() as empty:
        print("empty folder:", quiet(["validate", empty]))
```

Output:

```text
good only: 0
with a bad file: 1
empty folder: 1
```

| Situation | Exit status |
|---|---|
| Every file valid | 0 |
| At least one file invalid | 1 |
| No `*.json` files in the folder | 1 |

The command reads only `*.json` files directly inside the folder; it does not recurse.
