#!/usr/bin/env python3
"""Hyde, Samuel, House (82004238), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2-story neo-classical frame pressed-brick veneer, portico with balcony/entablature, attic balustrade, carriage house excluded; Photo p1 viewed: tall column portico, pediment.
Footprint: Overture 2026-12-16.0 GERS 0268fa18-dc0c-497f-a973-9f7d1439a29c, plan 23.8x23.4 m, fill 0.56, azimuth 119.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8.5 m, total 10.5 m. 2 stories; Overture h7.2 low eave 8.5 total 10.5.
Gaps: Carriage house excluded."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'0268fa18-dc0c-497f-a973-9f7d1439a29c','version':2,
  'outline':[[-122.2844246,47.6317876],[-122.284429,47.6319461],[-122.2846056,47.6319439],[-122.2846038,47.6318776],[-122.2847159,47.6318761],[-122.2847144,47.631823],[-122.2846487,47.6318239],[-122.2846478,47.6317893],[-122.2845829,47.6317902],[-122.2845822,47.6317621],[-122.2844896,47.6317633],[-122.2844903,47.6317868],[-122.2844246,47.6317876]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004238', '0268fa18-dc0c-497f-a973-9f7d1439a29c', 'Hyde, Samuel, House'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8.5, 10.5

def build():
    f = Frame(GERS, 119.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-8.47, 9.35, -3.81, 13.67, 8.5)  # main mass 17.8x17.5 m
    f.hip_roof(-8.47, 9.35, -3.81, 13.67, 8.5, 10.5, 5.59, over=0.35)
    f.gable_roof(-5.56, 6.44, -7.01, -3.81, 8.5, 9.9, axis="y", over=0.25)  # porch roof
    f.column(-5.26, -6.71, 0, 8.1, r=0.14)  # porch column
    f.column(-1.46, -6.71, 0, 8.1, r=0.14)  # porch column
    f.column(2.34, -6.71, 0, 8.1, r=0.14)  # porch column
    f.column(6.14, -6.71, 0, 8.1, r=0.14)  # porch column
    f.chimney(5.79, 8.43, 7, 11.4, w=0.85)
    f.rect([-8.47, -3.81], [9.35, -3.81], 0.1, 1.4, 0.95, 3.7, mullions=1)  # front floor 1
    f.rect([-8.47, -3.81], [9.35, -3.81], 0.3, 1.4, 0.95, 3.7, mullions=1)  # front floor 1
    f.rect([-8.47, -3.81], [9.35, -3.81], 0.7, 1.4, 0.95, 3.7, mullions=1)  # front floor 1
    f.rect([-8.47, -3.81], [9.35, -3.81], 0.9, 1.4, 0.95, 3.7, mullions=1)  # front floor 1
    f.rect([-8.47, -3.81], [9.35, -3.81], 0.1, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-8.47, -3.81], [9.35, -3.81], 0.3, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-8.47, -3.81], [9.35, -3.81], 0.5, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-8.47, -3.81], [9.35, -3.81], 0.7, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-8.47, -3.81], [9.35, -3.81], 0.9, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([9.35, -3.81], [9.35, 13.67], 0.12, 1.4, 0.95, 3.7, mullions=1)  # side floor 1
    f.rect([9.35, -3.81], [9.35, 13.67], 0.38, 1.4, 0.95, 3.7, mullions=1)  # side floor 1
    f.rect([9.35, -3.81], [9.35, 13.67], 0.62, 1.4, 0.95, 3.7, mullions=1)  # side floor 1
    f.rect([9.35, -3.81], [9.35, 13.67], 0.88, 1.4, 0.95, 3.7, mullions=1)  # side floor 1
    f.rect([9.35, -3.81], [9.35, 13.67], 0.12, 1.4, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([9.35, -3.81], [9.35, 13.67], 0.38, 1.4, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([9.35, -3.81], [9.35, 13.67], 0.62, 1.4, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([9.35, -3.81], [9.35, 13.67], 0.88, 1.4, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([9.35, 13.67], [-8.47, 13.67], 0.12, 1.4, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([9.35, 13.67], [-8.47, 13.67], 0.38, 1.4, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([9.35, 13.67], [-8.47, 13.67], 0.62, 1.4, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([9.35, 13.67], [-8.47, 13.67], 0.88, 1.4, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([9.35, 13.67], [-8.47, 13.67], 0.12, 1.4, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([9.35, 13.67], [-8.47, 13.67], 0.38, 1.4, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([9.35, 13.67], [-8.47, 13.67], 0.62, 1.4, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([9.35, 13.67], [-8.47, 13.67], 0.88, 1.4, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([-8.47, 13.67], [-8.47, -3.81], 0.12, 1.4, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-8.47, 13.67], [-8.47, -3.81], 0.38, 1.4, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-8.47, 13.67], [-8.47, -3.81], 0.62, 1.4, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-8.47, 13.67], [-8.47, -3.81], 0.88, 1.4, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-8.47, 13.67], [-8.47, -3.81], 0.12, 1.4, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-8.47, 13.67], [-8.47, -3.81], 0.38, 1.4, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-8.47, 13.67], [-8.47, -3.81], 0.62, 1.4, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-8.47, 13.67], [-8.47, -3.81], 0.88, 1.4, 5.2, 7.95, mullions=1)  # other floor 2
    f.door([-8.47, -3.81], [9.35, -3.81], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-8.47, -3.81], [9.35, -3.81], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-8.47, 9.35, -3.81, 13.67, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories; Overture h7.2 low eave 8.5 total 10.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Carriage house excluded.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
