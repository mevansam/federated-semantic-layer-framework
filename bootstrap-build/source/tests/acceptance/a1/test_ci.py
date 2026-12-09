"""Acceptance tests for Stage A1 Checkpoint 7: CI workflows and REQ-DIST-5 state detection."""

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


def test_ci_workflows_exist_and_are_valid_yaml() -> None:
    """Verify PR, integration, and release workflows exist and are valid YAML."""
    for name in ("pr.yml", "integration.yml", "release.yml"):
        wf = ROOT / ".github" / "workflows" / name
        assert wf.is_file(), f"Missing workflow: {name}"
        data = yaml.safe_load(wf.read_text(encoding="utf-8"))
        assert isinstance(data, dict) and "jobs" in data


def test_ci_req_dist_5_uninitialized_then_initialized(tmp_path: Path) -> None:
    """Acceptance condition: without template.lock CI runs only selftest; after init CI runs full pipeline including P-20 (REQ-DIST-5, REQ-CFG-5)."""
    repo = _copy_template(tmp_path)
    assert not (repo / "governance" / "template.lock").exists()

    before = subprocess.run(
        ["bash", str(repo / "scripts" / "ci-run"), str(repo)],
        capture_output=True,
        text=True,
        check=True,
    )
    assert not (repo / "governance" / "template.lock").exists()
    assert "onto-gov init" in before.stdout

    subprocess.run(
        ["onto-gov", "--repo", str(repo), "init", "--pack", "none"],
        capture_output=True,
        text=True,
        check=True,
    )
    after = subprocess.run(
        ["bash", str(repo / "scripts" / "ci-run"), str(repo)],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "P-20" in after.stdout and "undecided" in after.stdout.lower()
    assert "Full pipeline passed." in after.stdout
