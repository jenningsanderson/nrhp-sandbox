import unittest

from pipeline.build_mapping_tasks import FIND, REDRAW, distance, feature, sort_out
from pipeline.county_index import FOOTPRINT_PROBLEMS

RECORD = {"ResType": "building", "STATUS": "Listed", "RESNAME": "Troy Jail", "Address": "316 E. Yaak Ave.", "City": "Troy",
          "County": "Lincoln", "Is_NHL": None, "point": [-115.9, 48.46]}
BUILDING = {"id": "g", "sources": [{"dataset": "OpenStreetMap", "record_id": "w123@4"}]}


class MappingTasks(unittest.TestCase):
    def test_sorts_buildings(self):
        entry = lambda problem, status="finished": {"status": status, "footprintProblem": problem}
        sort = lambda e, near=(1,), footprint=BUILDING, **record: sort_out(RECORD | record, e, near, footprint)
        self.assertEqual(sort(None, [], None), ("draw", "nothing-nearby"))
        self.assertEqual(sort({"status": "unmatched"}, [80], None), ("draw", "nothing-nearby"))
        self.assertEqual(sort({"status": "unmatched"}, [10, 30], None), ("find", "several-nearby"))
        self.assertEqual(sort(entry("missing", "held"), [], None), ("draw", "nothing-nearby"))
        self.assertEqual(sort(entry("too-big")), ("redraw", "too-big"))
        self.assertEqual(sort(entry("wrong-building", "held")), ("find", "wrong-building"))
        self.assertEqual(sort(entry("too-big"), [], None), ("draw", "nothing-nearby"))  # its outline is gone
        for problem in ("none", "unchecked", "demolished", "one-of-several"): self.assertIsNone(sort(entry(problem)), problem)
        self.assertIsNone(sort({"status": "queued"}))
        self.assertIsNone(sort(None, ResType="district"))
        self.assertIsNone(sort(None, STATUS="Removed"))
        self.assertLessEqual(set(REDRAW) | set(FIND), set(FOOTPRINT_PROBLEMS))

    def test_task_for_an_osm_outline(self):
        from shapely.geometry import box
        shape = box(-115.9, 48.46, -115.8999, 48.4601)
        f = feature("06001179", "montana", RECORD, "redraw", "too-big", BUILDING | {"shape": shape})
        self.assertEqual((f["id"], f["geometry"]["type"]), ("nrhp-06001179", "Polygon"))
        self.assertEqual(f["properties"]["osm"], "https://www.openstreetmap.org/way/123")
        self.assertEqual(distance([-115.89995, 48.46005], shape), 0)
        self.assertAlmostEqual(distance([-115.89995, 48.4602], shape), 11.05, places=1)


if __name__ == "__main__":
    unittest.main()
