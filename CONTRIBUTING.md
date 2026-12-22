# Contributing to Koinon Commons

1. Keep changes small and focused on one logical unit.
2. All code is licensed under Apache-2.0. Dependencies must use permissive licenses (MIT, BSD, Apache-2.0, ISC, PSF, MPL-2.0).
3. Never commit personal data, secrets, or safety verdicts.
4. Every quantity must carry a provenance tag and uncertainty where applicable.
5. Run `uv run python scripts/gate.py` before opening a pull request.
6. Docs examples print their own output: edit the code, then run `uv run python scripts/refresh_doc_outputs.py` and `uv run python scripts/gen_api_reference.py`. Build the site with `uvx --with mkdocs-material mkdocs build --strict`.
