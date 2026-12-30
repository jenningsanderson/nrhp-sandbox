#!/usr/bin/env python3
"""First Methodist Protestant Church of Seattle (93000364), Seattle — individual manual sculpt.
Evidence read/seen: S7: Late Gothic/Colonial Revival rock-faced sandstone+brick church; Photo p1 viewed: stone church, corner tower+spire, gabled nave, arched entry loggia, dormers. Footprint is Kaiser hospital campus, church centred on anchor.
Footprint: Overture 2026-12-16.0 GERS 2a5981e5-c2de-48bd-bf50-d7a736780713, plan 115.0x84.5 m, fill 0.45, azimuth 171.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 10 m, total 15 m. Nave eave 10 ridge 15 tower spire 24 by photo.
Gaps: Footprint campus-merged fit low; parish wing simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '93000364', '2a5981e5-c2de-48bd-bf50-d7a736780713', 'First Methodist Protestant Church of Seattle'
WALL, ROOF, ACCENT = (0.66, 0.6, 0.52, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 10, 15

def build():
    f = Frame(GERS, 171.5)  # u along principal facade azimuth, v depth
    f.walls_rect(-18, 18, -10, 10, 10)  # main mass 36.0x20.0 m
    f.gable_roof(-18, 18, -10, 10, 10, 15, axis="x", over=0.35)
    f.walls_rect(-18.62, -11.62, -9.5, -2.5, 19)  # tower
    f.hip_roof(-18.62, -11.62, -9.5, -2.5, 19, 24, 3.4, over=0.3)
    f.walls_rect(-1.4, 8.6, -10, 10, 10)  # cross-gable wing
    f.gable_roof(-1.4, 8.6, -10, 10, 10, 15.5, axis="y", over=0.3)
    f.walls_rect(-9.7, -8.3, -7.2, -5.6, 11.5, h0=9.6)  # dormer
    f.gable_roof(-9.7, -8.3, -7.2, -5.6, 11.5, 12.3, axis="y", over=0.15)
    f.rect([-9.7, -7.2], [-8.3, -7.2], 0.5, 0.8, 10.1, 11.3)
    f.walls_rect(8.3, 9.7, -7.2, -5.6, 11.5, h0=9.6)  # dormer
    f.gable_roof(8.3, 9.7, -7.2, -5.6, 11.5, 12.3, axis="y", over=0.15)
    f.rect([8.3, -7.2], [9.7, -7.2], 0.5, 0.8, 10.1, 11.3)
    f.arch([-18, -10], [18, -10], 0.08, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18, -10], [18, -10], 0.25, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18, -10], [18, -10], 0.42, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18, -10], [18, -10], 0.58, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18, -10], [18, -10], 0.75, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18, -10], [18, -10], 0.92, 2.2, 0.1, 3.8)  # ground arch front
    f.B.gothic(f.P(*[-18, -10]), f.P(*[18, -10]), 0.08, 1.6, 5.95, 9.45)  # front floor 2
    f.B.gothic(f.P(*[-18, -10]), f.P(*[18, -10]), 0.25, 1.6, 5.95, 9.45)  # front floor 2
    f.B.gothic(f.P(*[-18, -10]), f.P(*[18, -10]), 0.42, 1.6, 5.95, 9.45)  # front floor 2
    f.B.gothic(f.P(*[-18, -10]), f.P(*[18, -10]), 0.58, 1.6, 5.95, 9.45)  # front floor 2
    f.B.gothic(f.P(*[-18, -10]), f.P(*[18, -10]), 0.75, 1.6, 5.95, 9.45)  # front floor 2
    f.B.gothic(f.P(*[-18, -10]), f.P(*[18, -10]), 0.92, 1.6, 5.95, 9.45)  # front floor 2
    f.B.gothic(f.P(*[18, -10]), f.P(*[18, 10]), 0.17, 1.6, 0.95, 4.45)  # side floor 1
    f.B.gothic(f.P(*[18, -10]), f.P(*[18, 10]), 0.5, 1.6, 0.95, 4.45)  # side floor 1
    f.B.gothic(f.P(*[18, -10]), f.P(*[18, 10]), 0.83, 1.6, 0.95, 4.45)  # side floor 1
    f.B.gothic(f.P(*[18, -10]), f.P(*[18, 10]), 0.17, 1.6, 5.95, 9.45)  # side floor 2
    f.B.gothic(f.P(*[18, -10]), f.P(*[18, 10]), 0.5, 1.6, 5.95, 9.45)  # side floor 2
    f.B.gothic(f.P(*[18, -10]), f.P(*[18, 10]), 0.83, 1.6, 5.95, 9.45)  # side floor 2
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.1, 1.6, 0.95, 4.45)  # back floor 1
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.3, 1.6, 0.95, 4.45)  # back floor 1
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.5, 1.6, 0.95, 4.45)  # back floor 1
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.7, 1.6, 0.95, 4.45)  # back floor 1
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.9, 1.6, 0.95, 4.45)  # back floor 1
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.1, 1.6, 5.95, 9.45)  # back floor 2
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.3, 1.6, 5.95, 9.45)  # back floor 2
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.5, 1.6, 5.95, 9.45)  # back floor 2
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.7, 1.6, 5.95, 9.45)  # back floor 2
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.9, 1.6, 5.95, 9.45)  # back floor 2
    f.B.gothic(f.P(*[-18, 10]), f.P(*[-18, -10]), 0.17, 1.6, 0.95, 4.45)  # other floor 1
    f.B.gothic(f.P(*[-18, 10]), f.P(*[-18, -10]), 0.5, 1.6, 0.95, 4.45)  # other floor 1
    f.B.gothic(f.P(*[-18, 10]), f.P(*[-18, -10]), 0.83, 1.6, 0.95, 4.45)  # other floor 1
    f.B.gothic(f.P(*[-18, 10]), f.P(*[-18, -10]), 0.17, 1.6, 5.95, 9.45)  # other floor 2
    f.B.gothic(f.P(*[-18, 10]), f.P(*[-18, -10]), 0.5, 1.6, 5.95, 9.45)  # other floor 2
    f.B.gothic(f.P(*[-18, 10]), f.P(*[-18, -10]), 0.83, 1.6, 5.95, 9.45)  # other floor 2
    f.door([-18, -10], [18, -10], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-18, -10], [18, -10], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-18, 18, -10, 10, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": 'Nave eave 10 ridge 15 tower spire 24 by photo.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Footprint campus-merged fit low; parish wing simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
