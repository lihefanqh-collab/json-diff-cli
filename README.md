# JSON Diff CLI

Compare nested JSON files without being distracted by object-key order. Reports added, removed and replaced values using escaped JSON Pointer paths.

## Quick start

Requires Python 3.9+; no third-party dependencies. Clone or download this repository, then run:

```sh
python json_diff.py old.json new.json
python json_diff.py old.json new.json --json
```

## Tests

```sh
python -m unittest discover -v
```

## Notes

Arrays are compared by position, not by edit distance. Integer and float values are treated as different types. Output is a descriptive diff, not an executable JSON Patch. Exit status: 0 equal, 1 different, 2 invalid input.
