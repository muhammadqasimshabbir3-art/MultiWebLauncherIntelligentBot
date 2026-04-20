#!/bin/bash
# CodeArtifact shim script for Robocorp

set -e

REQUIREMENTS_FILE=$1
COMMAND=$2

# Install dependencies using UV
uv sync --all-packages

# Execute the command
eval "$COMMAND"

