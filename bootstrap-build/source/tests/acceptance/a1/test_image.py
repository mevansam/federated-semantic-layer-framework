"""Acceptance tests for Stage A1 Checkpoint 2: toolkit image and lock file."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import yaml

LOCK_FILE = Path("/workspace/source/pipelines/toolkit-image/toolkit.lock.yaml")


def test_toolkit_image_runtime_and_lock() -> None:
    assert sys.version_info[:2] == (3, 12)
    java = subprocess.run(["java", "-version"], capture_output=True, text=True, check=True)
    assert "17." in (java.stderr + java.stdout)

    import pyshacl  # noqa: F401
    import rdflib  # noqa: F401
    import owlrl  # noqa: F401
    import pyoxigraph  # noqa: F401

    lock = yaml.safe_load(LOCK_FILE.read_text(encoding="utf-8"))
    assert lock["format"] == "toolkit-lock/1"
    names = {c["name"] for c in lock["components"]}
    for required in ("rdflib", "pyshacl", "owlrl", "pyoxigraph", "robot", "elk", "hermit", "feel-scala", "dmn-scala"):
        assert required in names, f"Missing component in toolkit.lock.yaml: {required}"
