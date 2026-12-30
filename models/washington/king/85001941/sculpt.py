#!/usr/bin/env python3
"""Guiry and Schillestad Building (85001941), Seattle — individual manual sculpt.
Evidence read/seen: S7: two adjacent 4-story dark red brick buildings, large double-hung windows cast stone headers, sheet-metal/corbels cornice, blind arches framing window pairs, storefront pilasters; Photo p1 viewed.
Footprint: Overture 2026-12-16.0 GERS 09838ab0-1566-40fb-8c2f-0bd496a2b090, plan 34.8x20.5 m, fill 0.87, azimuth 44.8 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 17 m, total 19 m. 4 stories; Overture h22 eave 17 total 19.
Gaps: Two buildings as one matched block; provisional match."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'09838ab0-1566-40fb-8c2f-0bd496a2b090','version':1,
  'outline':[[-122.3441255,47.6118083],[-122.3443118,47.6119182],[-122.3445093,47.6117661],[-122.3446079,47.6116901],[-122.3444217,47.6115802],[-122.3441255,47.6118083]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '85001941', '09838ab0-1566-40fb-8c2f-0bd496a2b090', 'Guiry and Schillestad Building'
WALL, ROOF, ACCENT = (0.48, 0.3, 0.25, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 17, 19

def build():
    f = Frame(GERS, 44.8)  # u along principal facade azimuth, v depth
    f.walls_rect(-14.98, 17.46, -11.33, 7.77, 17)  # main mass 32.4x19.1 m
    f.flat_roof(-14.98, 17.46, -11.33, 7.77, 17.12)
    f.rect([-14.98, -11.33], [17.46, -11.33], 0.06, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-14.98, -11.33], [17.46, -11.33], 0.17, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-14.98, -11.33], [17.46, -11.33], 0.28, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-14.98, -11.33], [17.46, -11.33], 0.39, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-14.98, -11.33], [17.46, -11.33], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-14.98, -11.33], [17.46, -11.33], 0.61, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-14.98, -11.33], [17.46, -11.33], 0.72, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-14.98, -11.33], [17.46, -11.33], 0.83, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-14.98, -11.33], [17.46, -11.33], 0.94, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.06, 1.5, 5.2, 7.95)  # front floor 2
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.17, 1.5, 5.2, 7.95)  # front floor 2
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.28, 1.5, 5.2, 7.95)  # front floor 2
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.39, 1.5, 5.2, 7.95)  # front floor 2
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.5, 1.5, 5.2, 7.95)  # front floor 2
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.61, 1.5, 5.2, 7.95)  # front floor 2
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.72, 1.5, 5.2, 7.95)  # front floor 2
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.83, 1.5, 5.2, 7.95)  # front floor 2
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.94, 1.5, 5.2, 7.95)  # front floor 2
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.06, 1.5, 9.45, 12.2)  # front floor 3
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.17, 1.5, 9.45, 12.2)  # front floor 3
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.28, 1.5, 9.45, 12.2)  # front floor 3
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.39, 1.5, 9.45, 12.2)  # front floor 3
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.5, 1.5, 9.45, 12.2)  # front floor 3
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.61, 1.5, 9.45, 12.2)  # front floor 3
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.72, 1.5, 9.45, 12.2)  # front floor 3
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.83, 1.5, 9.45, 12.2)  # front floor 3
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.94, 1.5, 9.45, 12.2)  # front floor 3
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.06, 1.5, 13.7, 16.45)  # front floor 4
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.17, 1.5, 13.7, 16.45)  # front floor 4
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.28, 1.5, 13.7, 16.45)  # front floor 4
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.39, 1.5, 13.7, 16.45)  # front floor 4
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.5, 1.5, 13.7, 16.45)  # front floor 4
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.61, 1.5, 13.7, 16.45)  # front floor 4
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.72, 1.5, 13.7, 16.45)  # front floor 4
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.83, 1.5, 13.7, 16.45)  # front floor 4
    f.arch([-14.98, -11.33], [17.46, -11.33], 0.94, 1.5, 13.7, 16.45)  # front floor 4
    f.rect([17.46, -11.33], [17.46, 7.77], 0.1, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([17.46, -11.33], [17.46, 7.77], 0.3, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([17.46, -11.33], [17.46, 7.77], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([17.46, -11.33], [17.46, 7.77], 0.7, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([17.46, -11.33], [17.46, 7.77], 0.9, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.arch([17.46, -11.33], [17.46, 7.77], 0.1, 1.5, 5.2, 7.95)  # side floor 2
    f.arch([17.46, -11.33], [17.46, 7.77], 0.3, 1.5, 5.2, 7.95)  # side floor 2
    f.arch([17.46, -11.33], [17.46, 7.77], 0.5, 1.5, 5.2, 7.95)  # side floor 2
    f.arch([17.46, -11.33], [17.46, 7.77], 0.7, 1.5, 5.2, 7.95)  # side floor 2
    f.arch([17.46, -11.33], [17.46, 7.77], 0.9, 1.5, 5.2, 7.95)  # side floor 2
    f.arch([17.46, -11.33], [17.46, 7.77], 0.1, 1.5, 9.45, 12.2)  # side floor 3
    f.arch([17.46, -11.33], [17.46, 7.77], 0.3, 1.5, 9.45, 12.2)  # side floor 3
    f.arch([17.46, -11.33], [17.46, 7.77], 0.5, 1.5, 9.45, 12.2)  # side floor 3
    f.arch([17.46, -11.33], [17.46, 7.77], 0.7, 1.5, 9.45, 12.2)  # side floor 3
    f.arch([17.46, -11.33], [17.46, 7.77], 0.9, 1.5, 9.45, 12.2)  # side floor 3
    f.arch([17.46, -11.33], [17.46, 7.77], 0.1, 1.5, 13.7, 16.45)  # side floor 4
    f.arch([17.46, -11.33], [17.46, 7.77], 0.3, 1.5, 13.7, 16.45)  # side floor 4
    f.arch([17.46, -11.33], [17.46, 7.77], 0.5, 1.5, 13.7, 16.45)  # side floor 4
    f.arch([17.46, -11.33], [17.46, 7.77], 0.7, 1.5, 13.7, 16.45)  # side floor 4
    f.arch([17.46, -11.33], [17.46, 7.77], 0.9, 1.5, 13.7, 16.45)  # side floor 4
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.06, 1.5, 0.95, 3.7)  # back floor 1
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.19, 1.5, 0.95, 3.7)  # back floor 1
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.31, 1.5, 0.95, 3.7)  # back floor 1
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.44, 1.5, 0.95, 3.7)  # back floor 1
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.56, 1.5, 0.95, 3.7)  # back floor 1
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.69, 1.5, 0.95, 3.7)  # back floor 1
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.81, 1.5, 0.95, 3.7)  # back floor 1
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.94, 1.5, 0.95, 3.7)  # back floor 1
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.06, 1.5, 5.2, 7.95)  # back floor 2
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.19, 1.5, 5.2, 7.95)  # back floor 2
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.31, 1.5, 5.2, 7.95)  # back floor 2
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.44, 1.5, 5.2, 7.95)  # back floor 2
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.56, 1.5, 5.2, 7.95)  # back floor 2
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.69, 1.5, 5.2, 7.95)  # back floor 2
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.81, 1.5, 5.2, 7.95)  # back floor 2
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.94, 1.5, 5.2, 7.95)  # back floor 2
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.06, 1.5, 9.45, 12.2)  # back floor 3
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.19, 1.5, 9.45, 12.2)  # back floor 3
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.31, 1.5, 9.45, 12.2)  # back floor 3
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.44, 1.5, 9.45, 12.2)  # back floor 3
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.56, 1.5, 9.45, 12.2)  # back floor 3
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.69, 1.5, 9.45, 12.2)  # back floor 3
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.81, 1.5, 9.45, 12.2)  # back floor 3
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.94, 1.5, 9.45, 12.2)  # back floor 3
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.06, 1.5, 13.7, 16.45)  # back floor 4
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.19, 1.5, 13.7, 16.45)  # back floor 4
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.31, 1.5, 13.7, 16.45)  # back floor 4
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.44, 1.5, 13.7, 16.45)  # back floor 4
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.56, 1.5, 13.7, 16.45)  # back floor 4
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.69, 1.5, 13.7, 16.45)  # back floor 4
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.81, 1.5, 13.7, 16.45)  # back floor 4
    f.arch([17.46, 7.77], [-14.98, 7.77], 0.94, 1.5, 13.7, 16.45)  # back floor 4
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.1, 1.5, 0.95, 3.7)  # other floor 1
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.3, 1.5, 0.95, 3.7)  # other floor 1
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.5, 1.5, 0.95, 3.7)  # other floor 1
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.7, 1.5, 0.95, 3.7)  # other floor 1
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.9, 1.5, 0.95, 3.7)  # other floor 1
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.1, 1.5, 5.2, 7.95)  # other floor 2
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.3, 1.5, 5.2, 7.95)  # other floor 2
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.5, 1.5, 5.2, 7.95)  # other floor 2
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.7, 1.5, 5.2, 7.95)  # other floor 2
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.9, 1.5, 5.2, 7.95)  # other floor 2
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.1, 1.5, 9.45, 12.2)  # other floor 3
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.3, 1.5, 9.45, 12.2)  # other floor 3
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.5, 1.5, 9.45, 12.2)  # other floor 3
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.7, 1.5, 9.45, 12.2)  # other floor 3
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.9, 1.5, 9.45, 12.2)  # other floor 3
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.1, 1.5, 13.7, 16.45)  # other floor 4
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.3, 1.5, 13.7, 16.45)  # other floor 4
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.5, 1.5, 13.7, 16.45)  # other floor 4
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.7, 1.5, 13.7, 16.45)  # other floor 4
    f.arch([-14.98, 7.77], [-14.98, -11.33], 0.9, 1.5, 13.7, 16.45)  # other floor 4
    f.door([-14.98, -11.33], [17.46, -11.33], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-14.98, -11.33], [17.46, -11.33], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-14.98, 17.46, -11.33, 7.77, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-15.16, 17.64, -11.51, 7.95, 17, mat="trim", h0=16.4)  # cornice band
    f.box("wall", -14.98, 17.46, -11.33, -11.03, 17, 19)  # parapet front
    f.box("wall", -14.98, 17.46, 7.47, 7.77, 17, 19)  # parapet back
    f.box("wall", -14.98, -14.68, -11.33, 7.77, 17, 19)  # parapet side
    f.box("wall", 17.16, 17.46, -11.33, 7.77, 17, 19)  # parapet side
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
             "heightNote": '4 stories; Overture h22 eave 17 total 19.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Two buildings as one matched block; provisional match.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
