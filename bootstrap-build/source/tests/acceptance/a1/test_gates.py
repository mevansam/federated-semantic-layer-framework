"""Acceptance tests for Stage A1 Checkpoint 4: onto-gov decisions, phase gates, and config."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

from registry.config_reader import read_parameter

ROOT = Path("/workspace")


def _copy_template(tmp_path: Path) -> Path:
    dest = tmp_path / "repo"
    shutil.copytree(
        ROOT,
        dest,
        ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache"),
    )
    return dest


def test_phase_check_0_fails_closed_critical_first(tmp_path: Path) -> None:
    repo = _copy_template(tmp_path)
    res = subprocess.run(
        ["onto-gov", "--repo", str(repo), "phase", "check", "0"],
        capture_output=True,
        text=True,
    )
    assert res.returncode != 0
    lines = [ln for ln in res.stderr.splitlines() if ln.strip().startswith("- [")]
    assert len(lines) == 21
    # First 4 records must be Critical (REQ-GATE-1)
    assert all("[Critical]" in ln for ln in lines[:4])
    assert all("[High]" in ln for ln in lines[4:])


def test_config_build_refuses_outcome_without_odr(tmp_path: Path) -> None:
    repo = _copy_template(tmp_path)
    dec_path = repo / "governance" / "decisions.yaml"
    dec_path.write_text(
        yaml.safe_dump(
            {
                "framework_version": "4.2",
                "template_version": "0.1.0-dev",
                "pack": "none",
                "pack_version": "none",
                "decisions": [
                    {
                        "id": "PH-01",
                        "status": "decided",
                        "outcome": "https://example.org/",
                        "decided_on": "2026-12-08",
                        "decided_by": "owner",
                        "source": "enterprise",
                        "odr": "",
                    }
                ],
            },
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    res = subprocess.run(
        ["onto-gov", "--repo", str(repo), "config", "build"],
        capture_output=True,
        text=True,
    )
    assert res.returncode != 0
    assert "ODR" in res.stderr


def test_p20_undecided_runs_without_time_limit_req_cfg_5(tmp_path: Path) -> None:
    repo = _copy_template(tmp_path)
    value, warning = read_parameter(repo, "P-20")
    assert value is None
    assert warning is not None and "undecided" in warning.lower()


def test_undecided_parameter_exits_2_and_does_not_block_other_steps_req_cfg_4(tmp_path: Path) -> None:
    repo = _copy_template(tmp_path)
    # P-20 succeeds even though PH-01 is undecided
    val, _ = read_parameter(repo, "P-20")
    assert val is None

    # Reading an undecided non-P-20 parameter exits with code 2
    with pytest.raises(SystemExit) as exc:
        read_parameter(repo, "P-01")
    assert exc.value.code == 2
