
#!/usr/bin/env python3
"""Inspect dependency manifests for basic dependency-management risks."""

import argparse
import json
import re
import sys
from pathlib import Path

SKIP_DIRS = {
    ".git", "node_modules", ".venv", "venv",
    "__pycache__", "dist", "build"
}

NODE_LOCKFILES = {
    "package-lock.json",
    "npm-shrinkwrap.json",
    "pnpm-lock.yaml",
    "yarn.lock",
    "bun.lock",
    "bun.lockb",
}

PYTHON_LOCKFILES = {
    "poetry.lock",
    "uv.lock",
    "Pipfile.lock",
}

ISSUES = 0


def report(level, message):
    global ISSUES
    print(f"[{level}] {message}")
    if level in {"HIGH", "MEDIUM"}:
        ISSUES += 1


def inspect_node(root):
    package = root / "package.json"

    if not package.exists():
        return

    print("\n--- Node.js dependencies ---")

    try:
        data = json.loads(package.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        report("HIGH", f"Cannot read package.json: {error}")
        return

    dependencies = {}

    for section in ("dependencies", "devDependencies",
                    "optionalDependencies"):
        dependencies.update(data.get(section, {}))

    if not dependencies:
        print("No dependencies declared.")
        return

    lockfiles = NODE_LOCKFILES.intersection(
        item.name for item in root.iterdir()
    )

    if not lockfiles:
        report("HIGH", "No recognized Node.js lockfile found.")

    for name, version in sorted(dependencies.items()):
        version = str(version).strip()

        if version in {"*", "latest", "x", "X"}:
            report("HIGH", f"{name}: unrestricted version '{version}'")
        elif version.startswith(("git+", "github:", "http:", "https:")):
            report("MEDIUM", f"{name}: external or Git dependency")
        elif version.startswith(("file:", "link:", "workspace:")):
            report("LOW", f"{name}: local/workspace dependency")
        elif version.startswith(("^", "~", ">", "<", "=")):
            report("LOW", f"{name}: version range '{version}'")

    print(f"Dependencies inspected: {len(dependencies)}")


def inspect_requirements(path):
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as error:
        report("HIGH", f"Cannot read {path.name}: {error}")
        return

    print(f"\n--- {path.name} ---")

    count = 0

    for raw in lines:
        line = raw.strip()

        if not line or line.startswith("#") or line.startswith("-"):
            continue

        count += 1

        if " @ git+" in line or line.startswith("git+"):
            report("MEDIUM", f"Git dependency: {line.split()[0]}")
        elif "==" not in line and "===" not in line:
            report(
                "LOW",
                f"Unpinned or loosely pinned Python dependency: "
                f"{line.split(';')[0]}"
            )

    print(f"Dependencies inspected: {count}")


def inspect_python(root):
    manifests = [
        root / "requirements.txt",
        root / "requirements-dev.txt",
        root / "requirements-prod.txt",
    ]

    for path in manifests:
        if path.is_file():
            inspect_requirements(path)

    pyproject = root / "pyproject.toml"

    if pyproject.is_file():
        print("\n--- pyproject.toml ---")

        try:
            import tomllib
        except ImportError:
            report(
                "LOW",
                "Python 3.11+ is needed for full pyproject.toml inspection."
            )
            return

        try:
            data = tomllib.loads(
                pyproject.read_text(encoding="utf-8")
            )
        except (OSError, ValueError) as error:
            report("HIGH", f"Cannot parse pyproject.toml: {error}")
            return

        project = data.get("project", {})
        dependencies = project.get("dependencies", [])

        for item in dependencies:
            if not re.search(r"(==|===|~=)", item):
                report("LOW", f"Loose dependency: {item}")

        print(f"Dependencies inspected: {len(dependencies)}")

    if any(path.is_file() for path in manifests) or pyproject.exists():
        lockfiles = PYTHON_LOCKFILES.intersection(
            item.name for item in root.iterdir()
        )

        if not lockfiles:
            report(
                "MEDIUM",
                "No recognized Python lockfile found. "
                "Check whether reproducible installs are required."
            )


def main():
    parser = argparse.ArgumentParser(
        description="Check basic dependency-management risks."
    )
    parser.add_argument("--root", default=".")
    args = parser.parse_args()

    root = Path(args.root).resolve()

    if not root.is_dir():
        print("ERROR: Project directory does not exist.")
        return 2

    print(f"Dependency audit: {root}")

    inspect_node(root)
    inspect_python(root)

    print("\n--- Summary ---")
    print(f"Findings: {ISSUES}")

    print(
        "NOTE: This is a manifest inspection, not a vulnerability scan. "
        "It does not check live security advisories."
    )

    return 1 if ISSUES else 0


if __name__ == "__main__":
    sys.exit(main())
