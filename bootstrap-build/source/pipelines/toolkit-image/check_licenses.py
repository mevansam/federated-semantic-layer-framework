#!/usr/bin/env python3
"""Generate THIRD-PARTY-NOTICES.md and verify licenses against the allowlist (REQ-LIC-2)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import yaml

TEMPLATE_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_LOCK = TEMPLATE_ROOT / "source" / "pipelines" / "toolkit-image" / "toolkit.lock.yaml"
DEFAULT_OUTPUT = TEMPLATE_ROOT / "THIRD-PARTY-NOTICES.md"


class LicenseCheckError(ValueError):
    """Raised when a component license violates REQ-LIC-2."""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check toolkit licenses and generate notices.")
    parser.add_argument("--lock", type=Path, default=DEFAULT_LOCK)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--check", action="store_true", help="Fail if output differs.")
    args = parser.parse_args(argv)

    try:
        rendered = build_notices(args.lock)
    except LicenseCheckError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1

    if args.check:
        if args.output.is_file() and args.output.read_text(encoding="utf-8") == rendered:
            print(f"OK: {args.output} is up to date and all licenses are allowed.")
            return 0
        print(f"FAIL: {args.output} is missing or out of date.", file=sys.stderr)
        return 1

    args.output.write_text(rendered, encoding="utf-8")
    print(f"Wrote {args.output}")
    return 0


def build_notices(lock_path: Path) -> str:
    data = yaml.safe_load(lock_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("format") != "toolkit-lock/1":
        raise LicenseCheckError("Unknown toolkit.lock.yaml format.")

    allowlist = set(data.get("license_allowlist", []))
    components: list[dict[str, Any]] = data.get("components", [])
    validate_licenses(components, allowlist)

    lines = [
        "# Third-Party Notices",
        "",
        "Generated from `source/pipelines/toolkit-image/toolkit.lock.yaml` (REQ-LIC-2). Do not edit by hand.",
        "",
        "| Component | Version | Kind | License | Source / URL |",
        "|---|---|---|---|---|",
    ]
    for comp in components:
        link = comp.get("source_url") or comp.get("url") or ""
        lines.append(
            f"| {comp['name']} | {comp['version']} | {comp['kind']} | {comp['license']} | {link} |"
        )
    lines.append("")
    return "\n".join(lines)


def validate_licenses(components: list[dict[str, Any]], allowlist: set[str]) -> None:
    for comp in components:
        lic = comp.get("license", "")
        exempt = bool(comp.get("allowlist_exempt", False))
        if not exempt and lic not in allowlist:
            raise LicenseCheckError(
                f"Component '{comp.get('name')}' has disallowed license '{lic}'."
            )
        if lic.startswith("LGPL") and not comp.get("source_url"):
            raise LicenseCheckError(
                f"LGPL component '{comp.get('name')}' must specify source_url (REQ-LIC-2)."
            )


if __name__ == "__main__":
    raise SystemExit(main())
