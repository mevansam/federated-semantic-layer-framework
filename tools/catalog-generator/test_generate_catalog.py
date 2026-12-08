"""Tests for tools/catalog-generator/generate_catalog.py."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest
import yaml

MODULE_PATH = Path(__file__).parent / "generate_catalog.py"
SPEC = importlib.util.spec_from_file_location("generate_catalog", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
generate_catalog = importlib.util.module_from_spec(SPEC)
sys.modules["generate_catalog"] = generate_catalog
SPEC.loader.exec_module(generate_catalog)

REPO_ROOT = Path(__file__).resolve().parents[2]
REGISTER_PATH = REPO_ROOT / "docs" / "decisions.md"
CATALOG_PATH = REPO_ROOT / "bootstrap-build" / "governance" / "catalog" / "decision-catalog.yaml"


def test_catalog_entries_count_and_known_record() -> None:
    catalog = generate_catalog.build_catalog(REGISTER_PATH)
    assert catalog["format"] == "decision-catalog/1"
    assert catalog["framework_version"] == "4.2"

    records = catalog["records"]
    assert len(records) == 58

    phase0 = [r for r in records if r["phase"] == 0]
    phase1 = [r for r in records if r["phase"] == 1]
    phase2 = [r for r in records if r["phase"] == "2+"]
    assert len(phase0) == 21
    assert len(phase1) == 35
    assert len(phase2) == 2

    by_id = {r["id"]: r for r in records}
    ph10 = by_id["PH-10"]
    assert ph10["title"] == "Instance IRI policy"
    assert ph10["phase"] == 0
    assert ph10["stage"] == 3
    assert ph10["criticality"] == "High"
    assert ph10["owner"] == "Standards governance team, with data providers"
    assert ph10["value_type"] == "free-text"
    assert ph10["allowed_values"] == []

    q29 = by_id["Q29"]
    assert q29["phase"] == 0
    assert q29["stage"] == 0
    assert q29["criticality"] == "Critical"
    assert q29["pack_outcomes"]["financial-services"] == "financial-services"

    committed = yaml.safe_load(CATALOG_PATH.read_text(encoding="utf-8"))
    assert committed == catalog


def test_stage_table_and_needed_by_disagree_fails(tmp_path: Path) -> None:
    text = REGISTER_PATH.read_text(encoding="utf-8")
    target = "#### PH-10 Instance IRI policy"
    idx = text.index(target)
    before = text[:idx]
    after = text[idx:].replace("| Needed by | Phase 0, Stage 3 |", "| Needed by | Phase 0, Stage 4 |", 1)
    bad_register = tmp_path / "decisions.md"
    bad_register.write_text(before + after, encoding="utf-8")

    with pytest.raises(generate_catalog.CatalogValidationError, match="REQ-CAT-2"):
        generate_catalog.build_catalog(bad_register)


def test_record_missing_from_table_disagree_fails(tmp_path: Path) -> None:
    text = REGISTER_PATH.read_text(encoding="utf-8")
    bad_text = text.replace(
        "| [Q24](#q24-first-domain) | First domain | High | Council; domain owners |  |\n",
        "",
        1,
    )
    bad_register = tmp_path / "decisions.md"
    bad_register.write_text(bad_text, encoding="utf-8")

    with pytest.raises(generate_catalog.CatalogValidationError, match="REQ-CAT-2"):
        generate_catalog.build_catalog(bad_register)
