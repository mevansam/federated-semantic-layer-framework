"""onto-gov command-line interface."""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

import yaml

from registry.config_reader import read_parameter

TEMPLATE_VERSION = "0.1.0-dev"
FRAMEWORK_VERSION = "4.2"
DEFAULT_BASE = "https://onto.example/"
CRITICALITY_ORDER = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3}

RENDER_DIRS = (
    "fixtures",
    "semantic-model/shared/ontologies/core",
)

REBASE_DIRS = (
    "fixtures",
    "semantic-model",
    "docs",
    "registries",
)

TEMPLATE_OWNED_DIRS = (
    "source",
    ".github/workflows",
    "governance/catalog",
    "fixtures/reference",
)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    repo = Path(args.repo).resolve()

    if args.command == "init":
        return cmd_init(repo, args.pack, args.base)
    if args.command == "rebase":
        return cmd_rebase(repo, args.to)
    if args.command == "selftest":
        return cmd_selftest(repo)
    if args.command == "decisions" and args.subcommand == "check":
        return cmd_decisions_check(repo)
    if args.command == "phase" and args.subcommand == "check":
        return cmd_phase_check(repo, args.phase, args.stage)
    if args.command == "config" and args.subcommand == "build":
        return cmd_config_build(repo)
    if args.command == "config" and args.subcommand == "validate":
        return cmd_config_validate(repo)
    if args.command == "param" and args.subcommand == "check":
        return cmd_param_check(repo, args.param_id)
    if args.command == "odr" and args.subcommand == "new":
        return cmd_odr_new(repo, args.title)
    if args.command == "owners" and args.subcommand == "check":
        return cmd_owners_check(repo)
    if args.command == "owners" and args.subcommand == "build":
        return cmd_owners_build(repo)

    parser.print_help()
    return 2


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="onto-gov")
    parser.add_argument("--repo", default=".", help="Repository root path")
    sub = parser.add_subparsers(dest="command")

    p_init = sub.add_parser("init", help="Initialize an enterprise repository from the template")
    p_init.add_argument("--pack", required=True, help="Domain pack name or 'none'")
    p_init.add_argument("--base", default=None, help="Enterprise base IRI (https, ends with /)")

    p_rebase = sub.add_parser("rebase", help="Rebase rendered enterprise IRIs before Stage 1 gate")
    p_rebase.add_argument("--to", required=True, help="New enterprise base IRI")

    sub.add_parser("selftest", help="Run template self-test in a temporary copy (REQ-DIST-5)")

    p_dec = sub.add_parser("decisions", help="Decision file operations")
    p_dec.add_subparsers(dest="subcommand").add_parser("check")

    p_phase = sub.add_parser("phase", help="Phase gate checks")
    p_phase_check = p_phase.add_subparsers(dest="subcommand").add_parser("check")
    p_phase_check.add_argument("phase", help="Phase: 0, 1, or 2+")
    p_phase_check.add_argument("--stage", type=int, default=None, help="Phase 0 stage (0..5)")

    p_cfg = sub.add_parser("config", help="Governance parameter configuration")
    cfg_sub = p_cfg.add_subparsers(dest="subcommand")
    cfg_sub.add_parser("build")
    cfg_sub.add_parser("validate")

    p_param = sub.add_parser("param", help="On-demand parameter check (REQ-CFG-4/5)")
    p_param_check = p_param.add_subparsers(dest="subcommand").add_parser("check")
    p_param_check.add_argument("param_id", help="Parameter identifier, e.g. P-20")

    p_odr = sub.add_parser("odr", help="Ontology Decision Records")
    p_odr_new = p_odr.add_subparsers(dest="subcommand").add_parser("new")
    p_odr_new.add_argument("title", help="Short title of the ODR")

    p_own = sub.add_parser("owners", help="Owners and CODEOWNERS management")
    own_sub = p_own.add_subparsers(dest="subcommand")
    own_sub.add_parser("check")
    own_sub.add_parser("build")

    return parser


