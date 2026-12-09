"""Acceptance tests for Stage A1 Checkpoint 4: onto-gov decisions, phase gates, and config."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import yaml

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
    """Acceptance condition: onto-gov phase check 0 fails closed on an empty decision file, Critical first (REQ-GATE-1)."""
    repo = _copy_template(tmp_path)
    catalog = yaml.safe_load((repo / "governance" / "catalog" / "decision-catalog.yaml").read_text(encoding="utf-8"))
    expected_p0 = [r for r in catalog["records"] if r["phase"] == 0]
    expected_crit = [r for r in expected_p0 if r["criticality"] == "Critical"]

    res = subprocess.run(
        ["onto-gov", "--repo", str(repo), "phase", "check", "0"],
        capture_output=True,
        text=True,
    )
    assert res.returncode != 0
    lines = [ln for ln in res.stderr.splitlines() if ln.strip().startswith("- [")]
    assert len(lines) == len(expected_p0)
    assert all("[Critical]" in ln for ln in lines[: len(expected_crit)])
    assert all("[High]" in ln for ln in lines[len(expected_crit) :])
    assert (repo / "governance" / "work-items" / f"WI-DECISION-{expected_crit[0]['id']}.yaml").is_file()


def test_decisions_check_validates_ph01_iri_from_overlay(tmp_path: Path) -> None:
    """Acceptance condition: onto-gov decisions check validates PH-01 against decision-value-types.yaml (REQ-CAT-3, REQ-GATE-2)."""
    repo = _copy_template(tmp_path)
    odr = repo / "governance" / "odr" / "ODR-0001.md"
    odr.write_text("# ODR-0001\n", encoding="utf-8")
    (repo / "governance" / "decisions.yaml").write_text(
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
                        "outcome": "not-an-iri",
                        "decided_on": "2026-12-08",
                        "source": "enterprise",
                        "odr": "governance/odr/ODR-0001.md",
                    }
                ],
            },
            sort_keys=False,
        ),
        encoding="utf-8",
    )
    res = subprocess.run(
        ["onto-gov", "--repo", str(repo), "decisions", "check"],
        capture_output=True,
        text=True,
    )
    assert res.returncode != 0
    assert "PH-01" in res.stderr


def test_config_build_refuses_outcome_without_odr(tmp_path: Path) -> None:
    """Acceptance condition: onto-gov config build refuses an outcome without an ODR."""
    repo = _copy_template(tmp_path)
    (repo / "governance" / "decisions.yaml").write_text(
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
    """Acceptance condition: with no decision file, a step that needs P-20 runs and reports undecided (REQ-CFG-5)."""
    repo = _copy_template(tmp_path)
    res = subprocess.run(
        ["onto-gov", "--repo", str(repo), "param", "check", "P-20"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "undecided" in res.stdout.lower()


def test_undecided_parameter_exits_2_and_opens_work_item_req_cfg_4(tmp_path: Path) -> None:
    """Acceptance condition: a tool that needs an undecided value stops with exit code 2 (REQ-CFG-4)."""
    repo = _copy_template(tmp_path)
    res = subprocess.run(
        ["onto-gov", "--repo", str(repo), "param", "check", "P-01"],
        capture_output=True,
        text=True,
    )
    assert res.returncode == 2
    assert (repo / "governance" / "work-items" / "WI-PARAM-P-01.yaml").is_file()
