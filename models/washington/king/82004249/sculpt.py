#!/usr/bin/env python3
"""Seattle Public Library (82004249), Seattle — individual manual sculpt.
Evidence read/seen: S7: Carnegie West Seattle red brick blond brick/buff terra-cotta, low hip roof brick parapet wide concrete stairs; Photo p1 viewed.
Footprint: Overture 2026-12-16.0 GERS 0ae24b0c-cc05-45b9-8d16-0a4260ef9a66, plan 32.8x19.4 m, fill 0.85, azimuth 0.3 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 6 m, total 8.7 m. 1 story+basement; Overture h8.7 eave 6 ridge 8.7.
Gaps: Stairs simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'0ae24b0c-cc05-45b9-8d16-0a4260ef9a66','version':3,
  'outline':[[-122.3846777,47.5828474],[-122.384829,47.5828473],[-122.3848324,47.5826977],[-122.3848357,47.5825525],[-122.3846975,47.582551],[-122.3846968,47.5825804],[-122.3846134,47.5825797],[-122.3846111,47.5826316],[-122.3845784,47.5826309],[-122.3845779,47.5826507],[-122.3845753,47.5827651],[-122.3846133,47.5827655],[-122.3846123,47.582809],[-122.384678,47.5828103],[-122.3846777,47.5828474]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004249', '0ae24b0c-cc05-45b9-8d16-0a4260ef9a66', 'Seattle Public Library'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 6, 8.7

def build():
    f = Frame(GERS, 0.3)  # u along principal facade azimuth, v depth
    f.walls_rect(-14.56, 15.65, -6.57, 11.34, 6)  # main mass 30.2x17.9 m
    f.hip_roof(-14.56, 15.65, -6.57, 11.34, 6, 8.7, 5.73, over=0.35)
    f.gable_roof(-4.46, 5.54, -9.57, -6.57, 5, 6.4, axis="y", over=0.25)  # porch roof
    f.column(-4.16, -9.27, 0, 4.6, r=0.14)  # porch column
    f.column(-1.02, -9.27, 0, 4.6, r=0.14)  # porch column
    f.column(2.11, -9.27, 0, 4.6, r=0.14)  # porch column
    f.column(5.24, -9.27, 0, 4.6, r=0.14)  # porch column
    f.rect([-14.56, -6.57], [15.65, -6.57], 0.06, 1.6, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-14.56, -6.57], [15.65, -6.57], 0.19, 1.6, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-14.56, -6.57], [15.65, -6.57], 0.31, 1.6, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-14.56, -6.57], [15.65, -6.57], 0.69, 1.6, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-14.56, -6.57], [15.65, -6.57], 0.81, 1.6, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-14.56, -6.57], [15.65, -6.57], 0.94, 1.6, 0.95, 2.45, mullions=1)  # front floor 1
    f.rect([-14.56, -6.57], [15.65, -6.57], 0.06, 1.6, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-14.56, -6.57], [15.65, -6.57], 0.19, 1.6, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-14.56, -6.57], [15.65, -6.57], 0.31, 1.6, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-14.56, -6.57], [15.65, -6.57], 0.44, 1.6, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-14.56, -6.57], [15.65, -6.57], 0.56, 1.6, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-14.56, -6.57], [15.65, -6.57], 0.69, 1.6, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-14.56, -6.57], [15.65, -6.57], 0.81, 1.6, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([-14.56, -6.57], [15.65, -6.57], 0.94, 1.6, 3.95, 5.45, mullions=1)  # front floor 2
    f.rect([15.65, -6.57], [15.65, 11.34], 0.1, 1.6, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([15.65, -6.57], [15.65, 11.34], 0.3, 1.6, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([15.65, -6.57], [15.65, 11.34], 0.5, 1.6, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([15.65, -6.57], [15.65, 11.34], 0.7, 1.6, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([15.65, -6.57], [15.65, 11.34], 0.9, 1.6, 0.95, 2.45, mullions=1)  # side floor 1
    f.rect([15.65, -6.57], [15.65, 11.34], 0.1, 1.6, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([15.65, -6.57], [15.65, 11.34], 0.3, 1.6, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([15.65, -6.57], [15.65, 11.34], 0.5, 1.6, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([15.65, -6.57], [15.65, 11.34], 0.7, 1.6, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([15.65, -6.57], [15.65, 11.34], 0.9, 1.6, 3.95, 5.45, mullions=1)  # side floor 2
    f.rect([15.65, 11.34], [-14.56, 11.34], 0.07, 1.6, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([15.65, 11.34], [-14.56, 11.34], 0.21, 1.6, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([15.65, 11.34], [-14.56, 11.34], 0.36, 1.6, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([15.65, 11.34], [-14.56, 11.34], 0.5, 1.6, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([15.65, 11.34], [-14.56, 11.34], 0.64, 1.6, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([15.65, 11.34], [-14.56, 11.34], 0.79, 1.6, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([15.65, 11.34], [-14.56, 11.34], 0.93, 1.6, 0.95, 2.45, mullions=1)  # back floor 1
    f.rect([15.65, 11.34], [-14.56, 11.34], 0.07, 1.6, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([15.65, 11.34], [-14.56, 11.34], 0.21, 1.6, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([15.65, 11.34], [-14.56, 11.34], 0.36, 1.6, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([15.65, 11.34], [-14.56, 11.34], 0.5, 1.6, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([15.65, 11.34], [-14.56, 11.34], 0.64, 1.6, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([15.65, 11.34], [-14.56, 11.34], 0.79, 1.6, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([15.65, 11.34], [-14.56, 11.34], 0.93, 1.6, 3.95, 5.45, mullions=1)  # back floor 2
    f.rect([-14.56, 11.34], [-14.56, -6.57], 0.1, 1.6, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-14.56, 11.34], [-14.56, -6.57], 0.3, 1.6, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-14.56, 11.34], [-14.56, -6.57], 0.5, 1.6, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-14.56, 11.34], [-14.56, -6.57], 0.7, 1.6, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-14.56, 11.34], [-14.56, -6.57], 0.9, 1.6, 0.95, 2.45, mullions=1)  # other floor 1
    f.rect([-14.56, 11.34], [-14.56, -6.57], 0.1, 1.6, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-14.56, 11.34], [-14.56, -6.57], 0.3, 1.6, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-14.56, 11.34], [-14.56, -6.57], 0.5, 1.6, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-14.56, 11.34], [-14.56, -6.57], 0.7, 1.6, 3.95, 5.45, mullions=1)  # other floor 2
    f.rect([-14.56, 11.34], [-14.56, -6.57], 0.9, 1.6, 3.95, 5.45, mullions=1)  # other floor 2
    f.door([-14.56, -6.57], [15.65, -6.57], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-14.56, -6.57], [15.65, -6.57], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-14.56, 15.65, -6.57, 11.34, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('brick')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '1 story+basement; Overture h8.7 eave 6 ridge 8.7.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Stairs simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
