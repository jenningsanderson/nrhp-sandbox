"""Models as code: each building's sculpt.py, plus shared code in pipeline/, is all it takes to build it.

The lists below are older exceptions. They may only shrink: fix one, then delete its entry.
"""
import re, unittest
from collections import defaultdict
from functools import cache
from pathlib import Path

import yaml

from pipeline.footprints import declared

ROOT = Path(__file__).resolve().parents[1]
REF = re.compile(r"\d{8,9}")
IMPORT = re.compile(r"^\s*(?:from|import)\s+(?:pipeline\.)?(?:manual\.)?(\w+)", re.M)
READS_DATA = re.compile(r"""(/\s*|\bopen\(\s*|\bPath\(\s*)f?["'](conflation|\.cache-nrhp-match)\b""")

# Not tied to a footprint: a held record with no match, two old scripts that aren't in the index,
# and one that hands over to 72001083, which has the footprint of both.
WITHOUT_FOOTPRINT = {"02001686", "80004273", "95000380", "72001082"}


@cache
def reading_modules(path):
    """Shared modules under pipeline/ that `path` imports, directly or not, and that read conflation/ or a footprint cache."""
    found = set()
    for name in set(IMPORT.findall(path.read_text())):
        for module in (ROOT / "pipeline/manual" / f"{name}.py", ROOT / "pipeline" / f"{name}.py"):
            if module.is_file() and module != path:
                found |= reading_modules(module)
                if READS_DATA.search(module.read_text()): found.add(name)
    return frozenset(found)


class SelfContained(unittest.TestCase):
    def test_building_scripts_live_in_models(self):
        skip = {"models", ".venv", "node_modules", ".git"}
        stuck = {p.stem for top in ROOT.iterdir() if top.is_dir() and top.name not in skip
                 for p in top.rglob("*.py") if REF.fullmatch(p.stem)}
        self.assertEqual(stuck, set(), "move these scripts to models/<state>/<county>/<ref>/sculpt.py")

    def test_scripts_do_not_read_footprints_from_files(self):
        for script in ROOT.glob("models/*/*/*/sculpt.py"):
            with self.subTest(script.parent.name):
                self.assertIsNone(READS_DATA.search(script.read_text()), "put the footprint in sculpt.py instead")
                self.assertEqual(reading_modules(script), frozenset(), "a shared module it uses reads conflation/ or a cache")

    def test_scripts_create_the_rounds_folder_they_write_to(self):
        # git ignores rounds/, so it's missing in a fresh clone and on GitHub
        uses = re.compile(r'/ *["\']rounds["\']')
        broken = {s.parent.name for s in ROOT.glob("models/*/*/*/sculpt.py") if uses.search(t := s.read_text()) and "mkdir" not in t}
        self.assertEqual(broken, set(), 'add (HERE/"rounds").mkdir(exist_ok=True) before writing')

    def test_scripts_and_index_name_the_same_footprint_version(self):
        without = set()
        loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
        scripts = defaultdict(dict)
        for script in ROOT.glob("models/*/*/*/sculpt.py"):
            footprints = declared(script.read_text())
            if footprints: scripts[script.parents[1]][script.parent.name] = footprints
            else: without.add(script.parent.name)
        for index in ROOT.glob("models/*/*/index.yaml"):  # a building that's gone has no footprint to declare
            for e in (yaml.load(index.read_text(), loader)["models"] or {}).values():
                if e.get("footprintProblem") == "demolished" and not e["gersId"]: without -= set(map(str, e["nrhpRefs"]))
        self.assertEqual(without - WITHOUT_FOOTPRINT, set(), "these need FOOTPRINTS with gersId, version and outline")
        for county, found in scripts.items():
            models = yaml.load((county / "index.yaml").read_text(), loader)["models"]
            for ref, footprints in found.items():
                with self.subTest(ref):
                    entries = [e for e in models.values() if ref in map(str, e.get("nrhpRefs") or [])]
                    self.assertIn(footprints[0]["gersId"], [e.get("gersId") for e in entries])
                    pairs = lambda fs: {(f["gersId"], f["version"]) for f in fs}
                    # buildings that share an entry have a script each, and the entry lists the footprints of them all
                    refs = {str(r) for e in entries for r in e["nrhpRefs"]} & set(found)
                    self.assertEqual({p for r in refs for p in pairs(found[r])}, pairs(f for e in entries for f in e.get("overture") or []))


if __name__ == "__main__":
    unittest.main()