def cmd_init(repo: Path, pack: str, base_arg: str | None) -> int:
    base = base_arg if base_arg is not None else DEFAULT_BASE
    if not is_valid_base_iri(base):
        print(f"ERROR: base IRI must start with https:// and end with /: {base}", file=sys.stderr)
        return 2

    render_token_files(repo, RENDER_DIRS, "{base}", base)

    decisions: list[dict[str, Any]] = []
    if base_arg is not None:
        odr_rel = create_odr_file(repo, "Enterprise base IRI (PH-01)", status="draft")
        decisions.append(
            {
                "id": "PH-01",
                "status": "proposed",
                "outcome": base,
                "source": "enterprise",
                "odr": odr_rel,
            }
        )

    decisions_data = {
        "framework_version": FRAMEWORK_VERSION,
        "template_version": TEMPLATE_VERSION,
        "pack": pack,
        "pack_version": "none" if pack == "none" else "0.1.0",
        "decisions": decisions,
        "overrides": [],
    }
    decisions_path = repo / "governance" / "decisions.yaml"
    decisions_path.parent.mkdir(parents=True, exist_ok=True)
    decisions_path.write_text(yaml.safe_dump(decisions_data, sort_keys=False), encoding="utf-8")

    packs_dir = repo / "packs"
    if packs_dir.exists():
        shutil.rmtree(packs_dir)

    write_template_lock(repo, pack, base)
    print(f"Initialized repository with pack={pack}, base={base}")
    return 0


def cmd_rebase(repo: Path, new_base: str) -> int:
    if not is_valid_base_iri(new_base):
        print(f"ERROR: base IRI must start with https:// and end with /: {new_base}", file=sys.stderr)
        return 2

    lock_path = repo / "governance" / "template.lock"
    if not lock_path.is_file():
        print("ERROR: governance/template.lock not found; run onto-gov init first.", file=sys.stderr)
        return 2

    if is_stage1_gate_passed(repo):
        print(
            "ERROR: rebase refused because Phase 0 Stage 1 gate has already passed (REQ-UPG-9).",
            file=sys.stderr,
        )
        return 1

    lock = yaml.safe_load(lock_path.read_text(encoding="utf-8"))
    old_base = lock["base"]
    render_token_files(repo, REBASE_DIRS, old_base, new_base)

    decisions_path = repo / "governance" / "decisions.yaml"
    if decisions_path.is_file():
        dec_data = yaml.safe_load(decisions_path.read_text(encoding="utf-8")) or {}
        for entry in dec_data.get("decisions", []):
            if entry.get("id") == "PH-01":
                entry["outcome"] = new_base
        decisions_path.write_text(yaml.safe_dump(dec_data, sort_keys=False), encoding="utf-8")

    write_template_lock(repo, lock.get("pack", "none"), new_base)
    print(f"Rebased repository from {old_base} to {new_base}")
    return 0


def cmd_selftest(repo: Path) -> int:
    packs = ["none"]
    packs_dir = repo / "packs"
    if packs_dir.is_dir():
        for child in sorted(packs_dir.iterdir()):
            if child.is_dir():
                packs.append(child.name)

    for pack in packs:
        with tempfile.TemporaryDirectory(prefix="onto-selftest-") as tmp:
            copy_dir = Path(tmp) / "repo"
            shutil.copytree(
                repo,
                copy_dir,
                ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache"),
            )
            rc = cmd_init(copy_dir, pack, None)
            if rc != 0:
                print(f"FAIL: selftest init failed for pack={pack}", file=sys.stderr)
                return rc
            if not (copy_dir / "governance" / "template.lock").is_file():
                print(f"FAIL: template.lock missing after init for pack={pack}", file=sys.stderr)
                return 1
            ci_script = copy_dir / "scripts" / "ci-run"
            if ci_script.is_file():
                ci_res = subprocess.run(
                    ["bash", str(ci_script), str(copy_dir)],
                    capture_output=True,
                    text=True,
                )
                if ci_res.returncode != 0:
                    print(f"FAIL: selftest CI failed for pack={pack}:\n{ci_res.stderr}", file=sys.stderr)
                    return ci_res.returncode

    summary = (
        "Repository is not initialized (no governance/template.lock). "
        "Template self-test passed. Next step: run 'onto-gov init --pack <pack>'."
    )
    print(summary)
    summary_file = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_file:
        with open(summary_file, "a", encoding="utf-8") as fh:
            fh.write(summary + "\n")
    return 0


