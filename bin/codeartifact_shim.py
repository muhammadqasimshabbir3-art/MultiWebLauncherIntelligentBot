#!/usr/bin/env python3
"""CodeArtifact shim for Robocorp deployment.

This script handles the requirements file and command execution
for Robocorp deployment with UV package manager.
"""

import argparse
import subprocess
import sys


def main():  # type: ignore[return]
    """Main entry point."""
    parser = argparse.ArgumentParser(description="CodeArtifact shim for UV")
    parser.add_argument("--requirements-file", required=True, help="Requirements file path")
    parser.add_argument("--command", required=True, help="Command to execute")
    args = parser.parse_args()
    # Install dependencies using UV
    try:
        subprocess.run(["uv", "sync", "--all-packages"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error installing dependencies: {e}")
        sys.exit(1)

    # Execute the command
    try:
        subprocess.run(args.command.split(), check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error executing command: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
