"""Executed outputs in the docs must match what the code prints, and generated pages be current."""

from __future__ import annotations

import importlib.util
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parent.parent


def _load(name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_every_output_block_matches_the_code() -> None:
    refresh = _load("refresh_doc_outputs")
    checked = 0
    for page in sorted((ROOT / "docs").rglob("*.md")):
        text = page.read_text(encoding="utf-8")
        for m in refresh.PATTERN.finditer(text):
            actual = refresh.run(m.group("code"), str(page))
            assert actual == m.group("out"), f"output mismatch in {page.name}"
            checked += 1
    assert checked >= 25


def test_every_tutorial_and_guide_has_executed_examples() -> None:
    for sub in ("tutorials", "guides"):
        for page in (ROOT / "docs" / sub).glob("*.md"):
            assert "```python example" in page.read_text(encoding="utf-8") or page.stem == "index"


def test_api_reference_is_current() -> None:
    gen = _load("gen_api_reference")
    assert (ROOT / "docs" / "api_reference.md").read_text(encoding="utf-8") == gen.build()


def test_api_reference_covers_every_public_name_and_method() -> None:
    import koinon_schema

    text = (ROOT / "docs" / "api_reference.md").read_text(encoding="utf-8")
    for name in koinon_schema.__all__:
        assert f"## `{name}`" in text, name
    assert "## `main`" in text
    assert "### `Assessment.compute_hash`" in text


def test_every_public_object_has_a_docstring() -> None:
    import inspect

    import koinon_schema

    for name in koinon_schema.__all__:
        obj = getattr(koinon_schema, name)
        assert inspect.getdoc(obj), name
