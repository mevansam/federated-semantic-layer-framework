"""Governance parameter reader implementing REQ-CFG-3, REQ-CFG-4, and REQ-CFG-5."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Any

import yaml


def read_parameter(repo: Path, param_id: str) -> tuple[Any | None, str | None]:
    """Read a single governance parameter on demand.

    - For P-20 when undecided: returns (None, warning message) without stopping (REQ-CFG-5).
    - For any other undecided parameter: exits with code 2 (REQ-CFG-3, REQ-CFG-4).
    """
    cfg_path = repo / "governance" / "config" / "governance-parameters.yaml"
    params: dict[str, Any] = {}
    if cfg_path.is_file():
        data = yaml.safe_load(cfg_path.read_text(encoding="utf-8")) or {}
        if data.get("format") != "governance-parameters/1":
            print("ERROR: unknown governance-parameters format.", file=sys.stderr)
            raise SystemExit(2)
        params = data.get("parameters", {}) or {}

    entry = params.get(param_id)
    if entry is not None and entry.get("value") is not None:
        return entry["value"], None

    if param_id == "P-20":
        return None, "P-20 (test time budgets) is undecided; running without a tool-level time limit."

    print(
        f"ERROR: required parameter {param_id} is undecided. "
        "Record an outcome with an ODR in governance/decisions.yaml and run 'onto-gov config build'.",
        file=sys.stderr,
    )
    raise SystemExit(2)
