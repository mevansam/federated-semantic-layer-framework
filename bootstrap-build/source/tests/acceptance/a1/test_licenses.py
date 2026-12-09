"""Acceptance tests for Stage A1 Checkpoint 6: third-party notices and license allowlist."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest
import yaml

MODULE_PATH = Path("/workspace/source/pipelines/toolkit-image/check_licenses.py")
SPEC = importlib.util.spec_from_file_location("check_licenses", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
check_licenses = importlib.util.module_from_spec(SPEC)
sys.modules["check_licenses"] = check_licenses
SPEC.loader.exec_module(check_licenses)

LOCK_PATH = Path("/workspace/source/pipelines/toolkit-image/toolkit.lock.yaml")
NOTICES_PATH = Path("/workspace/THIRD-PARTY-NOTICES.md")


def test_third_party_notices_lists_every_component_and_license() -> None:
    lock = yaml.safe_load(LOCK_PATH.read_text(encoding="utf-8"))
    notices = NOTICES_PATH.read_text(encoding="utf-8")
    for comp in lock["components"]:
        assert comp["name"] in notices
        assert comp["license"] in notices
    assert "hermit" in notices and "LGPL-3.0-or-later" in notices


def test_disallowed_license_fails_build(tmp_path: Path) -> None:
    lock = yaml.safe_load(LOCK_PATH.read_text(encoding="utf-8"))
    lock["components"].append(
        {
            "name": "bad-pkg",
            "version": "1.0.0",
            "kind": "python",
            "license": "AGPL-3.0-only",
            "url": "https://example.org/bad-pkg",
        }
    )
    bad_lock = tmp_path / "toolkit.lock.yaml"
    bad_lock.write_text(yaml.safe_dump(lock, sort_keys=False), encoding="utf-8")

    with pytest.raises(check_licenses.LicenseCheckError, match="AGPL-3.0-only"):
        check_licenses.build_notices(bad_lock)
