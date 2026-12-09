"""Acceptance tests D1-D4: documentation, changelog, tags and commit hygiene."""

from __future__ import annotations

import os
import re
import subprocess
import tomllib
from pathlib import Path

from koinon_schema.cli import main

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
BASELINE = "da6b350"  # last commit before the catch-up; earlier subjects predate the prefix rule
PREFIXES = ("feat:", "fix:", "test:", "docs:", "refactor:", "chore:", "wip:")
TRAILER = re.compile(r"co-authored-by|generated with|claude|anthropic|gemini|openai", re.I)
EXAMPLE_BLOCK = re.compile(r"```python example\n(.*?)```", re.S)


def _git(*args: str) -> str:
    out = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True)
    return out.stdout


def test_D1_every_module_has_a_docs_page() -> None:
    modules = [
        p.stem for p in (ROOT / "src" / "koinon_schema").glob("*.py") if p.stem != "__init__"
    ]
    assert modules
    missing = [m for m in modules if not (DOCS / f"{m}.md").exists()]
    assert not missing, f"modules without a docs page: {missing}"
    for name in ("index.md", "METHODS.md", "DECISIONS.md", "DEPENDENCIES.md", "NEEDS_SOURCES.md"):
        assert (DOCS / name).exists(), name


def test_D2_docs_examples_run() -> None:
    blocks = [
        (page.name, code)
        for page in sorted(DOCS.glob("*.md"))
        for code in EXAMPLE_BLOCK.findall(page.read_text(encoding="utf-8"))
    ]
    assert len(blocks) >= 4
    cwd = Path.cwd()
    os.chdir(ROOT)
    try:
        for name, code in blocks:
            exec(compile(code, name, "exec"), {})
    finally:
        os.chdir(cwd)


def test_D2_readme_quickstart_runs() -> None:
    assert "koinon-schema validate examples/" in (ROOT / "README.md").read_text(encoding="utf-8")
    cwd = Path.cwd()
    os.chdir(ROOT)
    try:
        assert main(["validate", "examples/"]) == 0
    finally:
        os.chdir(cwd)


def _version_key(tag: str) -> tuple[int, ...]:
    core, _, pre = tag.lstrip("v").partition("-alpha.")
    nums = tuple(int(x) for x in core.split("."))
    return (*nums, 0 if pre else 1, int(pre) if pre else 0)


def test_D3_changelog_covers_tags_and_version_matches() -> None:
    tags = _git("tag", "--list", "v*").split()
    assert tags, "no tags"
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    sections = set(re.findall(r"^## (\S+)", changelog, re.M))
    assert set(tags) <= sections, f"tags without a section: {set(tags) - sections}"
    latest = max(tags, key=_version_key)
    version = tomllib.loads((ROOT / "pyproject.toml").read_text("utf-8"))["project"]["version"]
    normalised = latest.lstrip("v").replace("-alpha.", "a")
    assert version == normalised, f"pyproject {version} != latest tag {latest}"


def test_D4_commit_subjects_and_trailers() -> None:
    subjects = _git("log", f"{BASELINE}..HEAD", "--format=%s").splitlines()
    bad = [s for s in subjects if not s.startswith(PREFIXES)]
    assert not bad, f"subjects without an allowed prefix: {bad}"
    all_messages = _git("log", "--format=%B%x00")
    assert not TRAILER.search(all_messages), "attribution text found in a commit message"
