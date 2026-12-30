#!/usr/bin/env python3
"""Chinese Baptist Church (86002094), Seattle — individual manual sculpt.
Evidence read/seen: S7: 1924 Gothic Revival red brick, 2 stories+basement, L-plan auditorium/social hall E-W + classroom wing N-S, buttresses N wall; Photo p1 viewed: gabled brick church, tall arched windows.
Footprint: Overture 2026-12-16.0 GERS 164670e1-6eaf-4e69-ae3e-4011b6e07158, plan 30.1x19.3 m, fill 0.59, azimuth 165.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 7.5 m, total 10.5 m. 2 stories+basement; Overture h6.4 low, eave 7.5 ridge 10.5 by photo.
Gaps: Portable classroom excluded; buttresses simplified; unseen elevations inferred."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'164670e1-6eaf-4e69-ae3e-4011b6e07158','version':3,
  'outline':[[-122.3197969,47.598019],[-122.3197936,47.5982593],[-122.3200218,47.5982607],[-122.3200237,47.5981659],[-122.31993,47.5981661],[-122.3199297,47.5980198],[-122.3197969,47.598019]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '86002094', '164670e1-6eaf-4e69-ae3e-4011b6e07158', 'Chinese Baptist Church'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.32, 0.3, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 7.5, 10.5

def build():
    f = Frame(GERS, 165.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-10.51, 12.6, -5.12, 3.03, 7.5)  # wing 0
    f.gable_roof(-10.51, 12.6, -5.12, 3.03, 7.5, 10.5, axis="x", over=0.35)
    f.walls_rect(-10.51, -0.8, -5.12, 9.71, 7)  # wing 1
    f.gable_roof(-10.51, -0.8, -5.12, 9.71, 7, 9.8, axis="y", over=0.35)
    f.chimney(7.98, 5.26, 6, 11, w=0.85)
    f.arch([-10.51, -5.12], [12.6, -5.12], 0.07, 1.2, 0.95, 3.2)  # front floor 1
    f.arch([-10.51, -5.12], [12.6, -5.12], 0.21, 1.2, 0.95, 3.2)  # front floor 1
    f.arch([-10.51, -5.12], [12.6, -5.12], 0.36, 1.2, 0.95, 3.2)  # front floor 1
    f.arch([-10.51, -5.12], [12.6, -5.12], 0.64, 1.2, 0.95, 3.2)  # front floor 1
    f.arch([-10.51, -5.12], [12.6, -5.12], 0.79, 1.2, 0.95, 3.2)  # front floor 1
    f.arch([-10.51, -5.12], [12.6, -5.12], 0.93, 1.2, 0.95, 3.2)  # front floor 1
    f.arch([-10.51, -5.12], [12.6, -5.12], 0.07, 1.2, 4.7, 6.95)  # front floor 2
    f.arch([-10.51, -5.12], [12.6, -5.12], 0.21, 1.2, 4.7, 6.95)  # front floor 2
    f.arch([-10.51, -5.12], [12.6, -5.12], 0.36, 1.2, 4.7, 6.95)  # front floor 2
    f.arch([-10.51, -5.12], [12.6, -5.12], 0.5, 1.2, 4.7, 6.95)  # front floor 2
    f.arch([-10.51, -5.12], [12.6, -5.12], 0.64, 1.2, 4.7, 6.95)  # front floor 2
    f.arch([-10.51, -5.12], [12.6, -5.12], 0.79, 1.2, 4.7, 6.95)  # front floor 2
    f.arch([-10.51, -5.12], [12.6, -5.12], 0.93, 1.2, 4.7, 6.95)  # front floor 2
    f.arch([12.6, -5.12], [12.6, 9.71], 0.12, 1.2, 0.95, 3.2)  # side floor 1
    f.arch([12.6, -5.12], [12.6, 9.71], 0.38, 1.2, 0.95, 3.2)  # side floor 1
    f.arch([12.6, -5.12], [12.6, 9.71], 0.62, 1.2, 0.95, 3.2)  # side floor 1
    f.arch([12.6, -5.12], [12.6, 9.71], 0.88, 1.2, 0.95, 3.2)  # side floor 1
    f.arch([12.6, -5.12], [12.6, 9.71], 0.12, 1.2, 4.7, 6.95)  # side floor 2
    f.arch([12.6, -5.12], [12.6, 9.71], 0.38, 1.2, 4.7, 6.95)  # side floor 2
    f.arch([12.6, -5.12], [12.6, 9.71], 0.62, 1.2, 4.7, 6.95)  # side floor 2
    f.arch([12.6, -5.12], [12.6, 9.71], 0.88, 1.2, 4.7, 6.95)  # side floor 2
    f.arch([12.6, 9.71], [-10.51, 9.71], 0.08, 1.2, 0.95, 3.2)  # back floor 1
    f.arch([12.6, 9.71], [-10.51, 9.71], 0.25, 1.2, 0.95, 3.2)  # back floor 1
    f.arch([12.6, 9.71], [-10.51, 9.71], 0.42, 1.2, 0.95, 3.2)  # back floor 1
    f.arch([12.6, 9.71], [-10.51, 9.71], 0.58, 1.2, 0.95, 3.2)  # back floor 1
    f.arch([12.6, 9.71], [-10.51, 9.71], 0.75, 1.2, 0.95, 3.2)  # back floor 1
    f.arch([12.6, 9.71], [-10.51, 9.71], 0.92, 1.2, 0.95, 3.2)  # back floor 1
    f.arch([12.6, 9.71], [-10.51, 9.71], 0.08, 1.2, 4.7, 6.95)  # back floor 2
    f.arch([12.6, 9.71], [-10.51, 9.71], 0.25, 1.2, 4.7, 6.95)  # back floor 2
    f.arch([12.6, 9.71], [-10.51, 9.71], 0.42, 1.2, 4.7, 6.95)  # back floor 2
    f.arch([12.6, 9.71], [-10.51, 9.71], 0.58, 1.2, 4.7, 6.95)  # back floor 2
    f.arch([12.6, 9.71], [-10.51, 9.71], 0.75, 1.2, 4.7, 6.95)  # back floor 2
    f.arch([12.6, 9.71], [-10.51, 9.71], 0.92, 1.2, 4.7, 6.95)  # back floor 2
    f.arch([-10.51, 9.71], [-10.51, -5.12], 0.12, 1.2, 0.95, 3.2)  # other floor 1
    f.arch([-10.51, 9.71], [-10.51, -5.12], 0.38, 1.2, 0.95, 3.2)  # other floor 1
    f.arch([-10.51, 9.71], [-10.51, -5.12], 0.62, 1.2, 0.95, 3.2)  # other floor 1
    f.arch([-10.51, 9.71], [-10.51, -5.12], 0.88, 1.2, 0.95, 3.2)  # other floor 1
    f.arch([-10.51, 9.71], [-10.51, -5.12], 0.12, 1.2, 4.7, 6.95)  # other floor 2
    f.arch([-10.51, 9.71], [-10.51, -5.12], 0.38, 1.2, 4.7, 6.95)  # other floor 2
    f.arch([-10.51, 9.71], [-10.51, -5.12], 0.62, 1.2, 4.7, 6.95)  # other floor 2
    f.arch([-10.51, 9.71], [-10.51, -5.12], 0.88, 1.2, 4.7, 6.95)  # other floor 2
    f.door([-10.51, -5.12], [12.6, -5.12], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-10.51, -5.12], [12.6, -5.12], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-10.51, 12.6, -5.12, 9.71, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories+basement; Overture h6.4 low, eave 7.5 ridge 10.5 by photo.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Portable classroom excluded; buttresses simplified; unseen elevations inferred.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
