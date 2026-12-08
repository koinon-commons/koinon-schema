"""CLI for koinon-schema.

Provides ``validate`` and ``export-schema`` commands. The CLI reports pass or
fail per file and computes no quantities, so it has no units, provenance tag or
uncertainty of its own.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from koinon_schema.schema_io import export_schema, load_and_validate


def main(argv: list[str] | None = None) -> int:
    """Run the koinon-schema command line.

    Parameters
    ----------
    argv : list of str or None
        Arguments, excluding the program name. ``None`` reads ``sys.argv``.

    Returns
    -------
    int
        Exit status: 0 on success, 1 if no JSON files were found or any file
        failed validation. A status code; no units, provenance tag or
        uncertainty.
    """
    parser = argparse.ArgumentParser(prog="koinon-schema", description="Koinon schema tools.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate", help="Validate JSON record file(s) or directory.")
    p_val.add_argument("target", type=Path, help="JSON file or directory of JSON files.")
    p_val.add_argument(
        "--kind",
        choices=("auto", "building", "assessment"),
        default="auto",
        help="Record type to validate against.",
    )

    p_exp = sub.add_parser("export-schema", help="Export JSON Schema to stdout or a file.")
    p_exp.add_argument("kind", choices=("building", "assessment"), help="Model schema to export.")
    p_exp.add_argument("--out", type=Path, default=None, help="Optional output file path.")

    args = parser.parse_args(argv)

    if args.command == "export-schema":
        schema = export_schema(args.kind)
        text = json.dumps(schema, indent=2, sort_keys=True) + "\n"
        if args.out is not None:
            args.out.write_text(text, encoding="utf-8")
        else:
            sys.stdout.write(text)
        return 0

    target: Path = args.target
    files = sorted(target.glob("*.json")) if target.is_dir() else [target]
    if not files:
        print(f"No JSON files found in {target}", file=sys.stderr)
        return 1

    errors = 0
    for fpath in files:
        try:
            load_and_validate(fpath, kind=args.kind)
            print(f"OK: {fpath}")
        except Exception as exc:
            errors += 1
            print(f"FAIL: {fpath}: {exc}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
