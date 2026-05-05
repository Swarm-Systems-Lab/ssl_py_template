"""SSL Python Platform CLI - Main entry point with subcommands."""

import argparse
import subprocess
import sys
from pathlib import Path

SCRIPTS_MAP = {
    "setup-env": "shared/ci/setup-env.sh",
    "test-workflows": "shared/ci/test_workflows.sh",
    "build": "shared/publish/build.sh",
    "publish": "shared/publish/publish.sh",
    "publish-ci": "shared/publish/publish_ci.sh",
    "validate-docs": "shared/docs/validate_docs.sh",
}

EPILOG = """
Examples:
  ssl_py_platform setup-env --extras dev,test
  ssl_py_platform build
  ssl_py_platform publish
  ssl_py_platform validate-docs

All scripts accept additional arguments which are passed through.
For script-specific help, run: ssl_py_platform <script> --help
"""

def _get_shared_script(script_name: str) -> Path:
    """Locate a shared script by name."""

    if script_name not in SCRIPTS_MAP:
        raise ValueError(f"Unknown script: {script_name}")

    # Find the shared script (relative to this module)
    module_dir = Path(__file__).parent.parent.parent
    script_path = module_dir / SCRIPTS_MAP[script_name]

    if not script_path.exists():
        raise FileNotFoundError(f"Script not found: {script_path}")

    return script_path


def _run_script(script_name: str, args: list) -> int:
    """Execute a shared script with the given arguments."""
    try:
        script_path = _get_shared_script(script_name)
        result = subprocess.run(
            ["bash", str(script_path)] + args,
            check=False,
        )
        return result.returncode
    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except FileNotFoundError as e:
        print("Error: bash not found", file=sys.stderr)
        return 1


def main() -> int:
    """Main CLI entry point."""
    # Show help if no args or help requested
    if len(sys.argv) < 2 or sys.argv[1] in ["-h", "--help", "help"]:
        parser = argparse.ArgumentParser(
            prog="ssl_py_platform",
            description="SSL Python Platform - Shared CI/CD tools and scripts",
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog=EPILOG,
        )

        subparsers = parser.add_subparsers(dest="command", help="Available commands")
        for cmd in sorted(SCRIPTS_MAP.keys()):
            subparsers.add_parser(cmd, help=f"Run {cmd} script")

        parser.print_help()
        return 0

    # Extract command and remaining args
    command = sys.argv[1]
    script_args = sys.argv[2:]

    # Validate command exists
    if command not in SCRIPTS_MAP:
        print(f"Error: Unknown command '{command}'", file=sys.stderr)
        print(f"Available commands: {', '.join(sorted(SCRIPTS_MAP.keys()))}", file=sys.stderr)
        return 1

    # Pass all remaining arguments directly to the script
    print(f"Running '{command}' with arguments: {script_args}")
    return _run_script(command, script_args)


if __name__ == "__main__":
    sys.exit(main())