def cmd_decisions_check(repo: Path) -> int:
    catalog = load_catalog(repo)
    decisions_data = load_decisions_file(repo)
    if catalog is None or decisions_data is None:
        return 2

    value_types = load_value_types_overlay(repo)
    catalog_by_id = {r["id"]: r for r in catalog.get("records", [])}
    errors: list[str] = []

    for entry in decisions_data.get("decisions", []):
        rec_id = entry.get("id")
        if rec_id not in catalog_by_id:
            errors.append(f"Unknown decision id: {rec_id}")
            continue
        status = entry.get("status")
        if status in ("decided", "proposed"):
            odr = entry.get("odr")
            if not odr or not (repo / odr).is_file():
                errors.append(f"Decision {rec_id} is missing ODR file: {odr}")
            rec = catalog_by_id[rec_id]
            vt_override = value_types.get(rec_id, {})
            vtype = vt_override.get("value_type", rec.get("value_type", "free-text"))
            allowed = vt_override.get("allowed_values", rec.get("allowed_values", []))
            outcome = entry.get("outcome")
            if vtype == "iri" and (not isinstance(outcome, str) or not is_valid_base_iri(outcome)):
                errors.append(f"Decision {rec_id} outcome must be an https IRI ending with '/': {outcome}")
            if vtype == "integer" and not isinstance(outcome, int):
                errors.append(f"Decision {rec_id} outcome must be an integer: {outcome}")
            if vtype == "enum" and outcome not in allowed:
                errors.append(f"Decision {rec_id} outcome '{outcome}' not in allowed_values")

    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print("OK: governance/decisions.yaml is valid.")
    return 0


def cmd_phase_check(repo: Path, phase: str, stage: int | None, open_work_items: bool = True) -> int:
    catalog = load_catalog(repo)
    if catalog is None:
        return 2

    decisions_data = load_decisions_file(repo, allow_missing=True)
    decided_by_id = {
        d["id"]: d
        for d in (decisions_data or {}).get("decisions", [])
        if d.get("status") == "decided"
    }

    target_phase: int | str = 0 if phase == "0" else (1 if phase == "1" else "2+")
    required = [
        r for r in catalog.get("records", [])
        if r.get("phase") == target_phase
        and (target_phase != 0 or stage is None or (r.get("stage") is not None and r["stage"] <= stage))
    ]
    required.sort(key=lambda r: (CRITICALITY_ORDER.get(r.get("criticality", "Low"), 9), r["id"]))

    missing: list[dict[str, Any]] = []
    for rec in required:
        entry = decided_by_id.get(rec["id"])
        if entry is None:
            missing.append(rec)
            continue
        odr = entry.get("odr")
        if not entry.get("outcome") or not entry.get("decided_on") or not odr or not (repo / odr).is_file():
            missing.append(rec)

    if missing:
        print(f"FAIL: phase {phase} gate has {len(missing)} missing decision(s):", file=sys.stderr)
        wi_dir = repo / "governance" / "work-items"
        if open_work_items:
            wi_dir.mkdir(parents=True, exist_ok=True)
        for rec in missing:
            print(f"  - [{rec['criticality']}] {rec['id']}: {rec['title']}", file=sys.stderr)
            if open_work_items:
                wi_path = wi_dir / f"WI-DECISION-{rec['id']}.yaml"
                wi_path.write_text(
                    yaml.safe_dump(
                        {
                            "format": "work-item/1",
                            "id": f"WI-DECISION-{rec['id']}",
                            "kind": "decision",
                            "decision_id": rec["id"],
                            "criticality": rec["criticality"],
                            "status": "open",
                            "opened_on": dt.date.today().isoformat(),
                        },
                        sort_keys=False,
                    ),
                    encoding="utf-8",
                )
        return 1

    print(f"OK: phase {phase} gate passed.")
    return 0


