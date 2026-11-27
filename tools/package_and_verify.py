#!/usr/bin/env python3
"""Verify customer-intel-digest skill integrity and build a clean WorkBuddy marketplace ZIP."""

from __future__ import annotations

import json
import os
import re
import sys
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = REPO_ROOT / "customer-intel-digest"
DIST_DIR = REPO_ROOT / "dist"

EXPECTED_FILES = {
    "SKILL.md",
    "assets/report_template.md",
    "references/customers.example.json",
    "references/onboarding_and_schema.md",
    "references/search_playbook.md",
    "references/state_and_profiles.md",
}

FORBIDDEN_PATHS = {
    "references/customers.json",
    "state/seen_items.json",
    "references/customers.schema.md",
    "references/onboarding.md",
    "references/search_terms.md",
    "references/dedupe.md",
    "references/profiles.md",
    "references/profile.template.json",
    "references/alerting.md",
    "references/digest_guidelines.md",
}


def main() -> int:
    errors: list[str] = []

    def ok(msg: str) -> None:
        print(f"[PASS] {msg}")

    def fail(msg: str) -> None:
        print(f"[FAIL] {msg}")
        errors.append(msg)

    if not SKILL_DIR.is_dir():
        fail(f"Skill directory not found: {SKILL_DIR}")
        return 1

    # 1. Exact file set check
    actual_files = {
        p.relative_to(SKILL_DIR).as_posix()
        for p in SKILL_DIR.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts and p.name != ".DS_Store"
    }

    if actual_files == EXPECTED_FILES:
        ok(f"Exact 6 expected files present: {sorted(actual_files)}")
    else:
        missing = EXPECTED_FILES - actual_files
        extra = actual_files - EXPECTED_FILES
        if missing:
            fail(f"Missing required files: {sorted(missing)}")
        if extra:
            fail(f"Unexpected/uncleaned files remaining: {sorted(extra)}")

    for fp in FORBIDDEN_PATHS:
        if fp in actual_files:
            fail(f"Forbidden legacy/runtime file still present: {fp}")

    # 2. UTF-8 without BOM, non-truncated, Unix LF line endings
    encoding_err = False
    for rel in sorted(actual_files):
        raw = (SKILL_DIR / rel).read_bytes()
        if b"\r\n" in raw:
            fail(f"CRLF (\\r\\n) detected in {rel}; must be Unix LF (\\n)")
            encoding_err = True
        if raw.startswith(b"\xef\xbb\xbf"):
            fail(f"UTF-8 BOM detected in {rel}; must be UTF-8 without BOM")
            encoding_err = True
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            fail(f"Invalid UTF-8 in {rel}: {exc}")
            encoding_err = True
            continue
        if len(text.strip()) < 200:
            fail(f"File {rel} appears truncated or too short ({len(text)} chars)")
            encoding_err = True
    if not encoding_err:
        ok("All files are valid UTF-8 (no BOM), non-truncated, and strictly Unix LF")

    # 3. SKILL.md Frontmatter check
    skill_md = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    fm_match = re.match(r"^---\n(.*?)\n---\n", skill_md, re.DOTALL)
    skill_version = "2.0.0"
    if not fm_match:
        fail("SKILL.md missing valid YAML frontmatter delimited by ---")
    else:
        fm = fm_match.group(1)
        ver_match = re.search(r"^version:\s*([^\s]+)\s*$", fm, re.MULTILINE)
        if ver_match:
            skill_version = ver_match.group(1).strip('"\'')
        else:
            fail("Frontmatter missing version field")

        required_keys = [
            "name: customer-intel-digest",
            f"version: {skill_version}",
            'author: "Steven的能量场"',
            "display_name:",
            "display_name_en:",
            "description:",
            "description_zh:",
            "description_en:",
            "examples_zh:",
            "examples_en:",
        ]
        fm_err = False
        for rk in required_keys:
            if rk not in fm:
                fail(f"Frontmatter missing expected entry: {rk}")
                fm_err = True
        if "agent_created" in fm:
            fail("Frontmatter still contains internal draft flag 'agent_created'")
            fm_err = True

        # WorkBuddy Open Platform parser limit: examples_zh & examples_en <= 3 items each
        for ex_key in ("examples_zh", "examples_en"):
            sec = re.search(rf"^{ex_key}:\s*\n((?:\s+-\s+.*\n?)*)", fm, re.MULTILINE)
            items = re.findall(r"^\s+-\s+", sec.group(1), re.MULTILINE) if sec else []
            if not (1 <= len(items) <= 3):
                fail(f"Frontmatter '{ex_key}' must have 1-3 items (WorkBuddy limit <= 3), found {len(items)}")
                fm_err = True

        if not fm_err:
            ok(f'SKILL.md frontmatter verified (author="Steven的能量场", v{skill_version}, examples <= 3, no agent_created)')

    # 4. Cross-file reference check
    refs_in_skill = set(re.findall(r"@((?:references|assets)/[A-Za-z0-9_./-]+)", skill_md))
    ref_err = False
    for ref in sorted(refs_in_skill):
        if ref not in actual_files:
            fail(f"Broken reference in SKILL.md: @{ref} does not exist")
            ref_err = True
    if refs_in_skill and not ref_err:
        ok(f"All referenced sub-files in SKILL.md resolve cleanly: {sorted(refs_in_skill)}")

    # 5. Architectural guardrails check
    must_contain_checks = [
        ("SKILL.md", "~/.workbuddy/data/customer-intel-digest/customers.json", "Global data path Strategy 3A"),
        ("SKILL.md", "[历史轨迹]", "Historical public trace badge isolation"),
        ("SKILL.md", "[内部纪要]", "Internal knowledge base badge isolation"),
        ("SKILL.md", "宁缺毋滥铁律", "Zero-fabrication anti-hallucination guardrail"),
        ("assets/report_template.md", "本期无新增公开动态客户", "Quiet-customer single-line folding"),
        ("assets/report_template.md", "IM 群转发速览", "IM group summary block"),
        ("references/state_and_profiles.md", "dedupe_key", "Scriptless canonical semantic key dedupe"),
        ("references/search_playbook.md", " OR ", "Boolean OR bucket queries"),
    ]
    guard_err = False
    for rel, needle, label in must_contain_checks:
        content = (SKILL_DIR / rel).read_text(encoding="utf-8")
        if needle not in content:
            fail(f"Missing '{needle}' ({label}) in {rel}")
            guard_err = True
    if not guard_err:
        ok("All v2.0 architectural guardrails, semantic dedupe keys, and template blocks verified")

    # 6. JSON validity check
    example_json_path = SKILL_DIR / "references/customers.example.json"
    try:
        data = json.loads(example_json_path.read_text(encoding="utf-8"))
        assert data.get("version") == 2, "version != 2"
        assert "our_context" in data and "offerings" in data["our_context"], "missing our_context.offerings"
        assert len(data.get("customers", [])) >= 2, "expected >=2 sample customers"
        assert "full_name" in data["customers"][0] and "stock_code" in data["customers"][0], "missing v2 customer fields"
        ok("references/customers.example.json parsed cleanly with v2 schema")
    except Exception as exc:
        fail(f"Invalid JSON or schema in customers.example.json: {exc}")

    # 7. Package deterministic clean ZIP with version in filename for WorkBuddy Open Platform
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    for old_zip in DIST_DIR.glob("customer-intel-digest*.zip"):
        old_zip.unlink()

    zip_path = DIST_DIR / f"customer-intel-digest-v{skill_version}.zip"
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for rel in sorted(actual_files):
            zf.write(SKILL_DIR / rel, arcname=f"customer-intel-digest/{rel}")

    with zipfile.ZipFile(zip_path, "r") as zf:
        zfiles = {zi.filename for zi in zf.infolist() if not zi.is_dir()}
        expected_zfiles = {f"customer-intel-digest/{f}" for f in EXPECTED_FILES}
        if zfiles == expected_zfiles:
            ok(f"ZIP archive {zip_path.relative_to(REPO_ROOT)} contains exact 6 clean files under 'customer-intel-digest/'")
        else:
            fail(f"ZIP archive mismatch. Expected {sorted(expected_zfiles)}, got {sorted(zfiles)}")

    if errors:
        print(f"\nVerification FAILED with {len(errors)} error(s).")
        return 1

    print(f"\nALL CHECKS PASSED (v{skill_version} READY FOR WORKBUDDY MARKETPLACE)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
