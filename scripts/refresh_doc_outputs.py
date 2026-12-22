"""Run every ``python example`` block in docs/ and rewrite the ``Output:`` block that follows it.

A block is executed only when an ``Output:`` block with a ``text`` fence follows it directly.
Run ``uv run python scripts/refresh_doc_outputs.py``; ``tests/test_docs_outputs.py`` checks that
the committed outputs match what the code prints.
"""

from __future__ import annotations

import contextlib
import io
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
PATTERN = re.compile(
    r"(```python example\n)(?P<code>.*?)(```\n\nOutput:\n\n```text\n)(?P<out>.*?)(```)", re.S
)


def run(code: str, name: str) -> str:
    """Execute ``code`` from the repository root and return what it prints."""
    buf = io.StringIO()
    cwd = Path.cwd()
    os.chdir(ROOT)
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(code, name, "exec"), {"__name__": "__docs__"})
    finally:
        os.chdir(cwd)
    return buf.getvalue()


def main() -> int:
    """Rewrite outputs in place; report how many blocks were executed."""
    count = 0
    for page in sorted(DOCS.rglob("*.md")):
        text = page.read_text(encoding="utf-8")

        def repl(m: re.Match[str], page: Path = page) -> str:
            nonlocal count
            count += 1
            out = run(m.group("code"), str(page))
            return m.group(1) + m.group("code") + m.group(3) + out + m.group(5)

        new = PATTERN.sub(repl, text)
        if new != text:
            page.write_text(new, encoding="utf-8")
    sys.stdout.write(f"executed {count} blocks with outputs\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
