
#!/usr/bin/env python3
"""Scan project files for common exposed secrets."""

import argparse
import re
import sys
from pathlib import Path

SKIP_DIRS = {
    ".git", ".hg", ".svn", ".venv", "venv",
    "node_modules", "__pycache__", ".next",
    "dist", "build", "vendor", ".idea",
    ".pytest_cache", ".mypy_cache"
}

MAX_FILE_SIZE = 1_000_000

PATTERNS = [
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(
        r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b"
    )),
    ("GitLab token", re.compile(r"\bglpat-[A-Za-z0-9_-]{20,}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{20,}\b")),
    ("Private key", re.compile(
        r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"
    )),
    ("Generic secret assignment", re.compile(
        r"""(?i)\b(api[_-]?key|secret|password|access[_-]?token|
        auth[_-]?token)\b\s*[:=]\s*["']([^"'\s]{12,})["']""",
        re.VERBOSE
    )),
]

PLACEHOLDERS = {
    "your_api_key",
    "your_secret",
    "changeme",
    "replace_me",
    "example",
    "placeholder",
    "your_password",
}

def scan_file(path):
    try:
        if path.stat().st_size > MAX_FILE_SIZE:
            return []

        content = path.read_bytes()

        if b"\x00" in content:
            return []

        text = content.decode("utf-8", errors="replace")
    except (OSError, PermissionError):
        return []

    findings = []

    for line_number, line in enumerate(text.splitlines(), start=1):
        for label, pattern in PATTERNS:
            for match in pattern.finditer(line):
                value = match.group(0)

                if label == "Generic secret assignment":
                    value = match.group(2)
                    if value.lower() in PLACEHOLDERS:
                        continue

                findings.append((line_number, label))

    return findings


def main():
    parser = argparse.ArgumentParser(
        description="Scan a project for common exposed secrets."
    )
    parser.add_argument(
        "--root",
        default=".",
        help="Project directory to scan."
    )
    args = parser.parse_args()

    root = Path(args.root).resolve()

    if not root.is_dir():
        print(f"ERROR: Not a directory: {root}")
        return 2

    total = 0

    print(f"Scanning: {root}")

    for path in root.rglob("*"):
        if not path.is_file():
            continue

        relative = path.relative_to(root)

        if any(part in SKIP_DIRS for part in relative.parts):
            continue

        findings = scan_file(path)

        for line, label in findings:
            print(f"[HIGH] {relative}:{line} - {label}")
            total += 1

    print()
    print(f"Findings: {total}")

    if total:
        print("Review findings and rotate any confirmed exposed credentials.")
        return 1

    print("No matching patterns found.")
    print("This does not prove that the project contains no secrets.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
