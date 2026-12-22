"""Docs structure: links resolve, images exist, every figure has a generating script."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
IMG = re.compile(r"!\[[^\]]*\]\(([^)\s]+)\)")
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s#]+)(?:#[^)]*)?\)")
SRC_IMG = re.compile(r'<img src="([^"]+)"')


def _local(target: str) -> bool:
    return not target.startswith(("http://", "https://", "mailto:"))


def test_relative_links_and_images_resolve() -> None:
    for page in DOCS.rglob("*.md"):
        text = page.read_text(encoding="utf-8")
        for target in IMG.findall(text) + LINK.findall(text):
            if _local(target):
                assert (page.parent / target).resolve().exists(), f"{page.name}: {target}"


def test_readme_images_exist() -> None:
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    for target in IMG.findall(text) + SRC_IMG.findall(text):
        if _local(target):
            assert (ROOT / target).exists(), target


def test_every_png_has_a_script_that_writes_it() -> None:
    scripts = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "scripts").rglob("*.py"))
    for img in (DOCS / "_static" / "img").iterdir():
        if img.suffix in {".png", ".svg"}:
            assert img.name in scripts, f"no script writes {img.name}"


def test_every_nav_page_exists_and_every_page_is_in_nav() -> None:
    nav = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
    listed = set(re.findall(r":\s+([\w/]+\.md)\s*$", nav, re.M))
    on_disk = {p.relative_to(DOCS).as_posix() for p in DOCS.rglob("*.md")}
    assert listed <= on_disk, listed - on_disk
    assert on_disk <= listed, on_disk - listed


def test_no_process_files_in_public_tree() -> None:
    banned = {
        "DECISIONS.md",
        "GATE_REPORT.md",
        "REPORT.md",
        "PROGRESS.md",
        "BLOCKERS.md",
        "AGENTS.md",
        "CLAUDE.md",
        "GEMINI.md",
        "init.sh",
    }
    present = {p.name for p in ROOT.rglob("*") if ".venv" not in p.parts and ".git" not in p.parts}
    assert not (banned & present), banned & present


def test_docs_prose_has_no_em_dashes() -> None:
    for page in list(DOCS.rglob("*.md")) + [ROOT / "README.md", ROOT / "CHANGELOG.md"]:
        assert "\u2014" not in page.read_text(encoding="utf-8"), page
