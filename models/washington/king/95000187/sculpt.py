#!/usr/bin/env python3
"""Sorenson House (95000187), Bothell — individual manual sculpt.
Evidence read/seen: S7: Craftsman single dwelling concrete foundation asphalt shingle brick; Photo p1 eave brackets detail. Footprint Chateau apartments wrong, house centred anchor.
Footprint: Overture 2026-12-16.0 GERS 896d867a-f6eb-403e-bbd3-5c1595b0deb8, plan 113.3x54.8 m, fill 0.61, azimuth 48.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.5 m, total 8 m. 1.5 stories eave 4.5 ridge 8.
Gaps: Footprint wrong fit low."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '95000187', '896d867a-f6eb-403e-bbd3-5c1595b0deb8', 'Sorenson House'
WALL, ROOF, ACCENT = (0.78, 0.7, 0.58, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.5, 8

def build():
    f = Frame(GERS, 48.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-7.5, 7.5, -5.5, 5.5, 4.5)  # main mass 15.0x11.0 m
    f.gable_roof(-7.5, 7.5, -5.5, 5.5, 4.5, 8, axis="x", over=0.35)
    f.gable_roof(-5, 5, -8.1, -5.5, 3.6, 5, axis="y", over=0.25)  # porch roof
    f.column(-4.7, -7.8, 0, 3.2, r=0.14)  # porch column
    f.column(-1.57, -7.8, 0, 3.2, r=0.14)  # porch column
    f.column(1.57, -7.8, 0, 3.2, r=0.14)  # porch column
    f.column(4.7, -7.8, 0, 3.2, r=0.14)  # porch column
    f.walls_rect(-4.45, -3.05, -4.32, -2.72, 6, h0=4.1)  # dormer
    f.gable_roof(-4.45, -3.05, -4.32, -2.72, 6, 6.8, axis="y", over=0.15)
    f.rect([-4.45, -4.32], [-3.05, -4.32], 0.5, 0.8, 4.6, 5.8)
    f.walls_rect(3.05, 4.45, -4.32, -2.72, 6, h0=4.1)  # dormer
    f.gable_roof(3.05, 4.45, -4.32, -2.72, 6, 6.8, axis="y", over=0.15)
    f.rect([3.05, -4.32], [4.45, -4.32], 0.5, 0.8, 4.6, 5.8)
    f.chimney(4.5, 1.1, 3, 9, w=0.85)
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.1, 1.1, 0.7, 1.7, mullions=1)  # front floor 1
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.3, 1.1, 0.7, 1.7, mullions=1)  # front floor 1
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.7, 1.1, 0.7, 1.7, mullions=1)  # front floor 1
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.9, 1.1, 0.7, 1.7, mullions=1)  # front floor 1
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.1, 1.1, 2.95, 3.95, mullions=1)  # front floor 2
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.3, 1.1, 2.95, 3.95, mullions=1)  # front floor 2
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.5, 1.1, 2.95, 3.95, mullions=1)  # front floor 2
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.7, 1.1, 2.95, 3.95, mullions=1)  # front floor 2
    f.rect([-7.5, -5.5], [7.5, -5.5], 0.9, 1.1, 2.95, 3.95, mullions=1)  # front floor 2
    f.rect([7.5, -5.5], [7.5, 5.5], 0.12, 1.1, 0.7, 1.7, mullions=1)  # side floor 1
    f.rect([7.5, -5.5], [7.5, 5.5], 0.38, 1.1, 0.7, 1.7, mullions=1)  # side floor 1
    f.rect([7.5, -5.5], [7.5, 5.5], 0.62, 1.1, 0.7, 1.7, mullions=1)  # side floor 1
    f.rect([7.5, -5.5], [7.5, 5.5], 0.88, 1.1, 0.7, 1.7, mullions=1)  # side floor 1
    f.rect([7.5, -5.5], [7.5, 5.5], 0.12, 1.1, 2.95, 3.95, mullions=1)  # side floor 2
    f.rect([7.5, -5.5], [7.5, 5.5], 0.38, 1.1, 2.95, 3.95, mullions=1)  # side floor 2
    f.rect([7.5, -5.5], [7.5, 5.5], 0.62, 1.1, 2.95, 3.95, mullions=1)  # side floor 2
    f.rect([7.5, -5.5], [7.5, 5.5], 0.88, 1.1, 2.95, 3.95, mullions=1)  # side floor 2
    f.rect([7.5, 5.5], [-7.5, 5.5], 0.12, 1.1, 0.7, 1.7, mullions=1)  # back floor 1
    f.rect([7.5, 5.5], [-7.5, 5.5], 0.38, 1.1, 0.7, 1.7, mullions=1)  # back floor 1
    f.rect([7.5, 5.5], [-7.5, 5.5], 0.62, 1.1, 0.7, 1.7, mullions=1)  # back floor 1
    f.rect([7.5, 5.5], [-7.5, 5.5], 0.88, 1.1, 0.7, 1.7, mullions=1)  # back floor 1
    f.rect([7.5, 5.5], [-7.5, 5.5], 0.12, 1.1, 2.95, 3.95, mullions=1)  # back floor 2
    f.rect([7.5, 5.5], [-7.5, 5.5], 0.38, 1.1, 2.95, 3.95, mullions=1)  # back floor 2
    f.rect([7.5, 5.5], [-7.5, 5.5], 0.62, 1.1, 2.95, 3.95, mullions=1)  # back floor 2
    f.rect([7.5, 5.5], [-7.5, 5.5], 0.88, 1.1, 2.95, 3.95, mullions=1)  # back floor 2
    f.rect([-7.5, 5.5], [-7.5, -5.5], 0.12, 1.1, 0.7, 1.7, mullions=1)  # other floor 1
    f.rect([-7.5, 5.5], [-7.5, -5.5], 0.38, 1.1, 0.7, 1.7, mullions=1)  # other floor 1
    f.rect([-7.5, 5.5], [-7.5, -5.5], 0.62, 1.1, 0.7, 1.7, mullions=1)  # other floor 1
    f.rect([-7.5, 5.5], [-7.5, -5.5], 0.88, 1.1, 0.7, 1.7, mullions=1)  # other floor 1
    f.rect([-7.5, 5.5], [-7.5, -5.5], 0.12, 1.1, 2.95, 3.95, mullions=1)  # other floor 2
    f.rect([-7.5, 5.5], [-7.5, -5.5], 0.38, 1.1, 2.95, 3.95, mullions=1)  # other floor 2
    f.rect([-7.5, 5.5], [-7.5, -5.5], 0.62, 1.1, 2.95, 3.95, mullions=1)  # other floor 2
    f.rect([-7.5, 5.5], [-7.5, -5.5], 0.88, 1.1, 2.95, 3.95, mullions=1)  # other floor 2
    f.door([-7.5, -5.5], [7.5, -5.5], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-7.5, -5.5], [7.5, -5.5], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-7.5, 7.5, -5.5, 5.5, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1.5 stories eave 4.5 ridge 8.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Footprint wrong fit low.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
