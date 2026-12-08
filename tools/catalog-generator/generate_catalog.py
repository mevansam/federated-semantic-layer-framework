#!/usr/bin/env python3
"""Generate bootstrap-build/governance/catalog/decision-catalog.yaml from docs/decisions.md."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_REGISTER = REPO_ROOT / "docs" / "decisions.md"
DEFAULT_OUTPUT = REPO_ROOT / "bootstrap-build" / "governance" / "catalog" / "decision-catalog.yaml"
DEFAULT_VALUE_TYPES = REPO_ROOT / "bootstrap-build" / "governance" / "catalog" / "decision-value-types.yaml"

VERSION_RE = re.compile(r"^\|\s*Version\s*\|\s*([^|]+?)\s*\|$", re.MULTILINE)
STAGE_HEADING_RE = re.compile(r"^\*\*Stage\s+(\d+):.*\*\*$")
TABLE_ROW_ID_RE = re.compile(r"^\|\s*\[([A-Za-z0-9-]+)\]\(#[^)]+\)\s*\|")
RECORD_HEADING_RE = re.compile(r"^####\s+([A-Za-z0-9-]+)\s+(.+?)\s*$")
FIELD_ROW_RE = re.compile(r"^\|\s*([^|]+?)\s*\|\s*(.*?)\s*\|$")
NEEDED_BY_STAGE_RE = re.compile(r"Phase\s+0,\s*Stage\s+(\d+)")


class CatalogValidationError(ValueError):
    """Raised when docs/decisions.md fails REQ-CAT-1 or REQ-CAT-2 validation."""


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        rendered = render_catalog_yaml(args.register, args.value_types)
    except CatalogValidationError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.check:
        if args.output.exists():
            current = args.output.read_text(encoding="utf-8")
            if current == rendered:
                print(f"OK: {args.output} is up to date.")
                return 0
        print(
            f"FAIL: {args.output} differs from generated catalog. "
            "Run tools/catalog-generator/generate_catalog.py to update it.",
            file=sys.stderr,
        )
        return 1

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(rendered, encoding="utf-8")
    print(f"Wrote {args.output}")
    return 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate decision-catalog.yaml from the enterprise decision register."
    )
    parser.add_argument("--register", type=Path, default=DEFAULT_REGISTER)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--value-types", type=Path, default=DEFAULT_VALUE_TYPES)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Fail if the committed output file differs from the generated catalog.",
    )
    return parser.parse_args(argv)


def render_catalog_yaml(register_path: Path, value_types_path: Path | None = None) -> str:
    catalog = build_catalog(register_path, value_types_path)
    header = (
        "# Generated from docs/decisions.md by tools/catalog-generator/generate_catalog.py.\n"
        "# Do not edit by hand.\n"
    )
    body = yaml.safe_dump(catalog, sort_keys=False, allow_unicode=True, width=100)
    return header + body


def build_catalog(register_path: Path, value_types_path: Path | None = None) -> dict[str, Any]:
    text = register_path.read_text(encoding="utf-8")
    framework_version = parse_framework_version(text)
    section4 = extract_section4(text)
    table_stages, all_table_ids = parse_section4_tables(section4)
    records = parse_section4_records(section4, load_value_types(value_types_path))
    validate_tables_and_records(records, table_stages, all_table_ids)
    return {
        "format": "decision-catalog/1",
        "framework_version": framework_version,
        "records": records,
    }


def parse_framework_version(text: str) -> str:
    match = VERSION_RE.search(text)
    if match is not None:
        return match.group(1).strip()
    raise CatalogValidationError("Could not find '| Version | ... |' in decision register.")


def extract_section4(text: str) -> str:
    marker = "## 4. Enterprise decision catalog"
    idx = text.find(marker)
    if idx != -1:
        rest = text[idx:]
        next_h2 = re.search(r"^##\s+(?!4\.)", rest[len(marker):], re.MULTILINE)
        if next_h2 is not None:
            return rest[: len(marker) + next_h2.start()]
        return rest
    raise CatalogValidationError(f"Section '{marker}' not found in decision register.")


def parse_section4_tables(section4: str) -> tuple[dict[str, int], set[str]]:
    table_stages: dict[str, int] = {}
    all_table_ids: set[str] = set()
    in_phase0 = False
    current_stage: int | None = None

    for line in section4.splitlines():
        stripped = line.strip()
        if stripped.startswith("### 4.1"):
            in_phase0 = True
            current_stage = None
            continue
        if stripped.startswith("### 4."):
            in_phase0 = False
            current_stage = None
            continue
        if in_phase0:
            stage_match = STAGE_HEADING_RE.match(stripped)
            if stage_match is not None:
                current_stage = int(stage_match.group(1))
                continue
        row_match = TABLE_ROW_ID_RE.match(stripped)
        if row_match is not None:
            record_id = row_match.group(1)
            all_table_ids.add(record_id)
            if in_phase0 and current_stage is not None:
                if record_id in table_stages:
                    raise CatalogValidationError(
                        f"Record {record_id} appears more than once in Section 4.1 stage tables."
                    )
                table_stages[record_id] = current_stage

    return table_stages, all_table_ids


def parse_section4_records(
    section4: str, value_types: dict[str, dict[str, Any]]
) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    lines = section4.splitlines()
    idx = 0
    while idx < len(lines):
        heading = RECORD_HEADING_RE.match(lines[idx].strip())
        if heading is not None:
            record_id = heading.group(1)
            title = heading.group(2)
            idx += 1
            fields: dict[str, str] = {}
            while idx < len(lines) and not lines[idx].startswith("#"):
                row = FIELD_ROW_RE.match(lines[idx].strip())
                if row is not None:
                    key = row.group(1).strip()
                    val = row.group(2).strip()
                    if key not in ("Field", "---") and not key.startswith("---"):
                        fields[key] = val
                idx += 1
            records.append(build_record(record_id, title, fields, value_types))
        else:
            idx += 1
    return records


def build_record(
    record_id: str,
    title: str,
    fields: dict[str, str],
    value_types: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    phase = parse_phase(record_id, fields.get("Phase", ""))
    stage = parse_stage(record_id, phase, fields.get("Needed by", ""))
    criticality = fields.get("Criticality", "")
    owner = fields.get("Owner", "")
    guidance = fields.get("Guidance", "") or fields.get("Question", "")
    fs_outcome_raw = fields.get("FS pack outcome", "").strip()
    fs_outcome = fs_outcome_raw if fs_outcome_raw else None

    if not criticality or not owner:
        raise CatalogValidationError(
            f"Record {record_id} is missing required field(s) (Criticality or Owner)."
        )

    vt_entry = value_types.get(record_id, {})
    value_type = vt_entry.get("value_type", "free-text")
    allowed_values = vt_entry.get("allowed_values", [])

    return {
        "id": record_id,
        "title": title,
        "phase": phase,
        "stage": stage,
        "criticality": criticality,
        "owner": owner,
        "guidance": guidance,
        "pack_outcomes": {"financial-services": fs_outcome},
        "value_type": value_type,
        "allowed_values": allowed_values,
    }


def parse_phase(record_id: str, raw_phase: str) -> int | str:
    cleaned = raw_phase.strip()
    if cleaned == "0":
        return 0
    if cleaned == "1":
        return 1
    if cleaned in ("2 or later", "2+"):
        return "2+"
    raise CatalogValidationError(f"Record {record_id} has unrecognized Phase: '{raw_phase}'.")


def parse_stage(record_id: str, phase: int | str, needed_by: str) -> int | None:
    if phase == 0:
        match = NEEDED_BY_STAGE_RE.search(needed_by)
        if match is not None:
            return int(match.group(1))
        raise CatalogValidationError(
            f"Phase 0 record {record_id} has no stage in 'Needed by': '{needed_by}'."
        )
    return None


def validate_tables_and_records(
    records: list[dict[str, Any]],
    table_stages: dict[str, int],
    all_table_ids: set[str],
) -> None:
    record_ids = {r["id"] for r in records}

    missing_from_tables = record_ids - all_table_ids
    if missing_from_tables:
        raise CatalogValidationError(
            f"REQ-CAT-2: record(s) in no table: {sorted(missing_from_tables)}"
        )

    missing_from_records = all_table_ids - record_ids
    if missing_from_records:
        raise CatalogValidationError(
            f"REQ-CAT-2: table entry(ies) with no record section: {sorted(missing_from_records)}"
        )

    for record in records:
        record_id = record["id"]
        if record["phase"] == 0:
            if record_id not in table_stages:
                raise CatalogValidationError(
                    f"REQ-CAT-2: Phase 0 record {record_id} is not in any Section 4.1 stage table."
                )
            if table_stages[record_id] != record["stage"]:
                raise CatalogValidationError(
                    f"REQ-CAT-2: record {record_id} is in Section 4.1 Stage {table_stages[record_id]} "
                    f"table, but its 'Needed by' field says Stage {record['stage']}."
                )
        elif record_id in table_stages:
            raise CatalogValidationError(
                f"REQ-CAT-2: non-Phase-0 record {record_id} appears in Section 4.1 Stage "
                f"{table_stages[record_id]} table."
            )


def load_value_types(path: Path | None) -> dict[str, dict[str, Any]]:
    if path is not None and path.exists():
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            return data.get("records", {}) or {}
    return {}


if __name__ == "__main__":
    raise SystemExit(main())
