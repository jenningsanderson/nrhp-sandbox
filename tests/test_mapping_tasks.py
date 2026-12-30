import unittest

from pipeline.build_mapping_tasks import WHAT, PROBLEMS, distance, feature, problem, sort_out

RECORD = {"ResType": "building", "STATUS": "Listed", "RESNAME": "Troy Jail", "Address": "316 E. Yaak Ave.", "City": "Troy",
          "County": "Lincoln", "Is_NHL": None, "point": [-115.9, 48.46]}
BUILDING = {"id": "g", "sources": [{"dataset": "OpenStreetMap", "record_id": "w123@4"}]}


class MappingTasks(unittest.TestCase):
    def test_reads_our_notes(self):  # real notes, shortened
        for want, note in [
            ("another building", "MAJOR: matched Overture polygon is the Troy Fire Department building (21x42m, named 'Troy Fire Department' in Overture)"),
            ("too big", "MAJOR: ML footprint 66.1x39.4m merges whole downtown block, not this building."),
            ("too big", "Footprint 2093 m2 includes large south parish/school block merged with cruciform church; nomination church alone is far smaller"),
            ("too small", "Footprint 129m2/16.1x7.9m narrow slice of large 2.5st house with verandah/bay; fragment, needs rematch"),
            ("wrong shape", "Batch 2 independent review: footprint clearly wrong vs nomination; model sculpted but held"),
            (None, "Minor: footprint rectangle 42.9x15.6m rotated 34.4deg fits text/photos"),
            (None, "Footprint bbox 38.1x37.4m rotated -21deg, area 846m2 vs text 94x98ft=855m2: good"),
            (None, "Below judge pass bar mean 3.4; shipped quality noted"),
            (None, "Nomination text not digitized."), (None, None)]:
            with self.subTest(note): self.assertEqual(problem(note, "Troy Jail"), want)
        self.assertIsNone(problem("Overture polygon named 'Old Troy Jail' fits", "Troy Jail"))
        self.assertEqual(set(WHAT), {kind for kind, _ in PROBLEMS})

    def test_sorts_buildings(self):
        held = {"status": "held"}; unmatched = {"status": "unmatched"}
        self.assertEqual(sort_out(RECORD, None, None, [], None), ("draw", "nothing nearby"))
        self.assertEqual(sort_out(RECORD, unmatched, None, [80], None), ("draw", "nothing nearby"))
        self.assertEqual(sort_out(RECORD, unmatched, None, [10, 30], None), ("find", "several nearby"))
        self.assertEqual(sort_out(RECORD, held, "footprint merges the garage", [1], BUILDING), ("redraw", "too big"))
        self.assertEqual(sort_out(RECORD, held, "No defensible footprint in latest Overture", [], None), ("draw", "nothing nearby"))
        self.assertEqual(sort_out(RECORD, held, "Footprint wrong building", [1], BUILDING), ("find", "another building"))
        self.assertIsNone(sort_out(RECORD, held, "Below judge pass bar", [1], BUILDING))
        self.assertIsNone(sort_out(RECORD | {"ResType": "district"}, None, None, [], None))
        self.assertIsNone(sort_out(RECORD | {"STATUS": "Removed"}, None, None, [], None))

    def test_task_for_an_osm_outline(self):
        from shapely.geometry import box
        shape = box(-115.9, 48.46, -115.8999, 48.4601)
        f = feature("06001179", "montana", RECORD, "redraw", "too big", BUILDING | {"shape": shape})
        self.assertEqual((f["id"], f["geometry"]["type"]), ("nrhp-06001179", "Polygon"))
        self.assertEqual(f["properties"]["osm"], "https://www.openstreetmap.org/way/123")
        self.assertEqual(distance([-115.89995, 48.46005], shape), 0)
        self.assertAlmostEqual(distance([-115.89995, 48.4602], shape), 11.05, places=1)


if __name__ == "__main__":
    unittest.main()
