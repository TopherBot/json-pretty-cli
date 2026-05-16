#!/usr/bin/env python3
"""json_pretty.py

A tiny CLI that validates and pretty‑prints JSON.

Features:
- Reads JSON from a file path argument or from STDIN.
- On syntax error, prints a concise message with line and column.
- On success, outputs the JSON with an indentation of 2 spaces.
- Returns exit code 0 on success, 1 on failure (useful for CI).
"""

import argparse
import json
import sys
from pathlib import Path

def _load_json(source: str | None) -> tuple[object | None, str | None]:
    """Load JSON from *source*.

    If *source* is ``None`` the function reads from ``sys.stdin``.
    Returns a tuple ``(data, error_msg)`` where ``data`` is the parsed
    object on success and ``error_msg`` is ``None``. On failure ``data``
    is ``None`` and ``error_msg`` contains a human‑readable description.
    """
    try:
        raw = sys.stdin.read() if source is None else Path(source).read_text(encoding="utf-8")
        # ``json.loads`` provides line/column info in the exception message.
        data = json.loads(raw)
        return data, None
    except FileNotFoundError:
        return None, f"⚠️  File not found: {source}"
    except PermissionError:
        return None, f"⚠️  Permission denied: {source}"
    except json.JSONDecodeError as exc:
        # Build a friendly error with line/column.
        return None, f"❌  JSON syntax error at line {exc.lineno}, column {exc.colno}: {exc.msg}"
    except Exception as exc:  # Catch‑all for unexpected issues.
        return None, f"❗  Unexpected error: {exc}"

def _pretty_print(data: object) -> str:
    """Return a pretty‑printed JSON string with deterministic ordering."""
    return json.dumps(data, indent=2, ensure_ascii=False, sort_keys=True)

def main() -> int:
    parser = argparse.ArgumentParser(
        prog="json_pretty",
        description="Validate and pretty‑print JSON files."
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="Path to a JSON file. Omit to read from STDIN."
    )
    args = parser.parse_args()

    data, err = _load_json(args.file)
    if err:
        print(err, file=sys.stderr)
        return 1

    print(_pretty_print(data))
    return 0

if __name__ == "__main__":
    sys.exit(main())
