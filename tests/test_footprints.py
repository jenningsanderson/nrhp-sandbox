import unittest

from pipeline import footprints
from pipeline.check_footprints import compare, recorded


class Footprints(unittest.TestCase):
    def setUp(self):
        self.addCleanup(footprints.use, [])
        footprints.use([{"gersId": "a", "version": 2, "outline": [[10, 0], [10.001, 0], [10.001, 0.001], [10, 0]]},
                        {"gersId": "b", "version": 1, "outline": [[1, 1], [2, 1], [2, 2], [1, 1]]}], name="Barn")

    def test_main_footprint_and_lookup(self):
        self.assertEqual(footprints.get()["gersId"], "a")
        self.assertEqual(footprints.ring("b"), [(1, 1), (2, 1), (2, 2)])
        self.assertEqual(footprints.record("123")["name"], "Barn")

    def test_metres_are_centred(self):
        pts = footprints.metres()
        self.assertAlmostEqual(sum(p[0] for p in pts), 0); self.assertAlmostEqual(sum(p[1] for p in pts), 0)
        self.assertAlmostEqual(pts[1][0] - pts[0][0], 111.32, places=3)

    def test_must_be_declared(self):
        footprints.use([])
        with self.assertRaisesRegex(RuntimeError, "footprints.use"): footprints.get()

    def test_declared_accepts_any_layout(self):
        want = [{"gersId": "a", "version": 1, "outline": [[1, 2], [3, 4]]}]
        for text in ("FOOTPRINTS=[\n {'gersId':'a','version':1,\n  'outline':[[1,2],[3,4]]},\n]\n",
                     'FOOTPRINTS = [{"gersId": "a", "version": 1,\n "outline": [[1, 2],\n [3, 4]]}]  # main\nX=[1]\n'):
            self.assertEqual(footprints.declared("import math\n" + text + "footprints.use(FOOTPRINTS)\n"), want)
        self.assertIsNone(footprints.declared("X=[1]\n"))

    def test_lists_changed_and_missing_buildings(self):
        changed, gone = compare({"a": {"version": 1}, "b": {"version": 2}, "c": {"version": 1}}, {"a": 1, "b": 3})
        self.assertEqual((changed, list(gone)), ({"b": {"version": 2, "now": 3}}, ["c"]))

    def test_reads_versions_from_scripts(self):
        self.assertGreater(len(recorded(["montana"])), 800)


if __name__ == "__main__":
    unittest.main()
