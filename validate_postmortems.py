#!/usr/bin/env python3
"""Validate blameless postmortem Markdown files for required sections."""
from __future__ import annotations

import argparse
import pathlib
import re
import sys

REQUIRED_HEADINGS = (
    "Summary",
    "Timeline",
    "Root cause",
    "Action items",
)

METADATA_FIELDS = (
    "Date:",
    "Severity:",
    "Duration:",
    "Affected services:",
)


def validate_file(path: pathlib.Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    if not text.lstrip().startswith("# Incident Postmortem:"):
        errors.append("missing '# Incident Postmortem:' title heading")
    headings = re.findall(r"^##\s+(.+)$", text, flags=re.MULTILINE)
    for req in REQUIRED_HEADINGS:
        if not any(h.lower().startswith(req.lower()) for h in headings):
            errors.append(f"missing section '## {req}'")
    for field in METADATA_FIELDS:
        if field not in text:
            errors.append(f"missing metadata field '{field}'")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate postmortem markdown structure")
    parser.add_argument("files", nargs="+", help="Markdown files to check")
    args = parser.parse_args(argv)

    failed = 0
    for raw in args.files:
        p = pathlib.Path(raw)
        if not p.is_file():
            print(f"FAIL: {p}: file not found")
            failed += 1
            continue
        errs = validate_file(p)
        if errs:
            failed += 1
            for e in errs:
                print(f"FAIL: {p}: {e}")
        else:
            print(f"PASS: {p}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
