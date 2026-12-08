"""Acceptance tests for Stage A1 Checkpoint 3: onto-gov init, rebase, selftest."""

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


def test_init_pack_none_creates_valid_repo(tmp_path: Path) -> None:
    repo = _copy_template(tmp_path)
    res = subprocess.run(
        ["onto-gov", "--repo", str(repo), "init", "--pack", "none"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "pack=none" in res.stdout
    assert (repo / "governance" / "template.lock").is_file()
    assert (repo / "governance" / "decisions.yaml").is_file()


def test_init_base_and_rebase_before_and_after_stage1_gate(tmp_path: Path) -> None:
    repo = _copy_template(tmp_path)
    sample = repo / "fixtures" / "reference" / "sample-iri.ttl"
    sample.write_text("@prefix ex: <{base}ref/> .\n", encoding="utf-8")

    subprocess.run(
        ["onto-gov", "--repo", str(repo), "init", "--pack", "none", "--base", "https://example.org/"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "https://example.org/ref/" in sample.read_text(encoding="utf-8")

    # Rebase succeeds before Stage 1 gate passes
    subprocess.run(
        ["onto-gov", "--repo", str(repo), "rebase", "--to", "https://rebased.example/"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "https://rebased.example/ref/" in sample.read_text(encoding="utf-8")

    # Populate all Phase 0 Stage 0 & 1 decisions so Stage 1 gate passes
    catalog = yaml.safe_load((repo / "governance" / "catalog" / "decision-catalog.yaml").read_text(encoding="utf-8"))
    odr_path = repo / "governance" / "odr" / "ODR-9999.md"
    odr_path.write_text("# ODR-9999\n", encoding="utf-8")
    dec_path = repo / "governance" / "decisions.yaml"
    dec_data = yaml.safe_load(dec_path.read_text(encoding="utf-8"))
    dec_data["decisions"] = [
        {
            "id": r["id"],
            "status": "decided",
            "outcome": "https://rebased.example/" if r["id"] == "PH-01" else "decided-value",
            "decided_on": "2026-12-08",
            "decided_by": "owner",
            "source": "enterprise",
            "odr": "governance/odr/ODR-9999.md",
        }
        for r in catalog["records"]
        if r["phase"] == 0 and r["stage"] in (0, 1)
    ]
    dec_path.write_text(yaml.safe_dump(dec_data, sort_keys=False), encoding="utf-8")

    # Rebase must now refuse (REQ-UPG-9)
    refused = subprocess.run(
        ["onto-gov", "--repo", str(repo), "rebase", "--to", "https://late.example/"],
        capture_output=True,
        text=True,
    )
    assert refused.returncode != 0
    assert "Stage 1 gate" in refused.stderr


def test_selftest_does_not_modify_repo_and_names_next_step(tmp_path: Path) -> None:
    repo = _copy_template(tmp_path)
    assert not (repo / "governance" / "template.lock").exists()
    res = subprocess.run(
        ["onto-gov", "--repo", str(repo), "selftest"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert not (repo / "governance" / "template.lock").exists()
    assert "onto-gov init" in res.stdout
