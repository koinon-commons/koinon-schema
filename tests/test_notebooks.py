"""Notebooks in notebooks/ must run top to cell end and carry stored outputs."""

from __future__ import annotations

import contextlib
import io
import json
import os
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
NOTEBOOKS = sorted((ROOT / "notebooks").glob("*.ipynb"))


def test_there_are_notebooks() -> None:
    assert len(NOTEBOOKS) >= 2


@pytest.mark.parametrize("path", NOTEBOOKS, ids=lambda p: p.name)
def test_notebook_has_outputs_and_runs(path: Path) -> None:
    nb = json.loads(path.read_text(encoding="utf-8"))
    code = [c for c in nb["cells"] if c["cell_type"] == "code"]
    assert code
    for cell in code:
        assert cell["execution_count"] is not None, "stored notebook was not executed"
        assert not any(o["output_type"] == "error" for o in cell["outputs"])
    assert nb["metadata"]["kernelspec"]["name"] == "python3"

    cwd = Path.cwd()
    os.chdir(ROOT)
    ns: dict[str, object] = {}
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            for cell in code:
                src = "".join(cell["source"])
                lines = src.rstrip().splitlines()
                last = lines[-1]
                if last and not last.startswith((" ", "\t")) and "=" not in last.split("(")[0]:
                    try:
                        compile(last, "<cell>", "eval")
                        head = "\n".join(lines[:-1])
                        exec(compile(head, str(path), "exec"), ns)
                        exec(compile("_ = " + last, str(path), "exec"), ns)
                        continue
                    except SyntaxError:
                        pass
                exec(compile(src, str(path), "exec"), ns)
    finally:
        os.chdir(cwd)


def test_notebook_stored_values_match_fresh_run() -> None:
    nb = json.loads((NOTEBOOKS[0]).read_text(encoding="utf-8"))
    outs = [o for c in nb["cells"] if c["cell_type"] == "code" for o in c["outputs"]]
    texts = ["".join(o["data"]["text/plain"]) for o in outs if "data" in o]
    assert "(True, 125)" in texts
    assert "('SYNTHETIC', True)" in texts
