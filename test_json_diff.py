import unittest
from json_diff import diff

class Tests(unittest.TestCase):
    def test_order(self):
        self.assertEqual(diff({'a':1,'b':2}, {'b':2,'a':1}), [])
    def test_types(self):
        self.assertEqual(diff(True, 1)[0]['op'], 'replace')
    def test_pointer(self):
        self.assertEqual(diff({'a/b~':1}, {'a/b~':2})[0]['path'], '/a~1b~0')
    def test_arrays(self):
        self.assertEqual(diff([1], [1,2]), [{'op':'add','path':'/1','new':2}])
    def test_nested(self):
        self.assertEqual([r['op'] for r in diff({'a':1,'b':2}, {'a':3,'c':4})], ['replace','remove','add'])

    def test_ignore_subtree(self):
        from json_diff import ignore_changes
        changes = diff({'meta': {'time': 1}, 'metadata': 1}, {'meta': {'time': 2}, 'metadata': 2})
        self.assertEqual([r['path'] for r in ignore_changes(changes, ['/meta'])], ['/metadata'])
        self.assertEqual(ignore_changes(changes, ['']), [])

    def test_duplicate_keys(self):
        import json
        from json_diff import unique_object
        with self.assertRaises(ValueError):
            json.loads('{"x": 1, "x": 2}', object_pairs_hook=unique_object)

    def test_cli_ignored_exit_code(self):
        import tempfile, subprocess, sys
        from pathlib import Path
        with tempfile.TemporaryDirectory() as d:
            a, b = Path(d) / 'a.json', Path(d) / 'b.json'
            a.write_text('{"time": 1}', encoding='utf-8')
            b.write_text('{"time": 2}', encoding='utf-8')
            result = subprocess.run([sys.executable, '-m', 'json_diff', str(a), str(b), '--ignore-path', '/time', '--json'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0)
            self.assertEqual(result.stdout.strip(), '[]')