def cmd_config_build(repo: Path) -> int:
    decisions_data = load_decisions_file(repo)
    if decisions_data is None:
        return 2

    params: dict[str, Any] = {}
    for entry in decisions_data.get("decisions", []):
        if entry.get("status") == "decided":
            odr = entry.get("odr")
            if not odr or not (repo / odr).is_file():
                print(
                    f"FAIL: decision {entry.get('id')} has no valid ODR file ({odr}); refusing config build.",
                    file=sys.stderr,
                )
                return 1
            params[entry["id"]] = {
                "value": entry.get("outcome"),
                "odr": odr,
            }

    out = {
        "format": "governance-parameters/1",
        "framework_version": FRAMEWORK_VERSION,
        "parameters": params,
    }
    cfg_path = repo / "governance" / "config" / "governance-parameters.yaml"
    cfg_path.parent.mkdir(parents=True, exist_ok=True)
    cfg_path.write_text(yaml.safe_dump(out, sort_keys=False), encoding="utf-8")
    print(f"Wrote {cfg_path}")
    return 0


def cmd_config_validate(repo: Path) -> int:
    cfg_path = repo / "governance" / "config" / "governance-parameters.yaml"
    if not cfg_path.is_file():
        print("FAIL: governance/config/governance-parameters.yaml not found.", file=sys.stderr)
        return 2
    data = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("format") != "governance-parameters/1":
        print("FAIL: unknown governance-parameters format.", file=sys.stderr)
        return 2
    print("OK: governance-parameters.yaml is valid.")
    return 0


def cmd_param_check(repo: Path, param_id: str) -> int:
    value, warning = read_parameter(repo, param_id)
    if warning:
        print(warning)
        return 0
    print(f"OK: {param_id} = {value}")
    return 0


def cmd_odr_new(repo: Path, title: str) -> int:
    rel = create_odr_file(repo, title, status="proposed")
    print(f"Created {rel}")
    return 0


