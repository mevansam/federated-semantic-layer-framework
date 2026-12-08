"""Tests for tools/ci/check_signoff.py."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

MODULE_PATH = Path(__file__).parent / "check_signoff.py"
SPEC = importlib.util.spec_from_file_location("check_signoff", MODULE_PATH)
assert SPEC is not None and SPEC.loader is not None
check_signoff = importlib.util.module_from_spec(SPEC)
sys.modules["check_signoff"] = check_signoff
SPEC.loader.exec_module(check_signoff)


def test_valid_signoff_passes() -> None:
    msg = "Add feature\n\nSigned-off-by: Alice Example <alice@example.org>\n"
    assert check_signoff.has_valid_signoff(msg) is True


def test_missing_signoff_fails() -> None:
    msg = "Add feature without signoff\n"
    assert check_signoff.has_valid_signoff(msg) is False


def test_malformed_signoff_fails() -> None:
    msg = "Add feature\n\nSigned-off-by: Alice Example\n"
    assert check_signoff.has_valid_signoff(msg) is False


def test_empty_message_fails() -> None:
    assert check_signoff.has_valid_signoff("") is False


def test_find_unsigned_commits_returns_only_unsigned() -> None:
    commits = [
        check_signoff.CommitInfo(
            sha="1111111",
            message="Good commit\n\nSigned-off-by: Alice Example <alice@example.org>",
        ),
        check_signoff.CommitInfo(
            sha="2222222",
            message="Bad commit without trailer",
        ),
        check_signoff.CommitInfo(
            sha="3333333",
            message="Another good commit\n\nSigned-off-by: Bob <bob@example.com>",
        ),
    ]
    unsigned = check_signoff.find_unsigned_commits(commits)
    assert [c.sha for c in unsigned] == ["2222222"]
