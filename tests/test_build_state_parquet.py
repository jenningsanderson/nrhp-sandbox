import contextlib, hashlib, io, json, sys, tempfile, unittest
from pathlib import Path
from unittest import mock

import pyarrow.parquet as pq
import yaml

from pipeline import build_state_parquet

MATERIALS = {"text": "https://example.test/1.pdf"}
# Columns site/src/geoparquet/client.ts requests; a missing one breaks the map.
MAP_COLUMNS = {"gers_id", "nrhp_refs", "name", "state", "county", "city", "address", "status",
               "publishable", "lon", "lat", "height_m", "bbox", "model_blob", "model_format",
               "model_sha256", "model_bytes", "materials_json"}


class BuildStateParquet(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.county = self.root / "models/oregon/lane"

    def building(self, ref, output, refs=None, mkdir=True):
        """A sculpt script that writes its model to `output`, relative to the state."""
        d = self.county / ref; d.mkdir(parents=True)
        model = json.dumps({"model": ref, "accessors": [{"max": [3, 12.345, 3]}, {"max": [1, 9, 1]}],
                            "meshes": [{"primitives": [{"attributes": {"POSITION": i}} for i in (0, 1)]}]})
        body = "pass" if output is None else (
            f"p = Path(__file__).parents[2] / {output!r}; {'p.parent.mkdir(parents=True, exist_ok=True); ' if mkdir else ''}"
            f"p.write_text({model!r})")
        (d / "sculpt.py").write_text(f"from pathlib import Path\n{body}\n")
        return f"g{ref}", {"gersId": f"g{ref}", "nrhpRefs": refs or [ref], "status": "finished",
                           "web": [{"ref": ref, "name": ref, "lon": -123.0, "lat": 44.0, "materials": MATERIALS}]}

    def build(self, *buildings):
        (self.county / "index.yaml").write_text(yaml.safe_dump({"models": dict(buildings)}))
        out = self.root / "oregon.parquet"
        with mock.patch.object(sys, "argv", ["x", str(self.root / "models/oregon"), "--out", str(out)]), \
                contextlib.redirect_stdout(io.StringIO()) as out_text, contextlib.redirect_stderr(io.StringIO()) as err:
            build_state_parquet.main()
        self.status = err.getvalue()
        rows = {r["nrhp_ref"]: r for r in pq.read_table(out).to_pylist()}
        return rows, json.loads(out_text.getvalue())["skipped"]

    def test_finds_every_output_location(self):
        rows, skipped = self.build(self.building("1", "lane/1/candidate.gltf"),
                                   self.building("2", "lane/models-by-gers/g2.gltf"),
                                   self.building("3", "by-gers/g3/model.gltf"),
                                   self.building("4", "../../public/models/oregon/4.gltf", mkdir=False))
        self.assertEqual(skipped, [])
        for ref in "1234":
            self.assertIn(f'"model": "{ref}"'.encode(), rows[ref]["model_blob"])

    def test_height_is_measured_unless_the_index_has_one(self):
        measured, recorded = (self.building(r, f"lane/{r}/candidate.gltf") for r in "12")
        recorded[1]["web"][0]["total"] = 11.5
        rows, _ = self.build(measured, recorded)
        self.assertEqual([rows[r]["height_m"] for r in "12"], [12.35, 11.5])

    def test_ignores_a_model_left_by_an_earlier_run(self):
        b = self.building("1", "by-gers/g1/model.gltf"); gone = self.building("2", None)
        for old in ("lane/models-by-gers/g1.gltf", "by-gers/g2/model.gltf"):
            p = self.root / "models/oregon" / old; p.parent.mkdir(parents=True, exist_ok=True); p.write_text("stale")
        rows, skipped = self.build(b, gone)
        self.assertNotIn(b"stale", rows["1"]["model_blob"])
        self.assertEqual(skipped, ["2:sculpt-failed"])
        self.assertIn("skipped lane/2 2: ran, but wrote no model", self.status)
        self.assertIn("[2/2] lane: 1 built", self.status)

    def test_leaves_off_a_building_the_index_says_to(self):
        kept, off = (self.building(r, f"lane/{r}/candidate.gltf") for r in "12")
        off[1]["leaveOffMap"] = "nobody has confirmed the building"
        rows, skipped = self.build(kept, off)
        self.assertEqual((set(rows), skipped), ({"1"}, ["2:left-off-map"]))
        self.assertIn("nobody has confirmed the building", self.status)

    def test_has_the_columns_the_map_reads(self):
        rows, _ = self.build(self.building("1", "by-gers/g1/model.gltf", refs=["9", "1"]))
        row = rows["1"]
        self.assertLessEqual(MAP_COLUMNS, set(row))
        self.assertEqual(row["nrhp_refs"], ["1", "9"])   # the map labels a building by its first ref
        self.assertEqual(json.loads(row["materials_json"]), MATERIALS)
        provenance = json.loads(row["provenance_json"])
        self.assertEqual((provenance["index"], provenance["sculpt"]),
                         ("models/oregon/lane/index.yaml", "models/oregon/lane/1/sculpt.py"))
        self.assertEqual(row["model_sha256"], hashlib.sha256(row["model_blob"]).hexdigest())


if __name__ == "__main__":
    unittest.main()
