<div align="center">

# Arguments Parser

**A small Python library that turns command line arguments into a command, its flags and its subcommands.**

![PyPI version](https://img.shields.io/pypi/v/arguments-parser)
![Python versions](https://img.shields.io/pypi/pyversions/arguments-parser)
![PyPI downloads](https://img.shields.io/pypi/dm/arguments-parser)
![CI](https://github.com/danny270793/PythonArgumentsParser/actions/workflows/tests.yml/badge.svg)
![GitHub repo size](https://img.shields.io/github/repo-size/danny270793/PythonArgumentsParser)
![GitHub code size in bytes](https://img.shields.io/github/languages/code-size/danny270793/PythonArgumentsParser)
![GitHub commit activity](https://img.shields.io/github/commit-activity/m/danny270793/PythonArgumentsParser)
![GitHub Downloads (all assets, all releases)](https://img.shields.io/github/downloads/danny270793/PythonArgumentsParser/total)
![GitHub License](https://img.shields.io/github/license/danny270793/PythonArgumentsParser)
![GitHub Tag](https://img.shields.io/github/v/tag/danny270793/PythonArgumentsParser)
![GitHub Release](https://img.shields.io/github/v/release/danny270793/PythonArgumentsParser)

</div>

---

Turn `python app.py remote add --name origin` into a command you can read:

```python
arguments = ArgumentsParser.parse()
arguments.command                     # 'remote'
arguments.subcommand.command          # 'add'
arguments.subcommand.flags['--name']  # 'origin'
```

It has no dependencies and needs Python 3.9 or later.

## Table of contents

- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [What you get back](#what-you-get-back)
- [Subcommands](#subcommands)
- [Good to know](#good-to-know)
- [Debugging](#debugging)
- [Releasing](#releasing)
- [Development](#development)
- [License](#license)
- [Follow me](#follow-me)

## Features

| | |
|---|---|
| 🧩 **Commands and subcommands** | Every word that is not a flag becomes a command, and the words after it become its subcommand. |
| 🏳️ **Flags with or without values** | `--port 8080`, `--port=8080` and bare `--verbose` are all read. |
| 🌳 **Plain result object** | `command`, `flags` and `subcommand`, plus `json()` for a dictionary you can print or store. |
| ✅ **Tested** | 75 unit tests, including an exhaustive check of short word sequences, run in CI on Python 3.9 to 3.14. |
| 📦 **No dependencies** | Only the standard library. |

## Installation

```sh
pip install arguments-parser
```

To install a copy from this repository, see [Development](#development).

## Usage


Create `app.py`:

```python
from arguments_parser import ArgumentsParser

arguments = ArgumentsParser.parse()  # reads sys.argv

if arguments is None:
    print('Usage: app.py <command> [flags]')
elif arguments.command == 'serve':
    port = arguments.flags.get('--port', '8000')
    verbose = '--verbose' in arguments.flags
    print(f'Serving on port {port}, verbose={verbose}')
else:
    print(f'Unknown command: {arguments.command}')
```

```sh
$ python app.py serve --port 8080 --verbose
Serving on port 8080, verbose=True
```

Flag names keep their `--` prefix. A flag without a value is stored as `None`, so check whether the key exists to know if it was passed.

## What you get back


`parse()` returns an object with `command`, `flags` and `subcommand`. Printing it shows them as JSON.

A flag can take its value after a space or after `=`:

```sh
$ python app.py build --output=dist
```

```json
{
    "command": "build",
    "flags": {
        "--output": "dist"
    },
    "subcommand": null
}
```

## Subcommands


Every extra word that is not a flag value becomes a subcommand, with its own flags:

```sh
$ python app.py remote add --name origin
```

```python
arguments.command                    # 'remote'
arguments.subcommand.command         # 'add'
arguments.subcommand.flags['--name'] # 'origin'
```

## Good to know


- A word right after a flag is read as that flag's value. In `remote --verbose add`, `add` is the value of `--verbose`, not a subcommand. Put flags that take no value at the end.
- `parse()` returns `None` when there is no command, for example with no arguments or with only `--help`.
- Only long flags (`--name`) are recognised. `-n` is read as a word.

## Debugging


Set `ArgumentsParser.DEBUG = True` before calling `parse()` to print each step.

## Releasing

Releases are automatic. You don't edit the version or the changelog by hand.

1. Merge your pull requests to `main`. Use Conventional Commits, for example `feat: add a flag` or `fix: keep = in flag values`. Those messages become the changelog.
2. release-please keeps a release pull request open. It bumps `__version__` and adds the changelog section.
3. Merge the release pull request. That creates the tag and the GitHub release.
4. The workflow runs the tests, builds the package and waits for approval in the `pypi` environment. Approve it, and the package is uploaded to PyPI.

## Development


The scripts in `scripts/` do the usual tasks. Run them from any folder:

| Script | What it does |
| --- | --- |
| `scripts/test.sh` | Runs the unit tests. |
| `scripts/build.sh` | Builds the source archive and the wheel into `dist/`. |
| `scripts/install-local.sh` | Installs the package into `.venv/`, the way a user would install it. |

To use the installed copy:

```sh
scripts/install-local.sh
source .venv/bin/activate
python -c "from arguments_parser import ArgumentsParser; print(ArgumentsParser.parse())"
```

The layout of the repository:

```text
arguments_parser/
    __init__.py   public name and version
    parser.py     the parser
    __main__.py   python -m arguments_parser
tests/            unit tests, one file per area
scripts/          test, build and install scripts
```

## License


MIT. See [license.md](license.md).

## Follow me

[![YouTube](https://img.shields.io/badge/YouTube-%23FF0000.svg?style=for-the-badge&logo=YouTube&logoColor=white)](https://www.youtube.com/channel/UC5MAQWU2s2VESTXaUo-ysgg)
[![GitHub](https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white)](https://www.github.com/danny270793/)
[![LinkedIn](https://img.shields.io/badge/linkedin-%230077B5.svg?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/danny270793)
[![Website](https://img.shields.io/badge/website-%23000000.svg?style=for-the-badge&logo=githubpages&logoColor=white)](https://danny270793.github.io/)
