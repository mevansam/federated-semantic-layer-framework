"""Governance parameter reader implementing REQ-CFG-3, REQ-CFG-4, and REQ-CFG-5."""

from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path
from typing import Any

import yaml


def read_parameter(repo: Path, param_id: str) -> tuple[Any | None, str | None]:
    """Read a single governance parameter on demand.

    - For P-20 when undecided: returns (None, warning message) without stopping (REQ-CFG-5).
    - For any other undecided parameter: opens a work item and exits with code 2 (REQ-CFG-3, REQ-CFG-4).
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

    open_parameter_work_item(repo, param_id)
    print(
        f"ERROR: required parameter {param_id} is undecided. "
        "Opened work item in governance/work-items/. "
        "Record an outcome with an ODR in governance/decisions.yaml and run 'onto-gov config build'.",
        file=sys.stderr,
    )
    raise SystemExit(2)


def open_parameter_work_item(repo: Path, param_id: str) -> Path:
    wi_dir = repo / "governance" / "work-items"
    wi_dir.mkdir(parents=True, exist_ok=True)
    wi_path = wi_dir / f"WI-PARAM-{param_id}.yaml"
    wi_data = {
        "format": "work-item/1",
        "id": f"WI-PARAM-{param_id}",
        "kind": "parameter-decision",
        "parameter": param_id,
        "status": "open",
        "opened_on": dt.date.today().isoformat(),
    }
    wi_path.write_text(yaml.safe_dump(wi_data, sort_keys=False), encoding="utf-8")
    return wi_path
