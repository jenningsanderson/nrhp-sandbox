import contextlib, datetime, io, json, tempfile, unittest
from pathlib import Path
from unittest import mock

import pyarrow as pa, pyarrow.parquet as pq

from pipeline import publish_state_parquet as pub


class PublishStateParquet(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(); self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "montana.parquet"

    def write(self, states, geo=True):
        t = pa.table({"state": pa.array(states, pa.string())})
        pq.write_table(t.replace_schema_metadata({b"geo": b"{}"} if geo else None), self.path)

    def test_accepts_complete_state(self):
        self.write(["montana"] * 9)
        self.assertEqual(pub.check(self.path, "montana", 10), 9)

    def test_rejects_unpublishable_files(self):
        with self.assertRaisesRegex(SystemExit, "Build it first"):
            pub.check(self.path, "montana", 1)
        for states, geo, message in [(["montana", "oregon"], True, "expected only montana"),
                                     ([], True, "no rows"),
                                     (["montana"], False, "not a GeoParquet")]:
            self.write(states, geo)
            with self.subTest(message), self.assertRaisesRegex(SystemExit, message):
                pub.check(self.path, "montana", 1)

    def test_partial_state_needs_the_flag(self):
        self.write(["montana"] * 8)
        with self.assertRaisesRegex(SystemExit, "8 of montana's 10"):
            pub.check(self.path, "montana", 10)
        self.assertEqual(pub.check(self.path, "montana", 10, allow_partial=True), 8)

    def test_held_buildings_are_expected_only_with_a_location(self):
        county = self.path.parent / "lane"
        for ref in "1235":
            (county / ref).mkdir(parents=True); (county / ref / "sculpt.py").touch()
        (county / "index.yaml").write_text(
            "models:\n  a: {status: finished, nrhpRefs: ['1', '2']}\n"
            "  b: {status: held, nrhpRefs: ['3']}\n  c: {status: finished, nrhpRefs: ['1', '4']}\n"
            "  d: {status: held, nrhpRefs: ['5'], web: [{ref: '5', lon: -123.1, lat: 44.0}]}\n")
        self.assertEqual(pub.expected_rows(self.path.parent), 3)

    def test_uploads_only_under_the_state_and_versioned_first(self):
        calls = []

        class S3:
            def upload_file(self, path, bucket, key, ExtraArgs): calls.append((bucket, key, ExtraArgs))
            def copy_object(self, **k): calls.append((k["Bucket"], k["Key"], k))
            def put_object(self, **k): calls.append((k["Bucket"], k["Key"], k))

        self.write(["montana"])
        now = datetime.datetime(2026, 12, 29, tzinfo=datetime.timezone.utc)
        meta = pub.release(self.path, "montana", 1, now)
        pub.upload(S3(), self.path, "montana", meta)
        versioned = f"montana/v2026-12-29-{meta['sha256'][:8]}.parquet"
        self.assertEqual([c[1] for c in calls], [versioned, "montana/latest.parquet", "montana/latest.json",
                                                  "montana/latest-buildings.json"])
        self.assertEqual({c[0] for c in calls}, {"yetigeolabs-nrhp-usw2"})
        self.assertEqual(calls[1][2]["CopySource"]["Key"], versioned)
        self.assertIn("immutable", calls[0][2]["CacheControl"])
        self.assertEqual(json.loads(calls[2][2]["Body"])["url"], f"https://nrhp.yetigeolabs.com/{versioned}")

    def test_building_list_matches_the_file(self):
        t = pa.table({"state": ["montana"] * 3, "gers_id": ["b", "a", "c"], "lon": [1.0, 2.0, 3.0],
                      "model_blob": pa.array([b"x"] * 3, pa.binary())})
        pq.write_table(t.replace_schema_metadata({b"geo": b"{}"}), self.path)
        meta = pub.release(self.path, "montana", 3, datetime.datetime(2026, 12, 29, tzinfo=datetime.timezone.utc))
        listed = pub.building_list(self.path, meta)
        self.assertEqual([b["gers_id"] for b in listed["buildings"]], ["b", "a", "c"])  # file order
        self.assertNotIn("model_blob", listed["buildings"][0])
        self.assertEqual((listed["url"], listed["bytes"]), (meta["url"], self.path.stat().st_size))
        # The map reads exactly this many bytes from the end to get the footer.
        self.assertEqual(listed["footerBytes"], pq.read_metadata(self.path).serialized_size + 8)

    def test_states_come_from_the_files_in_the_bucket(self):
        s3 = mock.Mock(); s3.get_paginator.return_value.paginate.return_value = [
            {"Contents": [{"Key": k} for k in ("index.html", "assets/a.js", "wyoming/v1.parquet", "wyoming/latest.parquet")]},
            {"Contents": [{"Key": k} for k in ("montana/latest.parquet", "nevada/v1.parquet", "old/x/latest.parquet")]}, {}]
        with contextlib.redirect_stdout(io.StringIO()):
            pub.publish_states(s3)
        put = s3.put_object.call_args.kwargs
        self.assertEqual((put["Key"], json.loads(put["Body"])), ("states.json", {"states": ["montana", "wyoming"]}))

    def test_clears_only_the_states_latest_files(self):
        cloudfront = mock.Mock(); cloudfront.create_invalidation.return_value = {"Invalidation": {"Id": "I1"}}
        with contextlib.redirect_stdout(io.StringIO()):
            pub.clear_cache(cloudfront, "montana", {"version": "v1", "publishedAt": "now"})
        batch = cloudfront.create_invalidation.call_args.kwargs["InvalidationBatch"]
        self.assertEqual(batch["Paths"], {"Quantity": 4, "Items": [
            "/montana/latest.parquet", "/montana/latest.json", "/montana/latest-buildings.json",
            "/states.json"]})
        self.assertEqual(cloudfront.get_waiter.return_value.wait.call_args.kwargs["Id"], "I1")

    def test_help_prints(self):
        # An unescaped % in a help string breaks --help, and on Python 3.14 every run.
        out = io.StringIO()
        with mock.patch("sys.argv", ["publish-state-parquet", "--help"]), contextlib.redirect_stdout(out):
            with self.assertRaises(SystemExit) as e:
                pub.main()
        self.assertEqual(e.exception.code, 0)
        self.assertIn("under 90% of", " ".join(out.getvalue().split()))


if __name__ == "__main__":
    unittest.main()
