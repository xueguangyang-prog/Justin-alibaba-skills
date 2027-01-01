import importlib.util
import unittest
from unittest.mock import patch
from pathlib import Path
p=Path(__file__).resolve().parents[1]/"runner.py"
spec=importlib.util.spec_from_file_location("runner",p)
runner=importlib.util.module_from_spec(spec); spec.loader.exec_module(runner)
class RunnerTests(unittest.TestCase):
    def test_google_suggestions(self):
        self.assertEqual(runner.parse_google_suggest(["q",["a","b"]]),["a","b"])
    def test_bad_google_payload(self):
        self.assertEqual(runner.parse_google_suggest({"bad":1}),[])
    def test_unique(self):
        self.assertEqual(runner.unique([" BMW M4 ","bmw  m4","BMW M4 forged"]),["BMW M4","BMW M4 forged"])
    def test_provenance_not_collapsed(self):
        rows=[{"keyword":"BMW M4","source_type":"user_input"},{"keyword":"BMW M4","source_type":"observed_autocomplete"}]
        self.assertEqual(len(runner.dedupe_rows(rows)),2)
    def test_autocomplete_expands_recursively_with_query_budget(self):
        payloads = {
            "seed": ["seed a", "seed b"],
            "seed a": ["seed a wheels"],
            "seed b": ["seed b wheels"],
            "seed a wheels": [],
            "seed b wheels": []
        }
        def fake_request(url, **kwargs):
            import urllib.parse
            query=urllib.parse.parse_qs(urllib.parse.urlparse(url).query)["q"][0]
            return [query,payloads.get(query,[])]
        with patch.object(runner,"request_json",side_effect=fake_request), patch.object(runner.time,"sleep"):
            rows,status,warnings,stats=runner.google_autocomplete(["seed"],"en","US",5)
        self.assertEqual(status,"completed")
        self.assertEqual(stats["queries_executed"],5)
        self.assertGreaterEqual(len(stats["rounds"]),3)
        self.assertTrue(any(x["source_type"]=="observed_autocomplete" for x in rows))
if __name__=="__main__": unittest.main()
