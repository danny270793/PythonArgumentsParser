# Changelog

All notable changes to this project are written here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- Install and usage examples in the readme.
- Unit tests, run by GitHub Actions on every pull request and on `main`.

### Changed

- Debug output is off by default. Set `ArgumentsParser.DEBUG = True` to turn it on.
- New author email and links to the `PythonArgumentsParser` repository.

### Fixed

- A value written with `=` keeps everything after the first `=`: `--query=a=b` now gives `a=b` instead of `a`.

## [0.0.1]

- First release on PyPI.
