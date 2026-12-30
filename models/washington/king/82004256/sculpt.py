#!/usr/bin/env python3
"""Ye College Inn (82004256), Seattle — individual manual sculpt.
Evidence read/seen: S7: concrete/brick/wood inn basement attic display windows shops 2-story projecting bays gabled dormers wood/stucco; Photo p1 viewed Tudor inn steep gables awnings. Provisional name matches.
Footprint: Overture 2026-12-16.0 GERS 3f287257-265d-4a36-8db2-fdb9788bcb41, plan 33.8x15.0 m, fill 0.8, azimuth 96.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 11 m, total 15 m. 3+attic; Overture h8.8/floors3 eave 11 ridge 15.
Gaps: Provisional match."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'3f287257-265d-4a36-8db2-fdb9788bcb41','version':2,
  'outline':[[-122.3127473,47.6555348],[-122.3130577,47.655538],[-122.3130575,47.6555471],[-122.3131807,47.6555484],[-122.3131813,47.6555222],[-122.313188,47.6555223],[-122.3131901,47.6554295],[-122.3127498,47.655425],[-122.3127473,47.6555348]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004256', '3f287257-265d-4a36-8db2-fdb9788bcb41', 'Ye College Inn'
WALL, ROOF, ACCENT = (0.88, 0.82, 0.7, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 11, 15

def build():
    f = Frame(GERS, 96.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-9.11, 21.12, -9.03, 4.43, 11)  # main mass 30.2x13.5 m
    f.gable_roof(-9.11, 21.12, -9.03, 4.43, 11, 15, axis="x", over=0.35)
    f.walls_rect(-10.08, 0.92, -9.03, 4.43, 11)  # cross-gable wing
    f.gable_roof(-10.08, 0.92, -9.03, 4.43, 11, 15.5, axis="y", over=0.3)
    f.walls_rect(0.51, 11.51, -9.03, 4.43, 11)  # cross-gable wing
    f.gable_roof(0.51, 11.51, -9.03, 4.43, 11, 15.5, axis="y", over=0.3)
    f.walls_rect(11.09, 22.09, -9.03, 4.43, 11)  # cross-gable wing
    f.gable_roof(11.09, 22.09, -9.03, 4.43, 11, 15.5, axis="y", over=0.3)
    f.walls_rect(-2.54, 2.46, -10.43, -9.03, 9)  # projecting bay
    f.hip_roof(-2.54, 2.46, -10.43, -9.03, 9, 9.8, 0.42, over=0.15)
    f.rect([-2.54, -10.43], [2.46, -10.43], 0.5, 3, 1.0, 8.4, mullions=2)
    f.walls_rect(11.06, 16.06, -10.43, -9.03, 9)  # projecting bay
    f.hip_roof(11.06, 16.06, -10.43, -9.03, 9, 9.8, 0.42, over=0.15)
    f.rect([11.06, -10.43], [16.06, -10.43], 0.5, 3, 1.0, 8.4, mullions=2)
    f.box("roof", -6.99, 19.01, -12.03, -9.03, 4.2, 4.45)  # canopy/marquee
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.05, 2.18, 0.35, 3.27, mullions=2)  # storefront front
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.15, 2.18, 0.35, 3.27, mullions=2)  # storefront front
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.25, 2.18, 0.35, 3.27, mullions=2)  # storefront front
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.35, 2.18, 0.35, 3.27, mullions=2)  # storefront front
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.45, 2.18, 0.35, 3.27, mullions=2)  # storefront front
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.55, 2.18, 0.35, 3.27, mullions=2)  # storefront front
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.65, 2.18, 0.35, 3.27, mullions=2)  # storefront front
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.75, 2.18, 0.35, 3.27, mullions=2)  # storefront front
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.85, 2.18, 0.35, 3.27, mullions=2)  # storefront front
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.95, 2.18, 0.35, 3.27, mullions=2)  # storefront front
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.05, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.15, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.25, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.35, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.45, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.55, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.65, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.75, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.85, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.95, 1.1, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.05, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.15, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.25, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.35, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.45, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.55, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.65, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.75, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.85, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-9.11, -9.03], [21.12, -9.03], 0.95, 1.1, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([21.12, -9.03], [21.12, 4.43], 0.12, 2.6, 0.35, 3.27, mullions=2)  # storefront side
    f.rect([21.12, -9.03], [21.12, 4.43], 0.38, 2.6, 0.35, 3.27, mullions=2)  # storefront side
    f.rect([21.12, -9.03], [21.12, 4.43], 0.62, 2.6, 0.35, 3.27, mullions=2)  # storefront side
    f.rect([21.12, -9.03], [21.12, 4.43], 0.88, 2.6, 0.35, 3.27, mullions=2)  # storefront side
    f.rect([21.12, -9.03], [21.12, 4.43], 0.12, 1.1, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([21.12, -9.03], [21.12, 4.43], 0.38, 1.1, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([21.12, -9.03], [21.12, 4.43], 0.62, 1.1, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([21.12, -9.03], [21.12, 4.43], 0.88, 1.1, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([21.12, -9.03], [21.12, 4.43], 0.12, 1.1, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([21.12, -9.03], [21.12, 4.43], 0.38, 1.1, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([21.12, -9.03], [21.12, 4.43], 0.62, 1.1, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([21.12, -9.03], [21.12, 4.43], 0.88, 1.1, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.06, 1.1, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.17, 1.1, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.28, 1.1, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.39, 1.1, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.5, 1.1, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.61, 1.1, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.72, 1.1, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.83, 1.1, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.94, 1.1, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.06, 1.1, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.17, 1.1, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.28, 1.1, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.39, 1.1, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.5, 1.1, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.61, 1.1, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.72, 1.1, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.83, 1.1, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.94, 1.1, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.06, 1.1, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.17, 1.1, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.28, 1.1, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.39, 1.1, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.5, 1.1, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.61, 1.1, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.72, 1.1, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.83, 1.1, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([21.12, 4.43], [-9.11, 4.43], 0.94, 1.1, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([-9.11, 4.43], [-9.11, -9.03], 0.12, 1.1, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-9.11, 4.43], [-9.11, -9.03], 0.38, 1.1, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-9.11, 4.43], [-9.11, -9.03], 0.62, 1.1, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-9.11, 4.43], [-9.11, -9.03], 0.88, 1.1, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-9.11, 4.43], [-9.11, -9.03], 0.12, 1.1, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-9.11, 4.43], [-9.11, -9.03], 0.38, 1.1, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-9.11, 4.43], [-9.11, -9.03], 0.62, 1.1, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-9.11, 4.43], [-9.11, -9.03], 0.88, 1.1, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-9.11, 4.43], [-9.11, -9.03], 0.12, 1.1, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-9.11, 4.43], [-9.11, -9.03], 0.38, 1.1, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-9.11, 4.43], [-9.11, -9.03], 0.62, 1.1, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-9.11, 4.43], [-9.11, -9.03], 0.88, 1.1, 8.28, 10.45, mullions=1)  # other floor 3
    f.door([-9.11, -9.03], [21.12, -9.03], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-9.11, -9.03], [21.12, -9.03], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-9.11, 21.12, -9.03, 4.43, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '3+attic; Overture h8.8/floors3 eave 11 ridge 15.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Provisional match.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
