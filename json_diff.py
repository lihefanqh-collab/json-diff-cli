"""Compare JSON documents using JSON Pointer paths."""
import argparse
import json
from pathlib import Path


def pointer(path, key):
    return path + '/' + str(key).replace('~', '~0').replace('/', '~1')


def diff(old, new, path=''):
    if type(old) is not type(new):
        return [{'op': 'replace', 'path': path, 'old': old, 'new': new}]
    if isinstance(old, dict):
        changes = []
        for k in sorted(old.keys() | new.keys()):
            p = pointer(path, k)
            if k not in new:
                changes.append({'op': 'remove', 'path': p, 'old': old[k]})
            elif k not in old:
                changes.append({'op': 'add', 'path': p, 'new': new[k]})
            else:
                changes.extend(diff(old[k], new[k], p))
        return changes
    if isinstance(old, list):
        changes = []
        for i in range(max(len(old), len(new))):
            p = pointer(path, i)
            if i >= len(old):
                changes.append({'op': 'add', 'path': p, 'new': new[i]})
            elif i >= len(new):
                changes.append({'op': 'remove', 'path': p, 'old': old[i]})
            else:
                changes.extend(diff(old[i], new[i], p))
        return changes
    return [] if old == new else [{'op': 'replace', 'path': path, 'old': old, 'new': new}]


def reject_constant(value):
    raise ValueError(f'Invalid JSON constant: {value}')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('old', type=Path)
    p.add_argument('new', type=Path)
    p.add_argument('--json', action='store_true')
    a = p.parse_args()
    try:
        changes = diff(*(json.loads(f.read_text(encoding='utf-8'), parse_constant=reject_constant) for f in (a.old, a.new)))
    except (OSError, ValueError) as e:
        p.exit(2, f'{e}\n')
    if a.json:
        print(json.dumps(changes, indent=2, ensure_ascii=True))
    else:
        for change in changes:
            print(f"{change['op']:>7} {change['path'] or '(root)'}: {json.dumps({k:v for k,v in change.items() if k in ('old','new')})}")
        print(f'{len(changes)} change(s)')
    return int(bool(changes))


if __name__ == '__main__':
    raise SystemExit(main())
