import unittest
from pathlib import Path

import yaml

from pipeline.county_index import FOOTPRINT_PROBLEMS

ROOT = Path(__file__).resolve().parents[1]
UNCHECKED = 1535  # lower this as older footprints are checked; never raise it


class FootprintProblem(unittest.TestCase):
    def test_every_model_says_whether_its_footprint_fits(self):
        loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
        unchecked = 0
        for index in sorted((ROOT / "models").glob("*/*/index.yaml")):
            for e in (yaml.load(index.read_text(), loader)["models"] or {}).values():
                if e["status"] not in ("finished", "held"): continue
                where, problem = f"{index.parent.name} {e['nrhpRefs']}", e.get("footprintProblem")
                self.assertIn(problem, FOOTPRINT_PROBLEMS, f"{where}: see models/INDEX_SCHEMA.md")
                if not e["gersId"]: self.assertNotIn(problem, ("none", "unchecked"), f"{where} has no footprint")
                unchecked += problem == "unchecked"
        self.assertLessEqual(unchecked, UNCHECKED, "new work must say whether the footprint fits, not `unchecked`")


if __name__ == "__main__":
    unittest.main()
