"""Acceptance tests for Stage A1 Checkpoint 1: enterprise repository layout."""

from __future__ import annotations

from pathlib import Path

ROOT = Path("/workspace")

REQUIRED_TOP_DIRS = [
    "ci",
    "docs",
    "extensions",
    "fixtures",
    "governance",
    "inbox",
    "registries",
    "semantic-model",
    "source",
    "vendor",
]


def test_enterprise_repository_layout_exists() -> None:
    for folder in REQUIRED_TOP_DIRS:
        path = ROOT / folder
        assert path.is_dir(), f"Missing top-level directory: {folder}"
        assert (path / "README.md").is_file(), f"Missing README.md in {folder}"
    assert (ROOT / ".github" / "workflows").is_dir()
    assert (ROOT / "governance" / "catalog" / "decision-catalog.yaml").is_file()
