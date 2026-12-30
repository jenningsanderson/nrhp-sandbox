#!/usr/bin/env python3
"""Globe Building, Beebe Building and Hotel Cecil (82004235), Seattle — individual manual sculpt.
Evidence read/seen: S7: tan pressed brick, storefront zone, 2-story body paired windows, arcaded 4th story round arches, ivory terra-cotta neoclassical detail, entablature; Photo p1 viewed under renovation.
Footprint: Overture 2026-12-16.0 GERS dd5574ce-312f-4453-b49a-d7e314d552b5, plan 35.4x21.1 m, fill 0.75, azimuth 64.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 17 m, total 19 m. 4 stories; Overture h32.7/floors4 slope, eave 17 total 19.
Gaps: Three-building complex modelled as matched block."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'dd5574ce-312f-4453-b49a-d7e314d552b5','version':1,
  'outline':[[-122.3371379,47.604881],[-122.3370913,47.6048308],[-122.3369376,47.604895],[-122.336936,47.6049081],[-122.3369735,47.6049099],[-122.3369877,47.6049265],[-122.3369841,47.604942],[-122.336915,47.6049704],[-122.336891,47.6049652],[-122.3368815,47.6049513],[-122.3368891,47.6049364],[-122.3368754,47.604921],[-122.336709,47.6049906],[-122.3368356,47.6051282],[-122.3372183,47.6049694],[-122.3371735,47.6049202],[-122.3371379,47.604881]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004235', 'dd5574ce-312f-4453-b49a-d7e314d552b5', 'Globe Building, Beebe Building and Hotel Cecil'
WALL, ROOF, ACCENT = (0.74, 0.62, 0.47, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 17, 19

def build():
    f = Frame(GERS, 64.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-13.33, 17.32, -5.31, 12.99, 17)  # main mass 30.6x18.3 m
    f.flat_roof(-13.33, 17.32, -5.31, 12.99, 17.12)
    f.rect([-13.33, -5.31], [17.32, -5.31], 0.06, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-13.33, -5.31], [17.32, -5.31], 0.19, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-13.33, -5.31], [17.32, -5.31], 0.31, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-13.33, -5.31], [17.32, -5.31], 0.44, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-13.33, -5.31], [17.32, -5.31], 0.56, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-13.33, -5.31], [17.32, -5.31], 0.69, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-13.33, -5.31], [17.32, -5.31], 0.81, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-13.33, -5.31], [17.32, -5.31], 0.94, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.06, 1.1, 5.2, 7.95)  # front floor 2
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.19, 1.1, 5.2, 7.95)  # front floor 2
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.31, 1.1, 5.2, 7.95)  # front floor 2
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.44, 1.1, 5.2, 7.95)  # front floor 2
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.56, 1.1, 5.2, 7.95)  # front floor 2
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.69, 1.1, 5.2, 7.95)  # front floor 2
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.81, 1.1, 5.2, 7.95)  # front floor 2
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.94, 1.1, 5.2, 7.95)  # front floor 2
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.06, 1.1, 9.45, 12.2)  # front floor 3
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.19, 1.1, 9.45, 12.2)  # front floor 3
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.31, 1.1, 9.45, 12.2)  # front floor 3
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.44, 1.1, 9.45, 12.2)  # front floor 3
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.56, 1.1, 9.45, 12.2)  # front floor 3
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.69, 1.1, 9.45, 12.2)  # front floor 3
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.81, 1.1, 9.45, 12.2)  # front floor 3
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.94, 1.1, 9.45, 12.2)  # front floor 3
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.06, 1.1, 13.7, 16.45)  # front floor 4
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.19, 1.1, 13.7, 16.45)  # front floor 4
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.31, 1.1, 13.7, 16.45)  # front floor 4
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.44, 1.1, 13.7, 16.45)  # front floor 4
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.56, 1.1, 13.7, 16.45)  # front floor 4
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.69, 1.1, 13.7, 16.45)  # front floor 4
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.81, 1.1, 13.7, 16.45)  # front floor 4
    f.arch([-13.33, -5.31], [17.32, -5.31], 0.94, 1.1, 13.7, 16.45)  # front floor 4
    f.rect([17.32, -5.31], [17.32, 12.99], 0.1, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([17.32, -5.31], [17.32, 12.99], 0.3, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([17.32, -5.31], [17.32, 12.99], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([17.32, -5.31], [17.32, 12.99], 0.7, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([17.32, -5.31], [17.32, 12.99], 0.9, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.arch([17.32, -5.31], [17.32, 12.99], 0.1, 1.1, 5.2, 7.95)  # side floor 2
    f.arch([17.32, -5.31], [17.32, 12.99], 0.3, 1.1, 5.2, 7.95)  # side floor 2
    f.arch([17.32, -5.31], [17.32, 12.99], 0.5, 1.1, 5.2, 7.95)  # side floor 2
    f.arch([17.32, -5.31], [17.32, 12.99], 0.7, 1.1, 5.2, 7.95)  # side floor 2
    f.arch([17.32, -5.31], [17.32, 12.99], 0.9, 1.1, 5.2, 7.95)  # side floor 2
    f.arch([17.32, -5.31], [17.32, 12.99], 0.1, 1.1, 9.45, 12.2)  # side floor 3
    f.arch([17.32, -5.31], [17.32, 12.99], 0.3, 1.1, 9.45, 12.2)  # side floor 3
    f.arch([17.32, -5.31], [17.32, 12.99], 0.5, 1.1, 9.45, 12.2)  # side floor 3
    f.arch([17.32, -5.31], [17.32, 12.99], 0.7, 1.1, 9.45, 12.2)  # side floor 3
    f.arch([17.32, -5.31], [17.32, 12.99], 0.9, 1.1, 9.45, 12.2)  # side floor 3
    f.arch([17.32, -5.31], [17.32, 12.99], 0.1, 1.1, 13.7, 16.45)  # side floor 4
    f.arch([17.32, -5.31], [17.32, 12.99], 0.3, 1.1, 13.7, 16.45)  # side floor 4
    f.arch([17.32, -5.31], [17.32, 12.99], 0.5, 1.1, 13.7, 16.45)  # side floor 4
    f.arch([17.32, -5.31], [17.32, 12.99], 0.7, 1.1, 13.7, 16.45)  # side floor 4
    f.arch([17.32, -5.31], [17.32, 12.99], 0.9, 1.1, 13.7, 16.45)  # side floor 4
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.07, 1.1, 0.95, 3.7)  # back floor 1
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.21, 1.1, 0.95, 3.7)  # back floor 1
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.36, 1.1, 0.95, 3.7)  # back floor 1
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.5, 1.1, 0.95, 3.7)  # back floor 1
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.64, 1.1, 0.95, 3.7)  # back floor 1
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.79, 1.1, 0.95, 3.7)  # back floor 1
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.93, 1.1, 0.95, 3.7)  # back floor 1
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.07, 1.1, 5.2, 7.95)  # back floor 2
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.21, 1.1, 5.2, 7.95)  # back floor 2
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.36, 1.1, 5.2, 7.95)  # back floor 2
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.5, 1.1, 5.2, 7.95)  # back floor 2
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.64, 1.1, 5.2, 7.95)  # back floor 2
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.79, 1.1, 5.2, 7.95)  # back floor 2
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.93, 1.1, 5.2, 7.95)  # back floor 2
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.07, 1.1, 9.45, 12.2)  # back floor 3
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.21, 1.1, 9.45, 12.2)  # back floor 3
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.36, 1.1, 9.45, 12.2)  # back floor 3
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.5, 1.1, 9.45, 12.2)  # back floor 3
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.64, 1.1, 9.45, 12.2)  # back floor 3
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.79, 1.1, 9.45, 12.2)  # back floor 3
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.93, 1.1, 9.45, 12.2)  # back floor 3
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.07, 1.1, 13.7, 16.45)  # back floor 4
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.21, 1.1, 13.7, 16.45)  # back floor 4
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.36, 1.1, 13.7, 16.45)  # back floor 4
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.5, 1.1, 13.7, 16.45)  # back floor 4
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.64, 1.1, 13.7, 16.45)  # back floor 4
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.79, 1.1, 13.7, 16.45)  # back floor 4
    f.arch([17.32, 12.99], [-13.33, 12.99], 0.93, 1.1, 13.7, 16.45)  # back floor 4
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.1, 1.1, 0.95, 3.7)  # other floor 1
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.3, 1.1, 0.95, 3.7)  # other floor 1
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.5, 1.1, 0.95, 3.7)  # other floor 1
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.7, 1.1, 0.95, 3.7)  # other floor 1
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.9, 1.1, 0.95, 3.7)  # other floor 1
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.1, 1.1, 5.2, 7.95)  # other floor 2
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.3, 1.1, 5.2, 7.95)  # other floor 2
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.5, 1.1, 5.2, 7.95)  # other floor 2
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.7, 1.1, 5.2, 7.95)  # other floor 2
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.9, 1.1, 5.2, 7.95)  # other floor 2
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.1, 1.1, 9.45, 12.2)  # other floor 3
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.3, 1.1, 9.45, 12.2)  # other floor 3
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.5, 1.1, 9.45, 12.2)  # other floor 3
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.7, 1.1, 9.45, 12.2)  # other floor 3
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.9, 1.1, 9.45, 12.2)  # other floor 3
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.1, 1.1, 13.7, 16.45)  # other floor 4
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.3, 1.1, 13.7, 16.45)  # other floor 4
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.5, 1.1, 13.7, 16.45)  # other floor 4
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.7, 1.1, 13.7, 16.45)  # other floor 4
    f.arch([-13.33, 12.99], [-13.33, -5.31], 0.9, 1.1, 13.7, 16.45)  # other floor 4
    f.door([-13.33, -5.31], [17.32, -5.31], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-13.33, -5.31], [17.32, -5.31], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-13.33, 17.32, -5.31, 12.99, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-13.51, 17.5, -5.49, 13.17, 17, mat="trim", h0=16.3)  # cornice band
    f.box("wall", -13.33, 17.32, -5.31, -5.01, 17, 19)  # parapet front
    f.box("wall", -13.33, 17.32, 12.69, 12.99, 17, 19)  # parapet back
    f.box("wall", -13.33, -13.03, -5.31, 12.99, 17, 19)  # parapet side
    f.box("wall", 17.02, 17.32, -5.31, 12.99, 17, 19)  # parapet side
    f.walls_rect(-13.43, 17.42, -5.41, 13.09, 4.68, mat="trim", h0=4.5)  # belt course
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
             "heightNote": '4 stories; Overture h32.7/floors4 slope, eave 17 total 19.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Three-building complex modelled as matched block.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
