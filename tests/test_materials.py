import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class MaterialsTest(unittest.TestCase):
    def test_builders_set_metallic_factor(self):
        """glTF defaults metallicFactor to 1, which renders black on the map."""
        missing = []
        for root in ("pipeline", "models"):
            for path in (ROOT / root).rglob("*.py"):
                for m in re.finditer(r'"pbrMetallicRoughness"\s*:\s*\{(.*?)\}', path.read_text(), re.S):
                    if "metallicFactor" not in m[1]:
                        missing.append(str(path.relative_to(ROOT)))
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
