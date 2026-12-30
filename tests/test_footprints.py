import contextlib, io, json, tempfile, unittest
from pathlib import Path
from unittest import mock

import yaml
from shapely import MultiPolygon, Polygon

from pipeline import footprints


class Footprints(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name); self.fetched = []
        for state in ("montana", "washington"):
            for ref in "12":
                d = self.root / "models" / state / "c" / ref; d.mkdir(parents=True); (d / "sculpt.py").touch()
            (self.root / "models" / state / "c/index.yaml").write_text(yaml.safe_dump({"models": {
                f"g{r}": {"nrhpRefs": [r], "web": [{"lon": -112.0, "lat": 46.0}]} for r in "123"} | {None: {"nrhpRefs": ["1"]}}}))
        (self.root / "models/montana/c/footprints.json").write_text(json.dumps({"g1": "aa"}))

        def fetch(gers, points, release):
            self.fetched.append((sorted(gers), release))
            return [{"id": g, "geometry_wkb_hex": "bb"} for g in sorted(gers) if g != "gone"]
        for p in (mock.patch.object(footprints, "ROOT", self.root), mock.patch.object(footprints, "_fetch", fetch),
                  contextlib.redirect_stderr(io.StringIO())):
            p.__enter__(); self.addCleanup(p.__exit__, None, None, None)

    def cache(self, state):
        return json.loads((self.root / footprints.CACHES[state][0]).read_text())

    def test_fills_from_saved_then_overture(self):
        footprints.ensure("montana")
        self.assertEqual({b["id"]: b["geometry_wkb_hex"] for b in self.cache("montana")["buildings"]},
                         {"g1": "aa", "g2": "bb"})   # g3 has no sculpt script
        self.assertEqual(self.fetched, [(["g2"], "2026-11-18.0")])
        footprints.ensure("montana"); footprints.ensure("montana", "g2")
        self.assertEqual(len(self.fetched), 1)

    def test_washington_cache_is_a_list(self):
        footprints.ensure("washington")
        self.assertEqual([b["id"] for b in self.cache("washington")], ["g1", "g2"])

    def test_reads_rings_and_origin(self):
        square, triangle = Polygon([(0, 0), (4, 0), (4, 4), (0, 4)]), Polygon([(9, 9), (9, 8), (8, 8)])
        self.assertEqual(footprints.rings(square.wkb_hex), [list(square.exterior.coords)])
        self.assertEqual(footprints.origin(footprints.rings(square.wkb_hex)[0]), (1.6, 1.6))
        both = MultiPolygon([triangle, square])   # the more detailed part is the building
        self.assertEqual(footprints.rings(both.wkb_hex), footprints.rings(square.wkb_hex))

    def test_adds_one_building_and_keeps_the_rest(self):
        path = self.root / footprints.CACHES["montana"][0]; path.parent.mkdir(parents=True)
        path.write_text(json.dumps({"note": "mine", "buildings": [{"id": "x", "name": "kept"}]}))
        footprints.ensure("montana", "g2"); footprints.ensure("montana", "gone")
        self.assertEqual(self.cache("montana"), {"note": "mine", "buildings": [
            {"id": "x", "name": "kept"}, {"id": "g2", "geometry_wkb_hex": "bb"}]})

    def test_uses_newest_release_once_the_pinned_one_is_gone(self):
        self.assertEqual(footprints._pick_release("b", ["a", "b", "c"]), "b")
        self.assertEqual(footprints._pick_release("b", ["c", "d"]), "d")


if __name__ == "__main__":
    unittest.main()
