#!/usr/bin/env python3
"""Wurdemann, Harry Vanderbilt, House (90002154), Lake Forest Park — individual manual sculpt.
Evidence read/seen: S7: Mediterranean Revival weatherboard wood shingle 2-story wood frame concrete foundation portico steps; Photo p1 viewed white column house hip roof balconies.
Footprint: Overture 2026-12-16.0 GERS a711bead-19dd-4727-ab33-c8e6ea96033d, plan 31.4x11.1 m, fill 0.83, azimuth 55.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8.5 m, total 11.5 m. 2 stories; Overture h7.2 eave 8.5 ridge 11.5.
Gaps: —"""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'a711bead-19dd-4727-ab33-c8e6ea96033d','version':1,
  'outline':[[-122.2757049,47.7547359],[-122.2753767,47.7549062],[-122.2754545,47.7549739],[-122.275753,47.7548191],[-122.2757431,47.7548104],[-122.2757728,47.754795],[-122.2757049,47.7547359]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '90002154', 'a711bead-19dd-4727-ab33-c8e6ea96033d', 'Wurdemann, Harry Vanderbilt, House'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8.5, 11.5

def build():
    f = Frame(GERS, 55.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-9.98, 18.63, -6.02, 4.11, 8.5)  # main mass 28.6x10.1 m
    f.hip_roof(-9.98, 18.63, -6.02, 4.11, 8.5, 11.5, 3.24, over=0.35)
    f.hip_roof(-2.67, 11.33, -9.22, -6.02, 8, 9.1, 0.96, over=0.25)  # porch roof
    f.column(-2.37, -8.92, 0, 7.6, r=0.14)  # porch column
    f.column(0.31, -8.92, 0, 7.6, r=0.14)  # porch column
    f.column(2.99, -8.92, 0, 7.6, r=0.14)  # porch column
    f.column(5.67, -8.92, 0, 7.6, r=0.14)  # porch column
    f.column(8.35, -8.92, 0, 7.6, r=0.14)  # porch column
    f.column(11.03, -8.92, 0, 7.6, r=0.14)  # porch column
    f.chimney(-5.69, 0.57, 7, 12.5, w=0.85)
    f.chimney(14.34, 0.57, 7, 12.5, w=0.85)
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.06, 1.4, 0.95, 3.7, mullions=1)  # front floor 1
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.17, 1.4, 0.95, 3.7, mullions=1)  # front floor 1
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.28, 1.4, 0.95, 3.7, mullions=1)  # front floor 1
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.39, 1.4, 0.95, 3.7, mullions=1)  # front floor 1
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.61, 1.4, 0.95, 3.7, mullions=1)  # front floor 1
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.72, 1.4, 0.95, 3.7, mullions=1)  # front floor 1
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.83, 1.4, 0.95, 3.7, mullions=1)  # front floor 1
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.94, 1.4, 0.95, 3.7, mullions=1)  # front floor 1
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.06, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.17, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.28, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.39, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.5, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.61, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.72, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.83, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-9.98, -6.02], [18.63, -6.02], 0.94, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([18.63, -6.02], [18.63, 4.11], 0.17, 1.4, 0.95, 3.7, mullions=1)  # side floor 1
    f.rect([18.63, -6.02], [18.63, 4.11], 0.5, 1.4, 0.95, 3.7, mullions=1)  # side floor 1
    f.rect([18.63, -6.02], [18.63, 4.11], 0.83, 1.4, 0.95, 3.7, mullions=1)  # side floor 1
    f.rect([18.63, -6.02], [18.63, 4.11], 0.17, 1.4, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([18.63, -6.02], [18.63, 4.11], 0.5, 1.4, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([18.63, -6.02], [18.63, 4.11], 0.83, 1.4, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([18.63, 4.11], [-9.98, 4.11], 0.06, 1.4, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.63, 4.11], [-9.98, 4.11], 0.19, 1.4, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.63, 4.11], [-9.98, 4.11], 0.31, 1.4, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.63, 4.11], [-9.98, 4.11], 0.44, 1.4, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.63, 4.11], [-9.98, 4.11], 0.56, 1.4, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.63, 4.11], [-9.98, 4.11], 0.69, 1.4, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.63, 4.11], [-9.98, 4.11], 0.81, 1.4, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.63, 4.11], [-9.98, 4.11], 0.94, 1.4, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([18.63, 4.11], [-9.98, 4.11], 0.06, 1.4, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([18.63, 4.11], [-9.98, 4.11], 0.19, 1.4, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([18.63, 4.11], [-9.98, 4.11], 0.31, 1.4, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([18.63, 4.11], [-9.98, 4.11], 0.44, 1.4, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([18.63, 4.11], [-9.98, 4.11], 0.56, 1.4, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([18.63, 4.11], [-9.98, 4.11], 0.69, 1.4, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([18.63, 4.11], [-9.98, 4.11], 0.81, 1.4, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([18.63, 4.11], [-9.98, 4.11], 0.94, 1.4, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([-9.98, 4.11], [-9.98, -6.02], 0.17, 1.4, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-9.98, 4.11], [-9.98, -6.02], 0.5, 1.4, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-9.98, 4.11], [-9.98, -6.02], 0.83, 1.4, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-9.98, 4.11], [-9.98, -6.02], 0.17, 1.4, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-9.98, 4.11], [-9.98, -6.02], 0.5, 1.4, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-9.98, 4.11], [-9.98, -6.02], 0.83, 1.4, 5.2, 7.95, mullions=1)  # other floor 2
    f.door([-9.98, -6.02], [18.63, -6.02], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-9.98, -6.02], [18.63, -6.02], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-9.98, 18.63, -6.02, 4.11, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories; Overture h7.2 eave 8.5 ridge 11.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": '—'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
