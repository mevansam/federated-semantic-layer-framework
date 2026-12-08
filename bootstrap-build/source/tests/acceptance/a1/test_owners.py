"""Acceptance tests for Stage A1 Checkpoint 5: file-based registry and owners."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

ROOT = Path("/workspace")


def test_owners_check_runs_offline_and_detects_codeowners_drift(tmp_path: Path) -> None:
    repo = tmp_path / "repo"
    shutil.copytree(
        ROOT,
        repo,
        ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache"),
    )
    res = subprocess.run(
        ["onto-gov", "--repo", str(repo), "owners", "check"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "OK:" in res.stdout

    # Drift in CODEOWNERS must fail owners check (REQ-OWN-2)
    (repo / ".github" / "CODEOWNERS").write_text("# drifted\n", encoding="utf-8")
    drifted = subprocess.run(
        ["onto-gov", "--repo", str(repo), "owners", "check"],
        capture_output=True,
        text=True,
    )
    assert drifted.returncode != 0
    assert "CODEOWNERS" in drifted.stderr

    # Rebuilding fixes it
    subprocess.run(
        ["onto-gov", "--repo", str(repo), "owners", "build"],
        capture_output=True,
        text=True,
        check=True,
    )
    subprocess.run(
        ["onto-gov", "--repo", str(repo), "owners", "check"],
        capture_output=True,
        text=True,
        check=True,
    )
