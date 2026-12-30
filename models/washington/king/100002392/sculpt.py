#!/usr/bin/env python3
"""Lewis, Hannah, House (100002392), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2-story Spanish Colonial Revival stucco, irregular plan, arcaded porte-cochere from porch; Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS 647284e4-df90-48bd-99bf-8d14cea2ec68, plan 22.4x15.2 m, fill 0.55, azimuth 79.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 6.8 m, total 9 m. 2 stories; Overture h5.5 low eave 6.8 ridge 9.
Gaps: Text-only; tile roof inferred style."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'647284e4-df90-48bd-99bf-8d14cea2ec68','version':2,
  'outline':[[-122.3161972,47.6401429],[-122.3162938,47.6401423],[-122.3162945,47.6401855],[-122.3163469,47.6401851],[-122.3163465,47.640155],[-122.3164007,47.6401546],[-122.3164001,47.6401143],[-122.3164175,47.6401142],[-122.3164174,47.6401053],[-122.3164804,47.6401049],[-122.3164798,47.6400649],[-122.3164089,47.6400654],[-122.316409,47.6400697],[-122.3163797,47.6400699],[-122.3163795,47.6400515],[-122.3162897,47.6400521],[-122.3162899,47.6400669],[-122.3162047,47.6400674],[-122.3162052,47.6401047],[-122.3161966,47.6401047],[-122.3161972,47.6401429]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100002392', '647284e4-df90-48bd-99bf-8d14cea2ec68', 'Lewis, Hannah, House'
WALL, ROOF, ACCENT = (0.88, 0.82, 0.7, 1), (0.62, 0.36, 0.26, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 6.8, 9

def build():
    f = Frame(GERS, 79.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-8.09, 8.51, -4.59, 6.7, 6.8)  # main mass 16.6x11.3 m
    f.hip_roof(-8.09, 8.51, -4.59, 6.7, 6.8, 9, 3.61, over=0.35)
    f.hip_roof(-0.97, 8.03, -7.59, -4.59, 3.8, 4.9, 0.9, over=0.25)  # porch roof
    f.column(-0.67, -7.29, 0, 3.4, r=0.14)  # porch column
    f.column(3.53, -7.29, 0, 3.4, r=0.14)  # porch column
    f.column(7.73, -7.29, 0, 3.4, r=0.14)  # porch column
    f.chimney(-3.94, 2.75, 5.3, 9.8, w=0.85)
    f.arch([-8.09, -4.59], [8.51, -4.59], 0.1, 1.1, 0.95, 2.85)  # front floor 1
    f.arch([-8.09, -4.59], [8.51, -4.59], 0.3, 1.1, 0.95, 2.85)  # front floor 1
    f.arch([-8.09, -4.59], [8.51, -4.59], 0.7, 1.1, 0.95, 2.85)  # front floor 1
    f.arch([-8.09, -4.59], [8.51, -4.59], 0.9, 1.1, 0.95, 2.85)  # front floor 1
    f.arch([-8.09, -4.59], [8.51, -4.59], 0.1, 1.1, 4.35, 6.25)  # front floor 2
    f.arch([-8.09, -4.59], [8.51, -4.59], 0.3, 1.1, 4.35, 6.25)  # front floor 2
    f.arch([-8.09, -4.59], [8.51, -4.59], 0.5, 1.1, 4.35, 6.25)  # front floor 2
    f.arch([-8.09, -4.59], [8.51, -4.59], 0.7, 1.1, 4.35, 6.25)  # front floor 2
    f.arch([-8.09, -4.59], [8.51, -4.59], 0.9, 1.1, 4.35, 6.25)  # front floor 2
    f.arch([8.51, -4.59], [8.51, 6.7], 0.12, 1.1, 0.95, 2.85)  # side floor 1
    f.arch([8.51, -4.59], [8.51, 6.7], 0.38, 1.1, 0.95, 2.85)  # side floor 1
    f.arch([8.51, -4.59], [8.51, 6.7], 0.62, 1.1, 0.95, 2.85)  # side floor 1
    f.arch([8.51, -4.59], [8.51, 6.7], 0.88, 1.1, 0.95, 2.85)  # side floor 1
    f.arch([8.51, -4.59], [8.51, 6.7], 0.12, 1.1, 4.35, 6.25)  # side floor 2
    f.arch([8.51, -4.59], [8.51, 6.7], 0.38, 1.1, 4.35, 6.25)  # side floor 2
    f.arch([8.51, -4.59], [8.51, 6.7], 0.62, 1.1, 4.35, 6.25)  # side floor 2
    f.arch([8.51, -4.59], [8.51, 6.7], 0.88, 1.1, 4.35, 6.25)  # side floor 2
    f.arch([8.51, 6.7], [-8.09, 6.7], 0.12, 1.1, 0.95, 2.85)  # back floor 1
    f.arch([8.51, 6.7], [-8.09, 6.7], 0.38, 1.1, 0.95, 2.85)  # back floor 1
    f.arch([8.51, 6.7], [-8.09, 6.7], 0.62, 1.1, 0.95, 2.85)  # back floor 1
    f.arch([8.51, 6.7], [-8.09, 6.7], 0.88, 1.1, 0.95, 2.85)  # back floor 1
    f.arch([8.51, 6.7], [-8.09, 6.7], 0.12, 1.1, 4.35, 6.25)  # back floor 2
    f.arch([8.51, 6.7], [-8.09, 6.7], 0.38, 1.1, 4.35, 6.25)  # back floor 2
    f.arch([8.51, 6.7], [-8.09, 6.7], 0.62, 1.1, 4.35, 6.25)  # back floor 2
    f.arch([8.51, 6.7], [-8.09, 6.7], 0.88, 1.1, 4.35, 6.25)  # back floor 2
    f.arch([-8.09, 6.7], [-8.09, -4.59], 0.12, 1.1, 0.95, 2.85)  # other floor 1
    f.arch([-8.09, 6.7], [-8.09, -4.59], 0.38, 1.1, 0.95, 2.85)  # other floor 1
    f.arch([-8.09, 6.7], [-8.09, -4.59], 0.62, 1.1, 0.95, 2.85)  # other floor 1
    f.arch([-8.09, 6.7], [-8.09, -4.59], 0.88, 1.1, 0.95, 2.85)  # other floor 1
    f.arch([-8.09, 6.7], [-8.09, -4.59], 0.12, 1.1, 4.35, 6.25)  # other floor 2
    f.arch([-8.09, 6.7], [-8.09, -4.59], 0.38, 1.1, 4.35, 6.25)  # other floor 2
    f.arch([-8.09, 6.7], [-8.09, -4.59], 0.62, 1.1, 4.35, 6.25)  # other floor 2
    f.arch([-8.09, 6.7], [-8.09, -4.59], 0.88, 1.1, 4.35, 6.25)  # other floor 2
    f.door([-8.09, -4.59], [8.51, -4.59], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-8.09, -4.59], [8.51, -4.59], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-8.09, 8.51, -4.59, 6.7, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('stucco')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '2 stories; Overture h5.5 low eave 6.8 ridge 9.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; tile roof inferred style.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
