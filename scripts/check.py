#!/usr/bin/env python3
"""Check that Zero Clutter is consistent before a change is released.

  python3 scripts/check.py

Fails (exit 1) when:
  - a checklist item has no "Enforces" line, or an ID appears twice,
  - any file points at a checklist ID, house rule or log entry that doesn't
    exist,
  - a log entry names a rule that doesn't exist, or a rule cites no entry,
  - a skill is missing its name or version, the manifests disagree on the
    name or version, or a relative Markdown link doesn't resolve,
  - a tracked file holds a secret or customer data (scripts/redaction.py).

Python 3.9 or later, standard library only.
"""
from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REF = "skills/zero-clutter/references"
errors: list[str] = []


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


# 1. Checklist items.
items_text = read(f"{REF}/checklist-items.md")
ids = re.findall(r"^- \*\*([A-Z]+-\d+)\*\*", items_text, re.M)
if len(ids) != len(set(ids)):
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    errors.append(f"checklist/items.md: duplicate IDs {dupes}")
for block in re.split(r"(?=^- \*\*[A-Z]+-\d+\*\*)", items_text, flags=re.M)[1:]:
    item = re.match(r"- \*\*([A-Z]+-\d+)\*\*", block).group(1)
    if "Enforces:" not in block:
        errors.append(f"checklist/items.md: {item} has no Enforces line")
known_ids = set(ids)
prefixes = {i.split("-")[0] for i in ids}

# 2. House rules and log entries.
rules_text = read(f"{REF}/house-rules.md")
log_text = read("examples/ryzedesign/feedback-log.md")
rules = set(re.findall(r"^### (HR-\d+)", rules_text, re.M))
entries = set(re.findall(r"^\| ([FD]-\d{3}) \|", log_text, re.M))

for m in re.finditer(r"^\| ([FD]-\d{3}) \|.*\| (HR-\d+(?:, HR-\d+)*) \|$", log_text, re.M):
    for rule in m.group(2).split(", "):
        if rule not in rules:
            errors.append(f"example log: {m.group(1)} names {rule}, which doesn't exist")
for block in re.split(r"(?=^### HR-\d+)", rules_text, flags=re.M)[1:]:
    rule = re.match(r"### (HR-\d+)", block).group(1)
    cited = re.findall(r"\b([FD]-\d{3})\b", block)
    if not cited:
        errors.append(f"house rules: {rule} cites no log entry")

# 3. Every reference in every doc resolves.
id_pattern = re.compile(r"\b(" + "|".join(sorted(prefixes)) + r")-(\d{2})\b")
for path in sorted(ROOT.rglob("*.md")):
    rel = path.relative_to(ROOT).as_posix()
    if rel.startswith(".git/") or rel == f"{REF}/checklist-items.md":
        continue
    text = path.read_text(encoding="utf-8")
    for m in id_pattern.finditer(text):
        ref = f"{m.group(1)}-{m.group(2)}"
        if ref not in known_ids:
            errors.append(f"{rel}: {ref} is not in the checklist items")
    for ref in re.findall(r"\b(HR-\d{2})\b", text):
        if ref not in rules:
            errors.append(f"{rel}: {ref} is not in the shared house rules")
    for ref in re.findall(r"\b([FD]-\d{3})\b", text):
        if ref not in entries:
            errors.append(f"{rel}: {ref} is not in the example log")

# 4. Skills, and one name and version everywhere.
import json

versions = {}
for skill in sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir()):
    md = skill / "SKILL.md"
    if not md.is_file():
        errors.append(f"{skill.relative_to(ROOT)}: no SKILL.md")
        continue
    head = md.read_text(encoding="utf-8").split("---")[1]
    for field in ("name:", "version:"):
        if field not in head:
            errors.append(f"{md.relative_to(ROOT)}: frontmatter has no {field}")
    if skill.name == "zero-clutter":
        m = re.search(r'version:\s*"?([\d.]+)', head)
        versions["skills/zero-clutter/SKILL.md"] = m.group(1) if m else None
for manifest in [".claude-plugin/plugin.json", ".cursor-plugin/plugin.json", "gemini-extension.json"]:
    data = json.loads(read(manifest))
    if data.get("name") != "zero-clutter":
        errors.append(f"{manifest}: name is {data.get('name')!r}, not 'zero-clutter'")
    versions[manifest] = data.get("version")
if len(set(versions.values())) != 1:
    errors.append(f"versions differ: {versions}")

# 5. Every relative link in a Markdown file points at a file that exists.
for path in sorted(ROOT.rglob("*.md")):
    rel = path.relative_to(ROOT).as_posix()
    if rel.startswith(".git/"):
        continue
    for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", path.read_text(encoding="utf-8")):
        if re.match(r"[a-z]+:", target):
            continue
        if not (path.parent / target).exists():
            errors.append(f"{rel}: link to {target} doesn't resolve")

# 6. The sample SARIF report uses real IDs and principle names, and the gate
#    reads it (it has blocking findings, so the gate must fail).
import subprocess

names = dict(re.findall(r"^\| ([A-Z]+) \| ([^|]+?) \|$", read(f"{REF}/report-format.md"), re.M))
sample = ROOT / "examples" / "reports" / "onboarding-option-3.sarif"
data = json.loads(sample.read_text(encoding="utf-8"))
for run in data["runs"]:
    for rule in run["tool"]["driver"]["rules"]:
        if rule["id"] not in known_ids:
            errors.append(f"sample SARIF: rule {rule['id']} is not in the checklist items")
        prefix = rule["id"].split("-")[0]
        if names.get(prefix) != rule.get("name"):
            errors.append(f"sample SARIF: {rule['id']} is named {rule.get('name')!r}, report-format says {names.get(prefix)!r}")
gate = subprocess.run(
    [sys.executable, str(ROOT / "skills/zero-clutter/scripts/gate.py"), str(sample)],
    capture_output=True, text=True,
)
if gate.returncode != 1 or "Gate: ❌ FAIL · 2 blocking" not in gate.stdout:
    errors.append(f"gate.py on the sample report: expected FAIL with 2 blocking, got exit {gate.returncode}")

# 7. Symbols in the answer must be emoji that always show in colour. Ones that
#    need a variation selector (U+FE0F, like a pencil) turn into small black
#    glyphs in code blocks on GitHub.
for path in [ROOT / "README.md", *sorted((ROOT / "skills" / "zero-clutter").rglob("*.md")),
             *sorted((ROOT / "skills" / "zero-clutter").rglob("*.py"))]:
    if "\ufe0f" in path.read_text(encoding="utf-8"):
        errors.append(f"{path.relative_to(ROOT)}: uses an emoji that needs U+FE0F; pick one that's colour by default")

# 8. No secrets or customer data in any tracked file (RISK.md). Findings are
#    masked, so a secret never lands in the CI log.
sys.path.insert(0, str(ROOT / "scripts"))
from redaction import scan_repo

errors += scan_repo(ROOT)

if errors:
    print("Zero Clutter check failed:\n  " + "\n  ".join(errors))
    sys.exit(1)
print(
    f"Zero Clutter check passed: {len(known_ids)} checklist items, {len(rules)} house rules, "
    f"{len(entries)} example log entries, version {versions['.claude-plugin/plugin.json']}."
)
