# Changelog

## Unreleased

### Added
- README badges, install note and repository map.
- `CITATION.cff` and `SECURITY.md`.
- GitHub Actions workflow `ci.yml` (ruff, pyright, pytest, licence gate).
- Documentation site: `mkdocs.yml` and `docs.yml` workflow (mkdocs-material, built in CI only).

### Changed
- Nothing in behaviour.

### Fixed
- Nothing.

## v0.1.1

### Added
- NumPy-style docstrings on every public module, class and function, stating units,
  provenance tag of what is returned and what any uncertainty represents.
- Ruff `D` (pydocstyle) rules with the numpy convention, enforced on `src/`.

### Changed
- Nothing in behaviour. Gates S1 to S5, D1 to D4 and the content hash are unchanged.

### Fixed
- Nothing.

## v0.1.0

### Added
- Criteria D1 to D4 in `gates.json` (docs pages, runnable doc examples, changelog and
  tags, commit hygiene) with tests in `tests/test_docs_gate.py`.
- Documentation: `docs/index.md`, one page per module, `docs/METHODS.md`.
- This changelog and retroactive tags `v0.1.0-alpha.1`, `v0.1.0-alpha.2`, `v0.1.0`.

### Changed
- Nothing in behaviour.

### Fixed
- Nothing.

## v0.1.0-alpha.2

### Added
- `Quantity`, `Location`, `Building`, `Assessment` models with content hash.
- JSON Schema export, `validate` and `export-schema` CLI, examples, acceptance
  tests S1 to S5, the no-verdict phrase test, and `GATE_REPORT.md`.

### Changed
- Nothing.

### Fixed
- Nothing.

## v0.1.0-alpha.1

### Added
- Repository scaffold, `gates.json`, gate runner, license gate.
- `Provenance` enum, `combine` and `requires_banner`.

### Changed
- Nothing.

### Fixed
- Nothing.
