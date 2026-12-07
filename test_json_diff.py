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
