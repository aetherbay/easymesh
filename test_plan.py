import json
import unittest
from pathlib import Path
from plan import plan, homepage


class PlannerTests(unittest.TestCase):
    def test_examples(self):
        files = list(Path(__file__).with_name("examples").glob("*.json"))
        self.assertEqual(len(files), 5)
        for path in files:
            data = json.loads(path.read_text())
            self.assertTrue(plan(data))
            self.assertIn("EasyMesh Home", homepage(data))

    def test_invalid(self):
        for service in ("mesh", "public-pull", "remote", "unknown"):
            with self.assertRaises(ValueError):
                plan(dict(nodes={"pc": []}, services={service: "pc"}))
        with self.assertRaises(ValueError):
            plan(dict(nodes={"pc": ["always", "reachable"]}, services={"mobile": "pc"}))
        with self.assertRaises(ValueError):
            homepage(dict(services={"home": "pc"}, links={"bad": "javascript:alert(1)"}))
