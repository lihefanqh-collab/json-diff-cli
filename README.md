# JSON Diff CLI

[![CI](https://github.com/lihefanqh-collab/json-diff-cli/actions/workflows/ci.yml/badge.svg)](https://github.com/lihefanqh-collab/json-diff-cli/actions/workflows/ci.yml)

[简体中文](README.zh-CN.md) · [MIT License](LICENSE) · [Changelog](CHANGELOG.md)

Compare nested JSON documents with readable, escaped JSON Pointer paths.

![Illustrative terminal output](docs/demo.svg)

## Install

Python 3.9+ is required. No third-party runtime dependencies.

```sh
git clone https://github.com/lihefanqh-collab/json-diff-cli.git
cd json-diff-cli
python -m pip install .
```

The package can also be installed in a virtual environment with:

```sh
python -m pip install "git+https://github.com/lihefanqh-collab/json-diff-cli.git"
```

This project is not currently published to PyPI.

## Usage

```sh
json-diff-cli old.json new.json
json-diff-cli old.json new.json --json
```

Without installation, run `python json_diff.py --help`.

### Ignore volatile fields

```sh
json-diff-cli old.json new.json --ignore-path /meta/timestamp --ignore-path /requestId
```

Ignored paths and their descendant changes are excluded; a changed ancestor is still reported. Use escaped JSON Pointer syntax (`~1` for `/`, `~0` for `~`). Duplicate JSON keys now cause an input error instead of silently losing data.

## Development and testing

```sh
python -m unittest discover -v
```

Arrays are compared by position. Integers and floats are distinct types. Output is a descriptive diff, not executable JSON Patch. Exit codes: 0 equal, 1 different, 2 invalid input.

## Contributing

Bug reports and focused pull requests are welcome. Please include a reproducible example and a test when possible.

If this tool saves you time, consider starring the repository.

## License

[MIT](LICENSE).
