
#!/usr/bin/env python3
"""Discover and optionally run common project test commands."""

import argparse
import json
import subprocess
import sys
from pathlib import Path


def discover(root):
    tools = {}

    package_file = root / "package.json"

    if package_file.is_file():
        try:
            package = json.loads(
                package_file.read_text(encoding="utf-8")
            )
            if "test" in package.get("scripts", {}):
                if (root / "pnpm-lock.yaml").exists():
                    tools["pnpm"] = ["pnpm", "test"]
                elif (root / "yarn.lock").exists():
                    tools["yarn"] = ["yarn", "test"]
                elif (root / "bun.lockb").exists() or (
                    root / "bun.lock"
                ).exists():
                    tools["bun"] = ["bun", "test"]
                else:
                    tools["npm"] = ["npm", "test"]
        except (OSError, json.JSONDecodeError):
            print("WARNING: Could not parse package.json.")

    if (
        (root / "pyproject.toml").exists()
        or (root / "pytest.ini").exists()
        or (root / "tox.ini").exists()
        or (root / "tests").is_dir()
    ):
        tools["pytest"] = [sys.executable, "-m", "pytest"]

    if (root / "go.mod").is_file():
        tools["go"] = ["go", "test", "./..."]

    if (root / "Cargo.toml").is_file():
        tools["cargo"] = ["cargo", "test"]

    if (
        (root / "Makefile").is_file()
        or (root / "makefile").is_file()
    ):
        tools["make"] = ["make", "test"]

    dotnet_projects = list(root.glob("*.sln")) + list(
        root.glob("*.csproj")
    )

    if dotnet_projects:
        tools["dotnet"] = ["dotnet", "test"]

    return tools


def main():
    parser = argparse.ArgumentParser(
        description="Discover and optionally run project tests."
    )
    parser.add_argument("--root", default=".")
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--tool")
    parser.add_argument("--timeout", type=int, default=600)

    args = parser.parse_args()
    root = Path(args.root).resolve()

    if not root.is_dir():
        print("ERROR: Project directory does not exist.")
        return 2

    tools = discover(root)

    print(f"Project: {root}")
    print("\nDetected test commands:")

    if not tools:
        print("No supported test setup detected.")
        return 0

    for name, command in tools.items():
        print(f"  {name}: {' '.join(command)}")

    if not args.run:
        print("\nDiscovery only. No tests were executed.")
        print("Use --run --tool NAME to execute a command.")
        return 0

    if not args.tool:
        print("\nERROR: Select a tool using --tool.")
        return 2

    if args.tool not in tools:
        print(f"\nERROR: Unknown or undetected tool: {args.tool}")
        return 2

    if args.timeout <= 0:
        print("ERROR: Timeout must be greater than zero.")
        return 2

    command = tools[args.tool]

    print(f"\nRunning: {' '.join(command)}")
    print("WARNING: This executes project code.")

    try:
        result = subprocess.run(
            command,
            cwd=root,
            timeout=args.timeout,
            check=False,
            shell=False,
        )

        print(f"\nExit code: {result.returncode}")
        return result.returncode

    except FileNotFoundError:
        print("ERROR: Required test tool is not installed.")
        return 127

    except subprocess.TimeoutExpired:
        print("ERROR: Test execution timed out.")
        return 124

    except OSError as error:
        print(f"ERROR: Could not execute tests: {error}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
