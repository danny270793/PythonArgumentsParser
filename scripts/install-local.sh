#!/usr/bin/env bash
# Installs the package into .venv/ on this machine, the same way a user would install it.
#
# Usage: scripts/install-local.sh
#
# After it finishes, use the package with:
#   source .venv/bin/activate
#   python -c "from arguments_parser import ArgumentsParser; print(ArgumentsParser._parse(['serve']).json())"
#
# A regular (non-editable) install is used on purpose: it copies the package into the
# environment, so the result matches what a PyPI user gets.

set -euo pipefail

cd "$(dirname "$0")/.."

if [ ! -x .venv/bin/python ]; then
  python3 -m venv .venv
fi
.venv/bin/python -m pip install --quiet --upgrade pip
.venv/bin/python -m pip install --quiet --force-reinstall .

# Run the check from inside .venv, so the repository copy cannot shadow the installed one.
(cd .venv && ./bin/python -c "import arguments_parser, sys; print('installed arguments_parser', arguments_parser.__version__, 'from', arguments_parser.__file__, '(python', sys.version.split()[0] + ')')")
