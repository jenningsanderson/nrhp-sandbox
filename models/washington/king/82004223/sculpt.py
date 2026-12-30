#!/usr/bin/env python3
"""Loomis House (82004223), Kirkland — individual manual sculpt.
Evidence read/seen: S7: 1.5-story wood frame, fishscale shingles gable ends, two high gables+truncated hip, brick chimney, roof skirt pediment; Photo p1 viewed: front gable bay, porch.
Footprint: Overture 2026-12-16.0 GERS f2af8ba3-1317-4f61-86b6-d98be40f77e8, plan 17.1x11.8 m, fill 0.85, azimuth 41.4 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.6 m, total 8 m. 1.5 stories; Overture h5.4 eave 4.6 ridge 8.
Gaps: Fishscale simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'f2af8ba3-1317-4f61-86b6-d98be40f77e8','version':2,
  'outline':[[-122.2112355,47.6829677],[-122.2112754,47.6829924],[-122.2114001,47.6829003],[-122.211348,47.6828681],[-122.2113591,47.6828599],[-122.2113078,47.6828282],[-122.2112541,47.682868],[-122.2112429,47.6828611],[-122.2111948,47.6828967],[-122.2112027,47.6829016],[-122.2111517,47.6829392],[-122.2112184,47.6829804],[-122.2112355,47.6829677]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004223', 'f2af8ba3-1317-4f61-86b6-d98be40f77e8', 'Loomis House'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.6, 8

def build():
    f = Frame(GERS, 41.4)  # u along principal facade azimuth, v depth
    f.walls_rect(-7.81, 7.91, -4.16, 6.72, 4.6)  # main mass 15.7x10.9 m
    f.hip_roof(-7.81, 7.91, -4.16, 6.72, 4.6, 8, 3.48, over=0.35)
    f.walls_rect(0.48, 7.48, -4.76, -1.66, 4.6)  # front gable projection
    f.gable_roof(0.48, 7.48, -4.76, -1.66, 4.6, 8.2, axis="y", over=0.3)
    f.hip_roof(-7.3, 2.7, -6.36, -4.16, 3.4, 4.5, 0.66, over=0.25)  # porch roof
    f.column(-7, -6.06, 0, 3, r=0.14)  # porch column
    f.column(-2.3, -6.06, 0, 3, r=0.14)  # porch column
    f.column(2.4, -6.06, 0, 3, r=0.14)  # porch column
    f.walls_rect(1.98, 5.98, -5.16, -4.16, 4.4)  # projecting bay
    f.hip_roof(1.98, 5.98, -5.16, -4.16, 4.4, 5.2, 0.3, over=0.15)
    f.rect([1.98, -5.16], [5.98, -5.16], 0.5, 2.4, 1.0, 3.8, mullions=2)
    f.chimney(-3.09, 3.45, 3.1, 8.8, w=0.85)
    f.rect([-7.81, -4.16], [7.91, -4.16], 0.12, 1.1, 0.7, 1.75, mullions=1)  # front floor 1
    f.rect([-7.81, -4.16], [7.91, -4.16], 0.88, 1.1, 0.7, 1.75, mullions=1)  # front floor 1
    f.rect([-7.81, -4.16], [7.91, -4.16], 0.12, 1.1, 3, 4.05, mullions=1)  # front floor 2
    f.rect([-7.81, -4.16], [7.91, -4.16], 0.38, 1.1, 3, 4.05, mullions=1)  # front floor 2
    f.rect([-7.81, -4.16], [7.91, -4.16], 0.62, 1.1, 3, 4.05, mullions=1)  # front floor 2
    f.rect([-7.81, -4.16], [7.91, -4.16], 0.88, 1.1, 3, 4.05, mullions=1)  # front floor 2
    f.rect([7.91, -4.16], [7.91, 6.72], 0.12, 1.1, 0.7, 1.75, mullions=1)  # side floor 1
    f.rect([7.91, -4.16], [7.91, 6.72], 0.38, 1.1, 0.7, 1.75, mullions=1)  # side floor 1
    f.rect([7.91, -4.16], [7.91, 6.72], 0.62, 1.1, 0.7, 1.75, mullions=1)  # side floor 1
    f.rect([7.91, -4.16], [7.91, 6.72], 0.88, 1.1, 0.7, 1.75, mullions=1)  # side floor 1
    f.rect([7.91, -4.16], [7.91, 6.72], 0.12, 1.1, 3, 4.05, mullions=1)  # side floor 2
    f.rect([7.91, -4.16], [7.91, 6.72], 0.38, 1.1, 3, 4.05, mullions=1)  # side floor 2
    f.rect([7.91, -4.16], [7.91, 6.72], 0.62, 1.1, 3, 4.05, mullions=1)  # side floor 2
    f.rect([7.91, -4.16], [7.91, 6.72], 0.88, 1.1, 3, 4.05, mullions=1)  # side floor 2
    f.rect([7.91, 6.72], [-7.81, 6.72], 0.17, 1.1, 0.7, 1.75, mullions=1)  # back floor 1
    f.rect([7.91, 6.72], [-7.81, 6.72], 0.5, 1.1, 0.7, 1.75, mullions=1)  # back floor 1
    f.rect([7.91, 6.72], [-7.81, 6.72], 0.83, 1.1, 0.7, 1.75, mullions=1)  # back floor 1
    f.rect([7.91, 6.72], [-7.81, 6.72], 0.17, 1.1, 3, 4.05, mullions=1)  # back floor 2
    f.rect([7.91, 6.72], [-7.81, 6.72], 0.5, 1.1, 3, 4.05, mullions=1)  # back floor 2
    f.rect([7.91, 6.72], [-7.81, 6.72], 0.83, 1.1, 3, 4.05, mullions=1)  # back floor 2
    f.rect([-7.81, 6.72], [-7.81, -4.16], 0.12, 1.1, 0.7, 1.75, mullions=1)  # other floor 1
    f.rect([-7.81, 6.72], [-7.81, -4.16], 0.38, 1.1, 0.7, 1.75, mullions=1)  # other floor 1
    f.rect([-7.81, 6.72], [-7.81, -4.16], 0.62, 1.1, 0.7, 1.75, mullions=1)  # other floor 1
    f.rect([-7.81, 6.72], [-7.81, -4.16], 0.88, 1.1, 0.7, 1.75, mullions=1)  # other floor 1
    f.rect([-7.81, 6.72], [-7.81, -4.16], 0.12, 1.1, 3, 4.05, mullions=1)  # other floor 2
    f.rect([-7.81, 6.72], [-7.81, -4.16], 0.38, 1.1, 3, 4.05, mullions=1)  # other floor 2
    f.rect([-7.81, 6.72], [-7.81, -4.16], 0.62, 1.1, 3, 4.05, mullions=1)  # other floor 2
    f.rect([-7.81, 6.72], [-7.81, -4.16], 0.88, 1.1, 3, 4.05, mullions=1)  # other floor 2
    f.door([-7.81, -4.16], [7.91, -4.16], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-7.81, -4.16], [7.91, -4.16], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-7.81, 7.91, -4.16, 6.72, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1.5 stories; Overture h5.4 eave 4.6 ridge 8.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Fishscale simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
