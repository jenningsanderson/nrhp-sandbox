#!/usr/bin/env python3
"""Graham, J. S., Store (89002094), Seattle — individual manual sculpt.
Evidence read/seen: S7: 1919 4-story Italian Renaissance Revival store, reinforced concrete, elaborate terra cotta; Photo p1 viewed: tall arched bays, pilasters, storefront base, cornice.
Footprint: Overture 2026-12-16.0 GERS 2e4254e9-8502-41b4-a023-c330506a9200, plan 39.2x33.5 m, fill 0.65, azimuth 74.4 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 18 m, total 19.2 m. 4 tall stories; Overture h19.2 eave 18 total 19.2.
Gaps: Terra-cotta ornament simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'2e4254e9-8502-41b4-a023-c330506a9200','version':1,
  'outline':[[-122.3402509,47.6099646],[-122.3400729,47.609769],[-122.3397019,47.6099225],[-122.3396933,47.609926],[-122.3398713,47.6101216],[-122.3402509,47.6099646]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '89002094', '2e4254e9-8502-41b4-a023-c330506a9200', 'Graham, J. S., Store'
WALL, ROOF, ACCENT = (0.86, 0.79, 0.67, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 18, 19.2

def build():
    f = Frame(GERS, 74.4)  # u along principal facade azimuth, v depth
    f.walls_rect(-19.56, 12.01, -11.92, 15.07, 18)  # main mass 31.6x27.0 m
    f.flat_roof(-19.56, 12.01, -11.92, 15.07, 18.12)
    f.rect([-19.56, -11.92], [12.01, -11.92], 0.07, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-19.56, -11.92], [12.01, -11.92], 0.21, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-19.56, -11.92], [12.01, -11.92], 0.36, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-19.56, -11.92], [12.01, -11.92], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-19.56, -11.92], [12.01, -11.92], 0.64, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-19.56, -11.92], [12.01, -11.92], 0.79, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-19.56, -11.92], [12.01, -11.92], 0.93, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.07, 1.8, 5.45, 8.45)  # front floor 2
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.21, 1.8, 5.45, 8.45)  # front floor 2
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.36, 1.8, 5.45, 8.45)  # front floor 2
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.5, 1.8, 5.45, 8.45)  # front floor 2
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.64, 1.8, 5.45, 8.45)  # front floor 2
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.79, 1.8, 5.45, 8.45)  # front floor 2
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.93, 1.8, 5.45, 8.45)  # front floor 2
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.07, 1.8, 9.95, 12.95)  # front floor 3
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.21, 1.8, 9.95, 12.95)  # front floor 3
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.36, 1.8, 9.95, 12.95)  # front floor 3
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.5, 1.8, 9.95, 12.95)  # front floor 3
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.64, 1.8, 9.95, 12.95)  # front floor 3
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.79, 1.8, 9.95, 12.95)  # front floor 3
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.93, 1.8, 9.95, 12.95)  # front floor 3
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.07, 1.8, 14.45, 17.45)  # front floor 4
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.21, 1.8, 14.45, 17.45)  # front floor 4
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.36, 1.8, 14.45, 17.45)  # front floor 4
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.5, 1.8, 14.45, 17.45)  # front floor 4
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.64, 1.8, 14.45, 17.45)  # front floor 4
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.79, 1.8, 14.45, 17.45)  # front floor 4
    f.arch([-19.56, -11.92], [12.01, -11.92], 0.93, 1.8, 14.45, 17.45)  # front floor 4
    f.rect([12.01, -11.92], [12.01, 15.07], 0.08, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([12.01, -11.92], [12.01, 15.07], 0.25, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([12.01, -11.92], [12.01, 15.07], 0.42, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([12.01, -11.92], [12.01, 15.07], 0.58, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([12.01, -11.92], [12.01, 15.07], 0.75, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([12.01, -11.92], [12.01, 15.07], 0.92, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.arch([12.01, -11.92], [12.01, 15.07], 0.08, 1.8, 5.45, 8.45)  # side floor 2
    f.arch([12.01, -11.92], [12.01, 15.07], 0.25, 1.8, 5.45, 8.45)  # side floor 2
    f.arch([12.01, -11.92], [12.01, 15.07], 0.42, 1.8, 5.45, 8.45)  # side floor 2
    f.arch([12.01, -11.92], [12.01, 15.07], 0.58, 1.8, 5.45, 8.45)  # side floor 2
    f.arch([12.01, -11.92], [12.01, 15.07], 0.75, 1.8, 5.45, 8.45)  # side floor 2
    f.arch([12.01, -11.92], [12.01, 15.07], 0.92, 1.8, 5.45, 8.45)  # side floor 2
    f.arch([12.01, -11.92], [12.01, 15.07], 0.08, 1.8, 9.95, 12.95)  # side floor 3
    f.arch([12.01, -11.92], [12.01, 15.07], 0.25, 1.8, 9.95, 12.95)  # side floor 3
    f.arch([12.01, -11.92], [12.01, 15.07], 0.42, 1.8, 9.95, 12.95)  # side floor 3
    f.arch([12.01, -11.92], [12.01, 15.07], 0.58, 1.8, 9.95, 12.95)  # side floor 3
    f.arch([12.01, -11.92], [12.01, 15.07], 0.75, 1.8, 9.95, 12.95)  # side floor 3
    f.arch([12.01, -11.92], [12.01, 15.07], 0.92, 1.8, 9.95, 12.95)  # side floor 3
    f.arch([12.01, -11.92], [12.01, 15.07], 0.08, 1.8, 14.45, 17.45)  # side floor 4
    f.arch([12.01, -11.92], [12.01, 15.07], 0.25, 1.8, 14.45, 17.45)  # side floor 4
    f.arch([12.01, -11.92], [12.01, 15.07], 0.42, 1.8, 14.45, 17.45)  # side floor 4
    f.arch([12.01, -11.92], [12.01, 15.07], 0.58, 1.8, 14.45, 17.45)  # side floor 4
    f.arch([12.01, -11.92], [12.01, 15.07], 0.75, 1.8, 14.45, 17.45)  # side floor 4
    f.arch([12.01, -11.92], [12.01, 15.07], 0.92, 1.8, 14.45, 17.45)  # side floor 4
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.08, 1.8, 0.95, 3.95)  # back floor 1
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.25, 1.8, 0.95, 3.95)  # back floor 1
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.42, 1.8, 0.95, 3.95)  # back floor 1
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.58, 1.8, 0.95, 3.95)  # back floor 1
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.75, 1.8, 0.95, 3.95)  # back floor 1
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.92, 1.8, 0.95, 3.95)  # back floor 1
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.08, 1.8, 5.45, 8.45)  # back floor 2
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.25, 1.8, 5.45, 8.45)  # back floor 2
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.42, 1.8, 5.45, 8.45)  # back floor 2
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.58, 1.8, 5.45, 8.45)  # back floor 2
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.75, 1.8, 5.45, 8.45)  # back floor 2
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.92, 1.8, 5.45, 8.45)  # back floor 2
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.08, 1.8, 9.95, 12.95)  # back floor 3
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.25, 1.8, 9.95, 12.95)  # back floor 3
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.42, 1.8, 9.95, 12.95)  # back floor 3
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.58, 1.8, 9.95, 12.95)  # back floor 3
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.75, 1.8, 9.95, 12.95)  # back floor 3
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.92, 1.8, 9.95, 12.95)  # back floor 3
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.08, 1.8, 14.45, 17.45)  # back floor 4
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.25, 1.8, 14.45, 17.45)  # back floor 4
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.42, 1.8, 14.45, 17.45)  # back floor 4
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.58, 1.8, 14.45, 17.45)  # back floor 4
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.75, 1.8, 14.45, 17.45)  # back floor 4
    f.arch([12.01, 15.07], [-19.56, 15.07], 0.92, 1.8, 14.45, 17.45)  # back floor 4
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.08, 1.8, 0.95, 3.95)  # other floor 1
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.25, 1.8, 0.95, 3.95)  # other floor 1
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.42, 1.8, 0.95, 3.95)  # other floor 1
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.58, 1.8, 0.95, 3.95)  # other floor 1
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.75, 1.8, 0.95, 3.95)  # other floor 1
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.92, 1.8, 0.95, 3.95)  # other floor 1
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.08, 1.8, 5.45, 8.45)  # other floor 2
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.25, 1.8, 5.45, 8.45)  # other floor 2
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.42, 1.8, 5.45, 8.45)  # other floor 2
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.58, 1.8, 5.45, 8.45)  # other floor 2
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.75, 1.8, 5.45, 8.45)  # other floor 2
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.92, 1.8, 5.45, 8.45)  # other floor 2
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.08, 1.8, 9.95, 12.95)  # other floor 3
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.25, 1.8, 9.95, 12.95)  # other floor 3
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.42, 1.8, 9.95, 12.95)  # other floor 3
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.58, 1.8, 9.95, 12.95)  # other floor 3
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.75, 1.8, 9.95, 12.95)  # other floor 3
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.92, 1.8, 9.95, 12.95)  # other floor 3
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.08, 1.8, 14.45, 17.45)  # other floor 4
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.25, 1.8, 14.45, 17.45)  # other floor 4
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.42, 1.8, 14.45, 17.45)  # other floor 4
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.58, 1.8, 14.45, 17.45)  # other floor 4
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.75, 1.8, 14.45, 17.45)  # other floor 4
    f.arch([-19.56, 15.07], [-19.56, -11.92], 0.92, 1.8, 14.45, 17.45)  # other floor 4
    f.door([-19.56, -11.92], [12.01, -11.92], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-19.56, -11.92], [12.01, -11.92], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-19.56, 12.01, -11.92, 15.07, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-19.74, 12.19, -12.1, 15.25, 18, mat="trim", h0=17.3)  # cornice band
    f.box("wall", -19.56, 12.01, -11.92, -11.62, 18, 19.2)  # parapet front
    f.box("wall", -19.56, 12.01, 14.77, 15.07, 18, 19.2)  # parapet back
    f.box("wall", -19.56, -19.26, -11.92, 15.07, 18, 19.2)  # parapet side
    f.box("wall", 11.71, 12.01, -11.92, 15.07, 18, 19.2)  # parapet side
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('stone')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '4 tall stories; Overture h19.2 eave 18 total 19.2.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Terra-cotta ornament simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
