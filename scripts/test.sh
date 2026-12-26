#!/usr/bin/env bash
# Runs the unit tests from the repository root.
#
# Usage: scripts/test.sh
#
# The script changes to the repository root first, so it works from any folder.
# It uses python3 from the current environment and needs no packages beyond the standard library.

set -euo pipefail

cd "$(dirname "$0")/.."

python3 -m unittest discover -s tests -v
