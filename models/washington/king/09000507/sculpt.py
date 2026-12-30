#!/usr/bin/env python3
"""Women's University Club of Seattle (09000507), Seattle — individual manual sculpt.
Evidence read/seen: S7: revival clubhouse concrete foundation; Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS bfb60a62-1572-4d6e-95b7-4ae9e7338e9b, plan 35.7x18.5 m, fill 0.83, azimuth 58.3 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 14 m, total 17 m. 3 stories; Overture h17.8/floors3 eave 14 total 17.
Gaps: Text-only."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'bfb60a62-1572-4d6e-95b7-4ae9e7338e9b','version':1,
  'outline':[[-122.3319661,47.607776],[-122.3320771,47.6077291],[-122.3319521,47.607591],[-122.3315451,47.6077566],[-122.3316731,47.6078992],[-122.3317771,47.6078563],[-122.3317341,47.6078095],[-122.3319241,47.6077302],[-122.3319661,47.607776]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '09000507', 'bfb60a62-1572-4d6e-95b7-4ae9e7338e9b', "Women's University Club of Seattle"
WALL, ROOF, ACCENT = (0.78, 0.7, 0.6, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 14, 17

def build():
    f = Frame(GERS, 58.3)  # u along principal facade azimuth, v depth
    f.walls_rect(-16.45, 16.09, -11.57, 5.3, 14)  # main mass 32.5x16.9 m
    f.hip_roof(-16.45, 16.09, -11.57, 5.3, 14, 17, 5.4, over=0.35)
    f.gable_roof(-6.18, 5.82, -14.97, -11.57, 8, 9.4, axis="y", over=0.25)  # porch roof
    f.column(-5.88, -14.67, 0, 7.6, r=0.14)  # porch column
    f.column(-2.08, -14.67, 0, 7.6, r=0.14)  # porch column
    f.column(1.72, -14.67, 0, 7.6, r=0.14)  # porch column
    f.column(5.52, -14.67, 0, 7.6, r=0.14)  # porch column
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.05, 1.95, 0.1, 3.8)  # ground arch front
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.15, 1.95, 0.1, 3.8)  # ground arch front
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.25, 1.95, 0.1, 3.8)  # ground arch front
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.35, 1.95, 0.1, 3.8)  # ground arch front
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.45, 1.95, 0.1, 3.8)  # ground arch front
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.55, 1.95, 0.1, 3.8)  # ground arch front
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.65, 1.95, 0.1, 3.8)  # ground arch front
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.75, 1.95, 0.1, 3.8)  # ground arch front
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.85, 1.95, 0.1, 3.8)  # ground arch front
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.95, 1.95, 0.1, 3.8)  # ground arch front
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.05, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.15, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.25, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.35, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.45, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.55, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.65, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.75, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.85, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.95, 1.6, 5.62, 8.78)  # front floor 2
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.05, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.15, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.25, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.35, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.45, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.55, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.65, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.75, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.85, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([-16.45, -11.57], [16.09, -11.57], 0.95, 1.6, 10.28, 13.45)  # front floor 3
    f.arch([16.09, -11.57], [16.09, 5.3], 0.1, 1.6, 0.95, 4.12)  # side floor 1
    f.arch([16.09, -11.57], [16.09, 5.3], 0.3, 1.6, 0.95, 4.12)  # side floor 1
    f.arch([16.09, -11.57], [16.09, 5.3], 0.5, 1.6, 0.95, 4.12)  # side floor 1
    f.arch([16.09, -11.57], [16.09, 5.3], 0.7, 1.6, 0.95, 4.12)  # side floor 1
    f.arch([16.09, -11.57], [16.09, 5.3], 0.9, 1.6, 0.95, 4.12)  # side floor 1
    f.arch([16.09, -11.57], [16.09, 5.3], 0.1, 1.6, 5.62, 8.78)  # side floor 2
    f.arch([16.09, -11.57], [16.09, 5.3], 0.3, 1.6, 5.62, 8.78)  # side floor 2
    f.arch([16.09, -11.57], [16.09, 5.3], 0.5, 1.6, 5.62, 8.78)  # side floor 2
    f.arch([16.09, -11.57], [16.09, 5.3], 0.7, 1.6, 5.62, 8.78)  # side floor 2
    f.arch([16.09, -11.57], [16.09, 5.3], 0.9, 1.6, 5.62, 8.78)  # side floor 2
    f.arch([16.09, -11.57], [16.09, 5.3], 0.1, 1.6, 10.28, 13.45)  # side floor 3
    f.arch([16.09, -11.57], [16.09, 5.3], 0.3, 1.6, 10.28, 13.45)  # side floor 3
    f.arch([16.09, -11.57], [16.09, 5.3], 0.5, 1.6, 10.28, 13.45)  # side floor 3
    f.arch([16.09, -11.57], [16.09, 5.3], 0.7, 1.6, 10.28, 13.45)  # side floor 3
    f.arch([16.09, -11.57], [16.09, 5.3], 0.9, 1.6, 10.28, 13.45)  # side floor 3
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.06, 1.6, 0.95, 4.12)  # back floor 1
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.17, 1.6, 0.95, 4.12)  # back floor 1
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.28, 1.6, 0.95, 4.12)  # back floor 1
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.39, 1.6, 0.95, 4.12)  # back floor 1
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.5, 1.6, 0.95, 4.12)  # back floor 1
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.61, 1.6, 0.95, 4.12)  # back floor 1
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.72, 1.6, 0.95, 4.12)  # back floor 1
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.83, 1.6, 0.95, 4.12)  # back floor 1
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.94, 1.6, 0.95, 4.12)  # back floor 1
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.06, 1.6, 5.62, 8.78)  # back floor 2
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.17, 1.6, 5.62, 8.78)  # back floor 2
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.28, 1.6, 5.62, 8.78)  # back floor 2
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.39, 1.6, 5.62, 8.78)  # back floor 2
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.5, 1.6, 5.62, 8.78)  # back floor 2
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.61, 1.6, 5.62, 8.78)  # back floor 2
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.72, 1.6, 5.62, 8.78)  # back floor 2
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.83, 1.6, 5.62, 8.78)  # back floor 2
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.94, 1.6, 5.62, 8.78)  # back floor 2
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.06, 1.6, 10.28, 13.45)  # back floor 3
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.17, 1.6, 10.28, 13.45)  # back floor 3
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.28, 1.6, 10.28, 13.45)  # back floor 3
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.39, 1.6, 10.28, 13.45)  # back floor 3
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.5, 1.6, 10.28, 13.45)  # back floor 3
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.61, 1.6, 10.28, 13.45)  # back floor 3
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.72, 1.6, 10.28, 13.45)  # back floor 3
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.83, 1.6, 10.28, 13.45)  # back floor 3
    f.arch([16.09, 5.3], [-16.45, 5.3], 0.94, 1.6, 10.28, 13.45)  # back floor 3
    f.arch([-16.45, 5.3], [-16.45, -11.57], 0.1, 1.6, 0.95, 4.12)  # other floor 1
    f.arch([-16.45, 5.3], [-16.45, -11.57], 0.3, 1.6, 0.95, 4.12)  # other floor 1
    f.arch([-16.45, 5.3], [-16.45, -11.57], 0.5, 1.6, 0.95, 4.12)  # other floor 1
    f.arch([-16.45, 5.3], [-16.45, -11.57], 0.7, 1.6, 0.95, 4.12)  # other floor 1
    f.arch([-16.45, 5.3], [-16.45, -11.57], 0.9, 1.6, 0.95, 4.12)  # other floor 1
    f.arch([-16.45, 5.3], [-16.45, -11.57], 0.1, 1.6, 5.62, 8.78)  # other floor 2
    f.arch([-16.45, 5.3], [-16.45, -11.57], 0.3, 1.6, 5.62, 8.78)  # other floor 2
    f.arch([-16.45, 5.3], [-16.45, -11.57], 0.5, 1.6, 5.62, 8.78)  # other floor 2
    f.arch([-16.45, 5.3], [-16.45, -11.57], 0.7, 1.6, 5.62, 8.78)  # other floor 2
    f.arch([-16.45, 5.3], [-16.45, -11.57], 0.9, 1.6, 5.62, 8.78)  # other floor 2
    f.arch([-16.45, 5.3], [-16.45, -11.57], 0.1, 1.6, 10.28, 13.45)  # other floor 3
    f.arch([-16.45, 5.3], [-16.45, -11.57], 0.3, 1.6, 10.28, 13.45)  # other floor 3
    f.arch([-16.45, 5.3], [-16.45, -11.57], 0.5, 1.6, 10.28, 13.45)  # other floor 3
    f.arch([-16.45, 5.3], [-16.45, -11.57], 0.7, 1.6, 10.28, 13.45)  # other floor 3
    f.arch([-16.45, 5.3], [-16.45, -11.57], 0.9, 1.6, 10.28, 13.45)  # other floor 3
    f.door([-16.45, -11.57], [16.09, -11.57], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-16.45, -11.57], [16.09, -11.57], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-16.45, 16.09, -11.57, 5.3, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-16.63, 16.27, -11.75, 5.48, 14, mat="trim", h0=13.4)  # cornice band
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
             "heightNote": '3 stories; Overture h17.8/floors3 eave 14 total 17.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
