import base64
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from pipeline.build_sculpting_package import build_package

SCRIPT = '''from pathlib import Path
Path(__file__).with_name("candidate.gltf").write_text({!r})
'''


def gltf(height):
    """A one-triangle model; `height` makes each round different."""
    return json.dumps({
        "asset": {"version": "2.0"},
        "buffers": [{"byteLength": 4, "uri": "data:;base64," + base64.b64encode(b"abcd").decode()}],
        "accessors": [{"count": 3, "min": [0, 0, 0], "max": [1, height, 1]}],
        "meshes": [{"primitives": [{"attributes": {"POSITION": 0}}]}],
    })


class SavedRoundsTest(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp()) / "00000001"
        (self.dir / "rounds").mkdir(parents=True)
        self.addCleanup(shutil.rmtree, self.dir.parent)

    def save(self, *stages, final):
        for n in stages:
            (self.dir / f"rounds/stage-{n}.gltf").write_text(gltf(n))
        (self.dir / "sculpt.py").write_text(SCRIPT.format(gltf(final)))

    def test_package_shows_every_saved_round_and_the_judge_gate(self):
        self.save(1, 2, 3, 5, 10, final=10)
        pkg = build_package(self.dir)
        heights = [pkg["blobs"][s["blob"]]["heightM"] for s in pkg["stages"]]
        self.assertEqual([s["stage"] for s in pkg["stages"]], [1, 2, 3, 4, 5, 10])
        self.assertEqual(heights, [1, 2, 3, 3, 5, 10])
        self.assertEqual(len(list((self.dir / "stages").glob("*.glb"))), 5)

    def test_fails_when_sculpt_does_not_build_the_last_round(self):
        self.save(1, 2, 3, final=2)
        with self.assertRaisesRegex(RuntimeError, "does not build rounds/stage-3"):
            build_package(self.dir)

    def test_clean_script_without_rounds_shows_its_final_model(self):
        self.save(final=3)
        pkg = build_package(self.dir)
        self.assertEqual({s["blob"] for s in pkg["stages"]}, {0})


if __name__ == "__main__":
    unittest.main()
