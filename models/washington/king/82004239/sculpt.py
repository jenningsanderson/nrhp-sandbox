#!/usr/bin/env python3
"""Immanuel Lutheran Church (82004239), Seattle — individual manual sculpt.
Evidence read/seen: S7: frame church rectangular, massive square tower+spire, clerestories, stone coursing basement, horizontal siding; Photo p1 viewed: tower, rose window, steep spire, arched windows.
Footprint: Overture 2026-12-16.0 GERS bf777743-233b-4ac1-8e38-f5b2369442cd, plan 38.4x23.5 m, fill 0.69, azimuth 78.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 11 m, total 16 m. Nave eave 11 ridge 16; Overture h23.9 tower spire 30 by photo.
Gaps: Rear gym addition simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'bf777743-233b-4ac1-8e38-f5b2369442cd','version':3,
  'outline':[[-122.3318587,47.6207308],[-122.3321496,47.62073],[-122.3321496,47.6207386],[-122.3323138,47.6207381],[-122.3323128,47.6205725],[-122.3322336,47.6205727],[-122.3322334,47.6205434],[-122.3321506,47.6205436],[-122.3321507,47.6205717],[-122.3320733,47.6205719],[-122.3320734,47.6205873],[-122.3318558,47.6205879],[-122.331856,47.6206212],[-122.331827,47.6206213],[-122.3318275,47.6206953],[-122.3318585,47.6206952],[-122.3318587,47.6207308]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '82004239', 'bf777743-233b-4ac1-8e38-f5b2369442cd', 'Immanuel Lutheran Church'
WALL, ROOF, ACCENT = (0.78, 0.7, 0.6, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 11, 16

def build():
    f = Frame(GERS, 78.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-16.82, 15.05, -6.29, 13.21, 11)  # main mass 31.9x19.5 m
    f.gable_roof(-16.82, 15.05, -6.29, 13.21, 11, 16, axis="x", over=0.35)
    f.walls_rect(-4.88, 3.12, -7.37, 0.63, 21)  # tower
    f.hip_roof(-4.88, 3.12, -7.37, 0.63, 21, 30, 3.9, over=0.3)
    f.arch([-16.82, -6.29], [15.05, -6.29], 0.1, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-16.82, -6.29], [15.05, -6.29], 0.3, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-16.82, -6.29], [15.05, -6.29], 0.5, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-16.82, -6.29], [15.05, -6.29], 0.7, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-16.82, -6.29], [15.05, -6.29], 0.9, 2.2, 0.1, 3.8)  # ground arch front
    f.B.gothic(f.P(*[-16.82, -6.29]), f.P(*[15.05, -6.29]), 0.1, 1.6, 6.45, 10.45)  # front floor 2
    f.B.gothic(f.P(*[-16.82, -6.29]), f.P(*[15.05, -6.29]), 0.3, 1.6, 6.45, 10.45)  # front floor 2
    f.B.gothic(f.P(*[-16.82, -6.29]), f.P(*[15.05, -6.29]), 0.5, 1.6, 6.45, 10.45)  # front floor 2
    f.B.gothic(f.P(*[-16.82, -6.29]), f.P(*[15.05, -6.29]), 0.7, 1.6, 6.45, 10.45)  # front floor 2
    f.B.gothic(f.P(*[-16.82, -6.29]), f.P(*[15.05, -6.29]), 0.9, 1.6, 6.45, 10.45)  # front floor 2
    f.B.gothic(f.P(*[15.05, -6.29]), f.P(*[15.05, 13.21]), 0.08, 1.6, 0.95, 4.95)  # side floor 1
    f.B.gothic(f.P(*[15.05, -6.29]), f.P(*[15.05, 13.21]), 0.25, 1.6, 0.95, 4.95)  # side floor 1
    f.B.gothic(f.P(*[15.05, -6.29]), f.P(*[15.05, 13.21]), 0.42, 1.6, 0.95, 4.95)  # side floor 1
    f.B.gothic(f.P(*[15.05, -6.29]), f.P(*[15.05, 13.21]), 0.58, 1.6, 0.95, 4.95)  # side floor 1
    f.B.gothic(f.P(*[15.05, -6.29]), f.P(*[15.05, 13.21]), 0.75, 1.6, 0.95, 4.95)  # side floor 1
    f.B.gothic(f.P(*[15.05, -6.29]), f.P(*[15.05, 13.21]), 0.92, 1.6, 0.95, 4.95)  # side floor 1
    f.B.gothic(f.P(*[15.05, -6.29]), f.P(*[15.05, 13.21]), 0.08, 1.6, 6.45, 10.45)  # side floor 2
    f.B.gothic(f.P(*[15.05, -6.29]), f.P(*[15.05, 13.21]), 0.25, 1.6, 6.45, 10.45)  # side floor 2
    f.B.gothic(f.P(*[15.05, -6.29]), f.P(*[15.05, 13.21]), 0.42, 1.6, 6.45, 10.45)  # side floor 2
    f.B.gothic(f.P(*[15.05, -6.29]), f.P(*[15.05, 13.21]), 0.58, 1.6, 6.45, 10.45)  # side floor 2
    f.B.gothic(f.P(*[15.05, -6.29]), f.P(*[15.05, 13.21]), 0.75, 1.6, 6.45, 10.45)  # side floor 2
    f.B.gothic(f.P(*[15.05, -6.29]), f.P(*[15.05, 13.21]), 0.92, 1.6, 6.45, 10.45)  # side floor 2
    f.B.gothic(f.P(*[15.05, 13.21]), f.P(*[-16.82, 13.21]), 0.12, 1.6, 0.95, 4.95)  # back floor 1
    f.B.gothic(f.P(*[15.05, 13.21]), f.P(*[-16.82, 13.21]), 0.38, 1.6, 0.95, 4.95)  # back floor 1
    f.B.gothic(f.P(*[15.05, 13.21]), f.P(*[-16.82, 13.21]), 0.62, 1.6, 0.95, 4.95)  # back floor 1
    f.B.gothic(f.P(*[15.05, 13.21]), f.P(*[-16.82, 13.21]), 0.88, 1.6, 0.95, 4.95)  # back floor 1
    f.B.gothic(f.P(*[15.05, 13.21]), f.P(*[-16.82, 13.21]), 0.12, 1.6, 6.45, 10.45)  # back floor 2
    f.B.gothic(f.P(*[15.05, 13.21]), f.P(*[-16.82, 13.21]), 0.38, 1.6, 6.45, 10.45)  # back floor 2
    f.B.gothic(f.P(*[15.05, 13.21]), f.P(*[-16.82, 13.21]), 0.62, 1.6, 6.45, 10.45)  # back floor 2
    f.B.gothic(f.P(*[15.05, 13.21]), f.P(*[-16.82, 13.21]), 0.88, 1.6, 6.45, 10.45)  # back floor 2
    f.B.gothic(f.P(*[-16.82, 13.21]), f.P(*[-16.82, -6.29]), 0.08, 1.6, 0.95, 4.95)  # other floor 1
    f.B.gothic(f.P(*[-16.82, 13.21]), f.P(*[-16.82, -6.29]), 0.25, 1.6, 0.95, 4.95)  # other floor 1
    f.B.gothic(f.P(*[-16.82, 13.21]), f.P(*[-16.82, -6.29]), 0.42, 1.6, 0.95, 4.95)  # other floor 1
    f.B.gothic(f.P(*[-16.82, 13.21]), f.P(*[-16.82, -6.29]), 0.58, 1.6, 0.95, 4.95)  # other floor 1
    f.B.gothic(f.P(*[-16.82, 13.21]), f.P(*[-16.82, -6.29]), 0.75, 1.6, 0.95, 4.95)  # other floor 1
    f.B.gothic(f.P(*[-16.82, 13.21]), f.P(*[-16.82, -6.29]), 0.92, 1.6, 0.95, 4.95)  # other floor 1
    f.B.gothic(f.P(*[-16.82, 13.21]), f.P(*[-16.82, -6.29]), 0.08, 1.6, 6.45, 10.45)  # other floor 2
    f.B.gothic(f.P(*[-16.82, 13.21]), f.P(*[-16.82, -6.29]), 0.25, 1.6, 6.45, 10.45)  # other floor 2
    f.B.gothic(f.P(*[-16.82, 13.21]), f.P(*[-16.82, -6.29]), 0.42, 1.6, 6.45, 10.45)  # other floor 2
    f.B.gothic(f.P(*[-16.82, 13.21]), f.P(*[-16.82, -6.29]), 0.58, 1.6, 6.45, 10.45)  # other floor 2
    f.B.gothic(f.P(*[-16.82, 13.21]), f.P(*[-16.82, -6.29]), 0.75, 1.6, 6.45, 10.45)  # other floor 2
    f.B.gothic(f.P(*[-16.82, 13.21]), f.P(*[-16.82, -6.29]), 0.92, 1.6, 6.45, 10.45)  # other floor 2
    f.door([-16.82, -6.29], [15.05, -6.29], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-16.82, -6.29], [15.05, -6.29], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-16.82, 15.05, -6.29, 13.21, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": 'Nave eave 11 ridge 16; Overture h23.9 tower spire 30 by photo.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Rear gym addition simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
