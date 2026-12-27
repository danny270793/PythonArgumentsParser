# Changelog

All notable changes to this project are written here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- Install and usage examples in the readme.
- Unit tests, run by GitHub Actions on every pull request and on `main`.
- `scripts/test.sh`, `scripts/build.sh` and `scripts/install-local.sh`.
- A workflow that publishes to PyPI when a version tag such as `v0.0.2` is pushed.

### Changed

- The readme has project badges, a table of contents, and a follow section with links to the website.
- The parser moved to `arguments_parser/parser.py`. `from arguments_parser import ArgumentsParser` still works.
- Running `python arguments_parser/__init__.py` directly no longer prints a demo. Use `python -m arguments_parser` instead.
- `pyproject.toml` declares the build backend, uses the SPDX `MIT` license string, and lists the package explicitly.
- The version is set in one place, `__version__` in `arguments_parser/__init__.py`. `pyproject.toml` reads it from there, and the release check compares the tag with it.
- Requires Python 3.9 or newer. Python 3.8 reached end-of-life in October 2024, and the build tool needs 3.9.
- Tests are split into files by area, and an exhaustive test checks every short word sequence against a model of the rules.
- Debug output is off by default. Set `ArgumentsParser.DEBUG = True` to turn it on.
- New author email and links to the `PythonArgumentsParser` repository.

### Fixed

- A value written with `=` keeps everything after the first `=`: `--query=a=b` now gives `a=b` instead of `a`.

## [0.0.1]

- First release on PyPI.
