# Created and owned by Shoukhin.
import unittest
from core import fingerprint,summarize
def t(name="demo",schema=None,**kw):return dict(name=name,inputSchema={"type":"object"} if schema is None else schema,**kw)
class Tests(unittest.TestCase):
    def test_hash(self):self.assertEqual(len(fingerprint({"type":"object"})),64)
    def test_order(self):self.assertEqual(fingerprint({"a":1,"b":2}),fingerprint({"b":2,"a":1}))
    def test_diff(self):self.assertNotEqual(fingerprint({"type":"object"}),fingerprint({"type":"array"}))
    def test_missing_output(self):self.assertIsNone(summarize([t()])["tools"][0]["output_sha256"])
    def test_hints(self):self.assertTrue(summarize([t(annotations={"readOnlyHint":True})])["tools"][0]["declared_read_only"])
    def test_sorted(self):self.assertEqual([x["name"] for x in summarize([t("b"),t("a")])["tools"]],["a","b"])
    def test_duplicate(self):
        with self.assertRaises(ValueError):summarize([t(),t()])
    def test_invalid(self):
        with self.assertRaises(ValueError):summarize([t(schema=[])])
        with self.assertRaises(ValueError):summarize([t(annotations={"readOnlyHint":1})])
