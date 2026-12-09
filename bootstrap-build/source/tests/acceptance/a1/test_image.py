"""Acceptance tests for Stage A1 Checkpoint 2: toolkit image components and lock file (REQ-CTL-4)."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import yaml

LOCK_FILE = Path("/workspace/source/pipelines/toolkit-image/toolkit.lock.yaml")


def test_toolkit_image_contains_all_table_25_2_components() -> None:
    """Verify every Table 25-2 component is installed in the toolkit image and pinned in toolkit.lock.yaml."""
    assert sys.version_info[:2] == (3, 12)
    java = subprocess.run(["java", "-version"], capture_output=True, text=True, check=True)
    assert "17." in (java.stderr + java.stdout)

    robot = subprocess.run(["robot", "--version"], capture_output=True, text=True, check=True)
    assert "1.9.7" in (robot.stdout + robot.stderr)

    protoc = subprocess.run(["protoc", "--version"], capture_output=True, text=True, check=True)
    assert "libprotoc" in (protoc.stdout + protoc.stderr)

    assert Path("/opt/toolkit/lib/robot.jar").is_file()
    assert Path("/opt/toolkit/lib/feel-engine-1.18.1.jar").is_file()
    assert Path("/opt/toolkit/lib/camunda-engine-dmn-7.22.0.jar").is_file()

    import morph_kgc  # noqa: F401
    import owlrl  # noqa: F401
    import pyoxigraph  # noqa: F401
    import pyshacl  # noqa: F401
    import rdflib  # noqa: F401
    import tree_sitter_java  # noqa: F401
    import tree_sitter_javascript  # noqa: F401
    import tree_sitter_typescript  # noqa: F401

    lock = yaml.safe_load(LOCK_FILE.read_text(encoding="utf-8"))
    assert lock["format"] == "toolkit-lock/1"
    assert "@sha256:" in lock["base_image"]
    names = {c["name"] for c in lock["components"]}
    for required in (
        "rdflib",
        "pyshacl",
        "owlrl",
        "pyoxigraph",
        "morph-kgc",
        "protobuf-compiler",
        "tree-sitter-java",
        "tree-sitter-javascript",
        "tree-sitter-typescript",
        "robot",
        "elk",
        "hermit",
        "feel-scala",
        "camunda-engine-dmn",
    ):
        assert required in names, f"Missing component in toolkit.lock.yaml: {required}"
