"""Models as code: each building's sculpt.py, plus shared code in pipeline/, is all it takes to build it.

The lists below are older exceptions. They may only shrink: fix one, then delete its entry.
"""
import ast, re, unittest
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REF = re.compile(r"\d{8,9}")
IMPORT = re.compile(r"^\s*(?:from|import)\s+(?:pipeline\.)?(?:manual\.)?(\w+)", re.M)
READS_CONFLATION = re.compile(r"""/\s*f?["']conflation\b|\bopen\(\s*f?["']conflation\b|\bPath\(\s*f?["']conflation\b""")

# Shared builders that read footprints from conflation/, and how many scripts use each.
OLD_BUILDERS = {
    "_batch2_builder": 112,
    "_big_horn_builder": 4,
    "_carbon_builder": 2,
    "_flathead_churn_builder": 4,
    "_missoula_singles_builder": 11,
    "_oregon_builder": 1384,
    "_oregon_multnomah_builder": 20,
    "_rosebud_chouteau_builder": 6,
    "_tierc_batchc_builder": 8,
    "_tierc_t1_builder": 10,
    "_tierc_t2_builder": 9,
    "_tierc_t3_builder": 5,
    "_tierc_t4_builder": 9,
    "_tierc_t5_builder": 5,
}

# Scripts that don't yet say which version of their Overture footprint they were built on.
WITHOUT_VERSION = 3199

# Newer versions of scripts that never made it into models/.
STUCK = set("""
06000662 100002598 14000180 72001083 75001580 79002087 79002088 79002122 80003319 81000492 81000509
82001506 82003722 82003736 83002158 83002159 83002180 87000333 87000334 87000335 87000344 87000408
90000832 91000043 91000168 91001558 92001328 92001331 93000456 93001502 96000629 98000206 98000626
""".split())


@cache
def reading_modules(path):
    """Shared modules under pipeline/ that `path` imports, directly or not, and that read conflation/."""
    found = set()
    for name in set(IMPORT.findall(path.read_text())):
        for module in (ROOT / "pipeline/manual" / f"{name}.py", ROOT / "pipeline" / f"{name}.py"):
            if module.is_file() and module != path:
                found |= reading_modules(module)
                if READS_CONFLATION.search(module.read_text()): found.add(name)
    return frozenset(found)


class SelfContained(unittest.TestCase):
    def test_building_scripts_live_in_models(self):
        skip = {"models", ".venv", "node_modules", ".git"}
        stuck = {p.stem for top in ROOT.iterdir() if top.is_dir() and top.name not in skip
                 for p in top.rglob("*.py") if REF.fullmatch(p.stem)}
        self.assertEqual(stuck - STUCK, set(), "move these scripts to models/<state>/<county>/<ref>/sculpt.py")
        self.assertEqual(STUCK - stuck, set(), "no longer stuck: delete these from STUCK")

    def test_scripts_do_not_read_conflation(self):
        direct, used = [], Counter()
        for script in ROOT.glob("models/*/*/*/sculpt.py"):
            if READS_CONFLATION.search(script.read_text()): direct.append(str(script.relative_to(ROOT)))
            used.update(reading_modules(script))
        self.assertEqual(direct, [], "put the footprint in sculpt.py instead of reading conflation/")
        more = {m: n for m, n in used.items() if n > OLD_BUILDERS.get(m, 0)}
        self.assertEqual(more, {}, "new scripts use builders that read conflation/; put the footprint in sculpt.py")
        fewer = {m: used[m] for m, n in OLD_BUILDERS.items() if used[m] < n}
        self.assertEqual(fewer, {}, "fewer scripts use these now: lower the numbers in OLD_BUILDERS")

    def test_scripts_and_index_name_the_same_footprint_version(self):
        without = 0
        loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
        scripts = defaultdict(dict)
        for script in ROOT.glob("models/*/*/*/sculpt.py"):
            m = re.search(r"^FOOTPRINTS=(\[.*?^\])", script.read_text(), re.M | re.S)
            if m: scripts[script.parents[1]][script.parent.name] = ast.literal_eval(m[1])
            else: without += 1
        self.assertLessEqual(without, WITHOUT_VERSION, "new scripts need FOOTPRINTS with gersId, version and outline")
        for county, found in scripts.items():
            models = yaml.load((county / "index.yaml").read_text(), loader)["models"]
            for ref, footprints in found.items():
                with self.subTest(ref):
                    entry = models[footprints[0]["gersId"]]
                    self.assertIn(ref, map(str, entry["nrhpRefs"]))
                    self.assertEqual([{k: f[k] for k in ("gersId", "version")} for f in footprints], entry.get("overture"))


if __name__ == "__main__":
    unittest.main()
