# Decisions

- Used `pydantic` v2 `BaseModel` for `Quantity`, `Building`, and `Assessment` to get strict validation and JSON Schema export without custom boilerplate.
- Used `jsonschema` as a dev dependency so S5 validates exported schemas with an independent library.
- Catch-up (spec section 2B): this repo passed its gate before criteria D1 to D4 existed. By one-time exception to hard rule 10, D1 to D4 were appended to `gates.json`; no existing criterion was edited. `scripts/gate.py` already runs `pytest -k <id>` for every criterion in `gates.json`, so it needed no change and was not edited.
- D4 checks commit subjects only for commits after `cf165ae` (the last commit before catch-up), because earlier subjects predate the prefix rule and history is not rewritten. The attribution-trailer check covers all commits.
- Alpha tags were placed retroactively: `v0.1.0-alpha.1` on `e6f3718` (scaffold, gate runner, provenance) and `v0.1.0-alpha.2` on `74f5cfe` (models, schema export, CLI). `v0.1.0` goes on the final catch-up commit; `pyproject.toml` already read 0.1.0.
- Ruff docstring rules and full NumPy-style docstrings (spec 2B.9) are not part of this catch-up unit; existing docstrings are unchanged.
