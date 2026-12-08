#!/usr/bin/env python3
"""Check that every commit in a Git range has a DCO Signed-off-by trailer."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from dataclasses import dataclass

SIGNOFF_RE = re.compile(r"^Signed-off-by:\s+\S.*\s+<[^<>\s]+@[^<>\s]+>\s*$", re.MULTILINE)


@dataclass(frozen=True)
class CommitInfo:
    sha: str
    message: str


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    commits = read_commits(args.rev_range)
    unsigned = find_unsigned_commits(commits)
    if unsigned:
        for commit in unsigned:
            first_line = commit.message.splitlines()[0] if commit.message.splitlines() else ""
            print(f"FAIL: missing Signed-off-by trailer in {commit.sha} ({first_line})", file=sys.stderr)
        print(
            f"\n{len(unsigned)} commit(s) missing DCO sign-off. Amend with 'git commit --amend -s'.",
            file=sys.stderr,
        )
        return 1
    print(f"OK: {len(commits)} commit(s) checked; all have a valid Signed-off-by trailer.")
    return 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Verify that every commit in a Git revision range has a Signed-off-by line."
    )
    parser.add_argument(
        "rev_range",
        help="Git revision range, for example '<base>..<head>'.",
    )
    return parser.parse_args(argv)


def find_unsigned_commits(commits: list[CommitInfo]) -> list[CommitInfo]:
    return [commit for commit in commits if not has_valid_signoff(commit.message)]


def has_valid_signoff(message: str) -> bool:
    if message:
        if SIGNOFF_RE.search(message) is not None:
            return True
    return False


def read_commits(rev_range: str) -> list[CommitInfo]:
    result = subprocess.run(
        ["git", "log", "--no-merges", "--format=%H%x1f%B%x1e", rev_range],
        capture_output=True,
        text=True,
        check=True,
    )
    commits: list[CommitInfo] = []
    for record in result.stdout.split("\x1e"):
        stripped = record.strip()
        if stripped:
            parts = stripped.split("\x1f", 1)
            if len(parts) == 2:
                commits.append(CommitInfo(sha=parts[0].strip(), message=parts[1].strip()))
    return commits


if __name__ == "__main__":
    raise SystemExit(main())
