#!/usr/bin/env python3
"""Find secrets and customer data in the repo's tracked text files.

  python3 scripts/redaction.py      # on its own; check.py runs it too

Looks for what RISK.md says never goes into a prompt, a log entry or a
commit:
  - secrets: API keys and tokens (sk-, ghp_, xox, AKIA, Bearer), private key
    blocks, Teams, Slack and Discord webhook URLs, password=...
  - customer data: emails, phone numbers, card numbers that pass the Luhn
    check, SSNs, Aadhaar numbers that pass the Verhoeff check, PANs and long
    account numbers.

Test data is allowed by scripts/redaction-allowlist.txt, one entry per line
with a reason. A single line can be allowed with `redaction: allow <reason>`
on that line. Findings show the file, line and type, never the full value.

Python 3.9 or later, standard library only.
"""
from __future__ import annotations

import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ALLOWLIST = "scripts/redaction-allowlist.txt"

# (type, pattern, group holding the value). Order matters: when two matches
# overlap on a line, the first one listed wins.
FINDERS = [
    ("private-key", r"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY(?: BLOCK)?-----", 0),
    ("webhook", r"https://[\w.-]+\.webhook\.office\.com/[^\s\"'<>)]+", 0),
    ("webhook", r"https://[\w.-]+\.logic\.azure\.com[^\s\"'<>)]*/workflows/[^\s\"'<>)]+", 0),
    ("webhook", r"https://hooks\.slack\.com/(?:services|workflows|triggers)/[^\s\"'<>)]+", 0),
    ("webhook", r"https://(?:ptb\.|canary\.)?discord(?:app)?\.com/api/webhooks/\d+/[^\s\"'<>)]+", 0),
    ("api-key", r"\bsk-[A-Za-z0-9_-]{20,}", 0),
    ("api-key", r"\bAKIA[0-9A-Z]{16}\b", 0),
    ("token", r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})", 0),
    ("token", r"\bxox[abposr]-[A-Za-z0-9-]{10,}", 0),
    ("token", r"\bBearer\s+([A-Za-z0-9._~+/=-]{20,})", 1),
    ("password", r"(?i)\b(?:password|passwd|pwd)\s*=\s*[\"']?([^\s\"'`,;]{4,})", 1),
    ("password", r"(?i)[\"'](?:password|passwd|pwd)[\"']\s*:\s*[\"']([^\"']{4,})[\"']", 1),
    ("email", r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}\b", 0),
    ("ssn", r"(?<![\d-])(?!000|666|9\d\d)\d{3}-(?!00)\d{2}-(?!0000)\d{4}(?![\d-])", 0),
    ("aadhaar", r"(?<![\d-])(?<!\d )[2-9]\d{3}[ -]?\d{4}[ -]?\d{4}(?![ -]?\d)", 0),
    ("pan", r"\b[A-Z]{3}[ABCFGHJLPT][A-Z]\d{4}[A-Z]\b", 0),
    ("card", r"(?<![\d-])\d(?:[ -]?\d){12,18}(?![\d-])", 0),
    ("phone", r"(?<![\w-])\+\d{1,3}[ .-]?\(?\d{2,5}\)?(?:[ .-]?\d{2,5}){2,3}(?![\w-])", 0),
    ("phone", r"(?<![\w-])\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?![\w-])", 0),
    ("account", r"(?<![\w.-])\d{10,18}(?![\w.-])", 0),
]
FINDERS = [(kind, re.compile(pattern), group) for kind, pattern, group in FINDERS]
TYPES = sorted({kind for kind, _, _ in FINDERS})

INLINE = re.compile(r"redaction:\s*allow\b[\s:—-]*(.*)", re.I)


def luhn(digits: str) -> bool:
    total = 0
    for i, ch in enumerate(reversed(digits)):
        n = int(ch)
        if i % 2:
            n = n * 2 - 9 if n > 4 else n * 2
        total += n
    return total % 10 == 0