def cmd_owners_check(repo: Path) -> int:
    owners_path = repo / "governance" / "owners.yaml"
    if not owners_path.is_file():
        print("FAIL: governance/owners.yaml not found.", file=sys.stderr)
        return 2
    data = yaml.safe_load(owners_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("format") != "owners/1":
        print("FAIL: unknown owners.yaml format.", file=sys.stderr)
        return 2

    people_ids = {p["id"] for p in data.get("people", [])}
    group_ids = {g["id"] for g in data.get("groups", [])}
    valid_ids = people_ids | group_ids
    errors: list[str] = []

    for group in data.get("groups", []):
        for member in group.get("members", []):
            if member not in people_ids:
                errors.append(f"Group {group['id']} references unknown person: {member}")

    for path_rule in data.get("paths", []):
        pattern = path_rule.get("pattern", "")
        rel = pattern.strip("/")
        if rel and not (repo / rel).exists():
            errors.append(f"Owner path pattern does not match any folder: {pattern}")
        for owner in path_rule.get("owners", []):
            if owner not in valid_ids:
                errors.append(f"Unknown owner '{owner}' for pattern {pattern}")
        for req in path_rule.get("required_approvals", []):
            if req not in group_ids:
                errors.append(f"Unknown required_approvals group '{req}' for pattern {pattern}")

    expected_codeowners = render_codeowners(data)
    codeowners_path = repo / ".github" / "CODEOWNERS"
    if not codeowners_path.is_file() or codeowners_path.read_text(encoding="utf-8") != expected_codeowners:
        errors.append(".github/CODEOWNERS differs from generated output; run 'onto-gov owners build'")

    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print("OK: governance/owners.yaml and .github/CODEOWNERS are valid.")
    return 0


def cmd_owners_build(repo: Path) -> int:
    owners_path = repo / "governance" / "owners.yaml"
    if not owners_path.is_file():
        print("FAIL: governance/owners.yaml not found.", file=sys.stderr)
        return 2
    data = yaml.safe_load(owners_path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("format") != "owners/1":
        print("FAIL: unknown owners.yaml format.", file=sys.stderr)
        return 2

    content = render_codeowners(data)
    codeowners_path = repo / ".github" / "CODEOWNERS"
    codeowners_path.parent.mkdir(parents=True, exist_ok=True)
    codeowners_path.write_text(content, encoding="utf-8")
    print(f"Wrote {codeowners_path}")
    return 0


def render_codeowners(owners_data: dict[str, Any]) -> str:
    lines = ["# Generated from governance/owners.yaml by onto-gov owners build. Do not edit by hand."]
    for rule in owners_data.get("paths", []):
        pattern = rule["pattern"]
        owners = " ".join(f"@{o}" for o in rule.get("owners", []))
        lines.append(f"{pattern} {owners}")
    return "\n".join(lines) + "\n"


def is_valid_base_iri(value: str) -> bool:
    return value.startswith("https://") and value.endswith("/") and len(value) > len("https:///")


def render_token_files(repo: Path, dirs: tuple[str, ...], old_token: str, new_value: str) -> None:
    for rel_dir in dirs:
        target_dir = repo / rel_dir
        if not target_dir.is_dir():
            continue
        for file_path in sorted(target_dir.rglob("*")):
            if file_path.is_file():
                try:
                    content = file_path.read_text(encoding="utf-8")
                except UnicodeDecodeError:
                    continue
                if old_token in content:
                    file_path.write_text(content.replace(old_token, new_value), encoding="utf-8")


def write_template_lock(repo: Path, pack: str, base: str) -> None:
    files: list[dict[str, str]] = []
    for rel_dir in TEMPLATE_OWNED_DIRS:
        target_dir = repo / rel_dir
        if not target_dir.is_dir():
            continue
        for file_path in sorted(target_dir.rglob("*")):
            if file_path.is_file() and "__pycache__" not in file_path.parts:
                rel = file_path.relative_to(repo).as_posix()
                digest = hashlib.sha256(file_path.read_bytes()).hexdigest()
                files.append({"path": rel, "class": "template-owned", "sha256": digest})

    lock = {
        "format": "template-lock/1",
        "template_version": TEMPLATE_VERSION,
        "framework_version": FRAMEWORK_VERSION,
        "pack": pack,
        "pack_version": "none" if pack == "none" else "0.1.0",
        "base": base,
        "files": files,
    }
    lock_path = repo / "governance" / "template.lock"
    lock_path.parent.mkdir(parents=True, exist_ok=True)
    lock_path.write_text(yaml.safe_dump(lock, sort_keys=False), encoding="utf-8")


def is_stage1_gate_passed(repo: Path) -> bool:
    return cmd_phase_check(repo, "0", 1, open_work_items=False) == 0


def create_odr_file(repo: Path, title: str, status: str = "proposed") -> str:
    odr_dir = repo / "governance" / "odr"
    odr_dir.mkdir(parents=True, exist_ok=True)
    existing = sorted(odr_dir.glob("ODR-*.md"))
    next_num = len(existing) + 1
    filename = f"ODR-{next_num:04d}.md"
    path = odr_dir / filename
    path.write_text(
        f"# ODR-{next_num:04d}: {title}\n\n"
        f"- Status: {status}\n"
        f"- Date: {dt.date.today().isoformat()}\n",
        encoding="utf-8",
    )
    return f"governance/odr/{filename}"


def load_catalog(repo: Path) -> dict[str, Any] | None:
    path = repo / "governance" / "catalog" / "decision-catalog.yaml"
    if not path.is_file():
        print("FAIL: governance/catalog/decision-catalog.yaml not found.", file=sys.stderr)
        return None
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("format") != "decision-catalog/1":
        print("FAIL: unknown decision-catalog format.", file=sys.stderr)
        return None
    return data


def load_value_types_overlay(repo: Path) -> dict[str, dict[str, Any]]:
    path = repo / "governance" / "catalog" / "decision-value-types.yaml"
    if path.is_file():
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        if isinstance(data, dict):
            return data.get("records", {}) or {}
    return {}


def load_decisions_file(repo: Path, allow_missing: bool = False) -> dict[str, Any] | None:
    path = repo / "governance" / "decisions.yaml"
    if not path.is_file():
        if allow_missing:
            return {"decisions": []}
        print("FAIL: governance/decisions.yaml not found.", file=sys.stderr)
        return None
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {"decisions": []}
