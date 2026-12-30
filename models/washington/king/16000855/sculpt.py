#!/usr/bin/env python3
"""Mount Baker Park Improvement Club Clubhouse (16000855), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2.5-story wood-frame Craftsman clubhouse shingle/weatherboard, front gambrel wing + lower rear gable wing, daylight basement; Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS 4c654177-c1b5-4e01-863e-da8503195dfa, plan 36.0x24.0 m, fill 0.6, azimuth 72.1 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 7 m, total 10.5 m. 2.5 stories; Overture h7 eave 7 ridge 10.5.
Gaps: Text-only; gambrel as gable approx."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'4c654177-c1b5-4e01-863e-da8503195dfa','version':2,
  'outline':[[-122.287916,47.5779502],[-122.288198,47.577946],[-122.2881933,47.5778015],[-122.2881631,47.577802],[-122.2881625,47.5777827],[-122.2881297,47.5777831],[-122.2881302,47.5777997],[-122.2879049,47.5778031],[-122.2879052,47.5778128],[-122.2877526,47.577815],[-122.2877568,47.5779438],[-122.2879157,47.5779414],[-122.287916,47.5779502]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '16000855', '4c654177-c1b5-4e01-863e-da8503195dfa', 'Mount Baker Park Improvement Club Clubhouse'
WALL, ROOF, ACCENT = (0.66, 0.56, 0.44, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 7, 10.5

def build():
    f = Frame(GERS, 72.1)  # u along principal facade azimuth, v depth
    f.walls_rect(-10.59, 17.32, -6.76, 11.87, 7)  # main mass 27.9x18.6 m
    f.gable_roof(-10.59, 17.32, -6.76, 11.87, 7, 10.5, axis="x", over=0.35)
    f.gable_roof(-3.63, 10.37, -9.36, -6.76, 4, 5.4, axis="y", over=0.25)  # porch roof
    f.column(-3.33, -9.06, 0, 3.6, r=0.14)  # porch column
    f.column(0.02, -9.06, 0, 3.6, r=0.14)  # porch column
    f.column(3.37, -9.06, 0, 3.6, r=0.14)  # porch column
    f.column(6.72, -9.06, 0, 3.6, r=0.14)  # porch column
    f.column(10.07, -9.06, 0, 3.6, r=0.14)  # porch column
    f.walls_rect(-6.63, -5.23, -4.21, -2.61, 8.5, h0=6.6)  # dormer
    f.gable_roof(-6.63, -5.23, -4.21, -2.61, 8.5, 9.3, axis="y", over=0.15)
    f.rect([-6.63, -4.21], [-5.23, -4.21], 0.5, 0.8, 7.1, 8.3)
    f.walls_rect(2.67, 4.07, -4.21, -2.61, 8.5, h0=6.6)  # dormer
    f.gable_roof(2.67, 4.07, -4.21, -2.61, 8.5, 9.3, axis="y", over=0.15)
    f.rect([2.67, -4.21], [4.07, -4.21], 0.5, 0.8, 7.1, 8.3)
    f.walls_rect(11.97, 13.37, -4.21, -2.61, 8.5, h0=6.6)  # dormer
    f.gable_roof(11.97, 13.37, -4.21, -2.61, 8.5, 9.3, axis="y", over=0.15)
    f.rect([11.97, -4.21], [13.37, -4.21], 0.5, 0.8, 7.1, 8.3)
    f.chimney(11.74, 4.42, 5.5, 11.4, w=0.85)
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.07, 1.5, 0.7, 1.78, mullions=1)  # front floor 1
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.21, 1.5, 0.7, 1.78, mullions=1)  # front floor 1
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.36, 1.5, 0.7, 1.78, mullions=1)  # front floor 1
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.64, 1.5, 0.7, 1.78, mullions=1)  # front floor 1
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.79, 1.5, 0.7, 1.78, mullions=1)  # front floor 1
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.93, 1.5, 0.7, 1.78, mullions=1)  # front floor 1
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.07, 1.5, 3.03, 4.12, mullions=1)  # front floor 2
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.21, 1.5, 3.03, 4.12, mullions=1)  # front floor 2
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.36, 1.5, 3.03, 4.12, mullions=1)  # front floor 2
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.5, 1.5, 3.03, 4.12, mullions=1)  # front floor 2
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.64, 1.5, 3.03, 4.12, mullions=1)  # front floor 2
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.79, 1.5, 3.03, 4.12, mullions=1)  # front floor 2
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.93, 1.5, 3.03, 4.12, mullions=1)  # front floor 2
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.07, 1.5, 5.37, 6.45, mullions=1)  # front floor 3
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.21, 1.5, 5.37, 6.45, mullions=1)  # front floor 3
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.36, 1.5, 5.37, 6.45, mullions=1)  # front floor 3
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.5, 1.5, 5.37, 6.45, mullions=1)  # front floor 3
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.64, 1.5, 5.37, 6.45, mullions=1)  # front floor 3
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.79, 1.5, 5.37, 6.45, mullions=1)  # front floor 3
    f.rect([-10.59, -6.76], [17.32, -6.76], 0.93, 1.5, 5.37, 6.45, mullions=1)  # front floor 3
    f.rect([17.32, -6.76], [17.32, 11.87], 0.1, 1.5, 0.7, 1.78, mullions=1)  # side floor 1
    f.rect([17.32, -6.76], [17.32, 11.87], 0.3, 1.5, 0.7, 1.78, mullions=1)  # side floor 1
    f.rect([17.32, -6.76], [17.32, 11.87], 0.5, 1.5, 0.7, 1.78, mullions=1)  # side floor 1
    f.rect([17.32, -6.76], [17.32, 11.87], 0.7, 1.5, 0.7, 1.78, mullions=1)  # side floor 1
    f.rect([17.32, -6.76], [17.32, 11.87], 0.9, 1.5, 0.7, 1.78, mullions=1)  # side floor 1
    f.rect([17.32, -6.76], [17.32, 11.87], 0.1, 1.5, 3.03, 4.12, mullions=1)  # side floor 2
    f.rect([17.32, -6.76], [17.32, 11.87], 0.3, 1.5, 3.03, 4.12, mullions=1)  # side floor 2
    f.rect([17.32, -6.76], [17.32, 11.87], 0.5, 1.5, 3.03, 4.12, mullions=1)  # side floor 2
    f.rect([17.32, -6.76], [17.32, 11.87], 0.7, 1.5, 3.03, 4.12, mullions=1)  # side floor 2
    f.rect([17.32, -6.76], [17.32, 11.87], 0.9, 1.5, 3.03, 4.12, mullions=1)  # side floor 2
    f.rect([17.32, -6.76], [17.32, 11.87], 0.1, 1.5, 5.37, 6.45, mullions=1)  # side floor 3
    f.rect([17.32, -6.76], [17.32, 11.87], 0.3, 1.5, 5.37, 6.45, mullions=1)  # side floor 3
    f.rect([17.32, -6.76], [17.32, 11.87], 0.5, 1.5, 5.37, 6.45, mullions=1)  # side floor 3
    f.rect([17.32, -6.76], [17.32, 11.87], 0.7, 1.5, 5.37, 6.45, mullions=1)  # side floor 3
    f.rect([17.32, -6.76], [17.32, 11.87], 0.9, 1.5, 5.37, 6.45, mullions=1)  # side floor 3
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.08, 1.5, 0.7, 1.78, mullions=1)  # back floor 1
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.25, 1.5, 0.7, 1.78, mullions=1)  # back floor 1
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.42, 1.5, 0.7, 1.78, mullions=1)  # back floor 1
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.58, 1.5, 0.7, 1.78, mullions=1)  # back floor 1
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.75, 1.5, 0.7, 1.78, mullions=1)  # back floor 1
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.92, 1.5, 0.7, 1.78, mullions=1)  # back floor 1
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.08, 1.5, 3.03, 4.12, mullions=1)  # back floor 2
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.25, 1.5, 3.03, 4.12, mullions=1)  # back floor 2
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.42, 1.5, 3.03, 4.12, mullions=1)  # back floor 2
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.58, 1.5, 3.03, 4.12, mullions=1)  # back floor 2
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.75, 1.5, 3.03, 4.12, mullions=1)  # back floor 2
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.92, 1.5, 3.03, 4.12, mullions=1)  # back floor 2
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.08, 1.5, 5.37, 6.45, mullions=1)  # back floor 3
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.25, 1.5, 5.37, 6.45, mullions=1)  # back floor 3
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.42, 1.5, 5.37, 6.45, mullions=1)  # back floor 3
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.58, 1.5, 5.37, 6.45, mullions=1)  # back floor 3
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.75, 1.5, 5.37, 6.45, mullions=1)  # back floor 3
    f.rect([17.32, 11.87], [-10.59, 11.87], 0.92, 1.5, 5.37, 6.45, mullions=1)  # back floor 3
    f.rect([-10.59, 11.87], [-10.59, -6.76], 0.1, 1.5, 0.7, 1.78, mullions=1)  # other floor 1
    f.rect([-10.59, 11.87], [-10.59, -6.76], 0.3, 1.5, 0.7, 1.78, mullions=1)  # other floor 1
    f.rect([-10.59, 11.87], [-10.59, -6.76], 0.5, 1.5, 0.7, 1.78, mullions=1)  # other floor 1
    f.rect([-10.59, 11.87], [-10.59, -6.76], 0.7, 1.5, 0.7, 1.78, mullions=1)  # other floor 1
    f.rect([-10.59, 11.87], [-10.59, -6.76], 0.9, 1.5, 0.7, 1.78, mullions=1)  # other floor 1
    f.rect([-10.59, 11.87], [-10.59, -6.76], 0.1, 1.5, 3.03, 4.12, mullions=1)  # other floor 2
    f.rect([-10.59, 11.87], [-10.59, -6.76], 0.3, 1.5, 3.03, 4.12, mullions=1)  # other floor 2
    f.rect([-10.59, 11.87], [-10.59, -6.76], 0.5, 1.5, 3.03, 4.12, mullions=1)  # other floor 2
    f.rect([-10.59, 11.87], [-10.59, -6.76], 0.7, 1.5, 3.03, 4.12, mullions=1)  # other floor 2
    f.rect([-10.59, 11.87], [-10.59, -6.76], 0.9, 1.5, 3.03, 4.12, mullions=1)  # other floor 2
    f.rect([-10.59, 11.87], [-10.59, -6.76], 0.1, 1.5, 5.37, 6.45, mullions=1)  # other floor 3
    f.rect([-10.59, 11.87], [-10.59, -6.76], 0.3, 1.5, 5.37, 6.45, mullions=1)  # other floor 3
    f.rect([-10.59, 11.87], [-10.59, -6.76], 0.5, 1.5, 5.37, 6.45, mullions=1)  # other floor 3
    f.rect([-10.59, 11.87], [-10.59, -6.76], 0.7, 1.5, 5.37, 6.45, mullions=1)  # other floor 3
    f.rect([-10.59, 11.87], [-10.59, -6.76], 0.9, 1.5, 5.37, 6.45, mullions=1)  # other floor 3
    f.door([-10.59, -6.76], [17.32, -6.76], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-10.59, -6.76], [17.32, -6.76], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-10.59, 17.32, -6.76, 11.87, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('wood')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '2.5 stories; Overture h7 eave 7 ridge 10.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; gambrel as gable approx.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