# Verhoeff tables. Every Aadhaar number ends in this check digit, so most
# 12-digit numbers that only look like one are not flagged.
VERHOEFF_D = [
    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [1, 2, 3, 4, 0, 6, 7, 8, 9, 5],
    [2, 3, 4, 0, 1, 7, 8, 9, 5, 6], [3, 4, 0, 1, 2, 8, 9, 5, 6, 7],
    [4, 0, 1, 2, 3, 9, 5, 6, 7, 8], [5, 9, 8, 7, 6, 0, 4, 3, 2, 1],
    [6, 5, 9, 8, 7, 1, 0, 4, 3, 2], [7, 6, 5, 9, 8, 2, 1, 0, 4, 3],
    [8, 7, 6, 5, 9, 3, 2, 1, 0, 4], [9, 8, 7, 6, 5, 4, 3, 2, 1, 0],
]
VERHOEFF_P = [
    [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [1, 5, 7, 6, 2, 8, 3, 0, 9, 4],
    [5, 8, 0, 3, 7, 9, 6, 1, 4, 2], [8, 9, 1, 6, 0, 4, 3, 5, 2, 7],
    [9, 4, 5, 3, 1, 2, 6, 8, 7, 0], [4, 2, 8, 6, 5, 7, 3, 9, 0, 1],
    [2, 7, 9, 3, 8, 0, 6, 4, 1, 5], [7, 0, 4, 6, 9, 1, 3, 2, 5, 8],
]


def verhoeff(digits: str) -> bool:
    check = 0
    for i, ch in enumerate(reversed(digits)):
        check = VERHOEFF_D[check][VERHOEFF_P[i % 8][int(ch)]]
    return check == 0


def mask(value: str) -> str:
    return value[:4] + "***"


def load_allowlist(path: pathlib.Path) -> tuple[list, list[str]]:
    """Return ([(type, regex)], errors). Each line: `<type|*> <regex>  # why`."""
    entries, errors = [], []
    if not path.exists():
        return entries, errors
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        body, _, reason = line.partition("  # ")
        parts = body.split(None, 1)
        where = f"{ALLOWLIST}:{n}"
        if len(parts) != 2:
            errors.append(f"{where}: expected `<type> <regex>  # reason`")
            continue
        kind, pattern = parts[0], parts[1].strip()
        if kind != "*" and kind not in TYPES:
            errors.append(f"{where}: unknown type {kind!r}; use one of {', '.join(TYPES)} or *")
            continue
        if not reason.strip():
            errors.append(f"{where}: needs a reason after `  # `")
            continue
        try:
            entries.append((kind, re.compile(pattern)))
        except re.error as e:
            errors.append(f"{where}: bad regex ({e})")
    return entries, errors


def allowed(kind: str, value: str, allowlist: list) -> bool:
    digits = re.sub(r"\D", "", value)
    for allow_kind, regex in allowlist:
        if allow_kind in ("*", kind) and (regex.fullmatch(value) or regex.fullmatch(digits)):
            return True
    return False


def scan_text(text: str, rel: str, allowlist: list) -> list[str]:
    """Return one message per finding in a file's text."""
    found = []
    for n, line in enumerate(text.splitlines(), 1):
        inline = INLINE.search(line)
        if inline:
            if len(inline.group(1).strip()) < 3:
                found.append(f"{rel}:{n}: `redaction: allow` needs a reason, like `redaction: allow test fixture`")
            continue
        taken: list[tuple[int, int]] = []
        for kind, regex, group in FINDERS:
            for m in regex.finditer(line):
                start, end = m.span()
                if any(start < e and s < end for s, e in taken):
                    continue
                value = m.group(group)
                digits = re.sub(r"\D", "", value)
                if kind == "card" and not (13 <= len(digits) <= 19 and luhn(digits)):
                    continue
                if kind == "aadhaar" and not verhoeff(digits):
                    continue
                if kind == "phone" and not 10 <= len(digits) <= 15:
                    continue
                taken.append((start, end))
                if allowed(kind, value, allowlist):
                    continue
                found.append(f"{rel}:{n}: {kind} {mask(value)}")
    return found


def tracked_files(root: pathlib.Path) -> list[pathlib.Path]:
    try:
        out = subprocess.run(["git", "ls-files", "-z"], cwd=root, capture_output=True,
                             text=True, check=True).stdout
        return [root / p for p in out.split("\0") if p]
    except (OSError, subprocess.CalledProcessError):
        return [p for p in root.rglob("*") if p.is_file() and ".git" not in p.parts]


def scan_repo(root: pathlib.Path = ROOT) -> list[str]:
    allowlist, errors = load_allowlist(root / ALLOWLIST)
    for path in tracked_files(root):
        rel = path.relative_to(root).as_posix()
        if rel.startswith(".git/") or not path.is_file():
            continue
        try:
            text = path.read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            continue
        if "\0" in text:
            continue
        errors += scan_text(text, rel, allowlist)
    return errors


if __name__ == "__main__":
    problems = scan_repo()
    if problems:
        print("Redaction check failed:\n  " + "\n  ".join(problems))
        sys.exit(1)
    print("Redaction check passed.")
