#!/usr/bin/env python3
"""Wilke Farmhouse (74001962), Seattle — individual manual sculpt.
Evidence read/seen: S7: 1.5-story balloon frame two tall narrow wings perpendicular medium gables, three 1-story porches; Photo p1 viewed weathered farmhouse porch.
Footprint: Overture 2026-12-16.0 GERS 9254b20b-9223-4864-b589-e904e7cc3542, plan 18.4x8.5 m, fill 0.81, azimuth 90.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.8 m, total 7.5 m. 1.5 stories; Overture h6.3 eave 4.8 ridge 7.5.
Gaps: —"""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '74001962', '9254b20b-9223-4864-b589-e904e7cc3542', 'Wilke Farmhouse'
WALL, ROOF, ACCENT = (0.66, 0.58, 0.5, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.8, 7.5

def build():
    f = Frame(GERS, 90.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-6.89, 9.7, -4.05, 3.59, 4.8)  # main mass 16.6x7.6 m
    f.gable_roof(-6.89, 9.7, -4.05, 3.59, 4.8, 7.5, axis="x", over=0.35)
    f.walls_rect(3.15, 7.95, -4.05, 3.59, 4.8)  # cross-gable wing
    f.gable_roof(3.15, 7.95, -4.05, 3.59, 4.8, 7.8, axis="y", over=0.3)
    f.gable_roof(-4.6, 7.4, -6.65, -4.05, 3.4, 4.8, axis="y", over=0.25)  # porch roof
    f.column(-4.3, -6.35, 0, 3, r=0.14)  # porch column
    f.column(-1.45, -6.35, 0, 3, r=0.14)  # porch column
    f.column(1.4, -6.35, 0, 3, r=0.14)  # porch column
    f.column(4.25, -6.35, 0, 3, r=0.14)  # porch column
    f.column(7.1, -6.35, 0, 3, r=0.14)  # porch column
    f.chimney(-1.91, 0.53, 3.3, 8.5, w=0.85)
    f.rect([-6.89, -4.05], [9.7, -4.05], 0.08, 1.1, 0.7, 1.85, mullions=1)  # front floor 1
    f.rect([-6.89, -4.05], [9.7, -4.05], 0.25, 1.1, 0.7, 1.85, mullions=1)  # front floor 1
    f.rect([-6.89, -4.05], [9.7, -4.05], 0.75, 1.1, 0.7, 1.85, mullions=1)  # front floor 1
    f.rect([-6.89, -4.05], [9.7, -4.05], 0.92, 1.1, 0.7, 1.85, mullions=1)  # front floor 1
    f.rect([-6.89, -4.05], [9.7, -4.05], 0.08, 1.1, 3.1, 4.25, mullions=1)  # front floor 2
    f.rect([-6.89, -4.05], [9.7, -4.05], 0.25, 1.1, 3.1, 4.25, mullions=1)  # front floor 2
    f.rect([-6.89, -4.05], [9.7, -4.05], 0.42, 1.1, 3.1, 4.25, mullions=1)  # front floor 2
    f.rect([-6.89, -4.05], [9.7, -4.05], 0.58, 1.1, 3.1, 4.25, mullions=1)  # front floor 2
    f.rect([-6.89, -4.05], [9.7, -4.05], 0.75, 1.1, 3.1, 4.25, mullions=1)  # front floor 2
    f.rect([-6.89, -4.05], [9.7, -4.05], 0.92, 1.1, 3.1, 4.25, mullions=1)  # front floor 2
    f.rect([9.7, -4.05], [9.7, 3.59], 0.17, 1.1, 0.7, 1.85, mullions=1)  # side floor 1
    f.rect([9.7, -4.05], [9.7, 3.59], 0.5, 1.1, 0.7, 1.85, mullions=1)  # side floor 1
    f.rect([9.7, -4.05], [9.7, 3.59], 0.83, 1.1, 0.7, 1.85, mullions=1)  # side floor 1
    f.rect([9.7, -4.05], [9.7, 3.59], 0.17, 1.1, 3.1, 4.25, mullions=1)  # side floor 2
    f.rect([9.7, -4.05], [9.7, 3.59], 0.5, 1.1, 3.1, 4.25, mullions=1)  # side floor 2
    f.rect([9.7, -4.05], [9.7, 3.59], 0.83, 1.1, 3.1, 4.25, mullions=1)  # side floor 2
    f.rect([9.7, 3.59], [-6.89, 3.59], 0.1, 1.1, 0.7, 1.85, mullions=1)  # back floor 1
    f.rect([9.7, 3.59], [-6.89, 3.59], 0.3, 1.1, 0.7, 1.85, mullions=1)  # back floor 1
    f.rect([9.7, 3.59], [-6.89, 3.59], 0.5, 1.1, 0.7, 1.85, mullions=1)  # back floor 1
    f.rect([9.7, 3.59], [-6.89, 3.59], 0.7, 1.1, 0.7, 1.85, mullions=1)  # back floor 1
    f.rect([9.7, 3.59], [-6.89, 3.59], 0.9, 1.1, 0.7, 1.85, mullions=1)  # back floor 1
    f.rect([9.7, 3.59], [-6.89, 3.59], 0.1, 1.1, 3.1, 4.25, mullions=1)  # back floor 2
    f.rect([9.7, 3.59], [-6.89, 3.59], 0.3, 1.1, 3.1, 4.25, mullions=1)  # back floor 2
    f.rect([9.7, 3.59], [-6.89, 3.59], 0.5, 1.1, 3.1, 4.25, mullions=1)  # back floor 2
    f.rect([9.7, 3.59], [-6.89, 3.59], 0.7, 1.1, 3.1, 4.25, mullions=1)  # back floor 2
    f.rect([9.7, 3.59], [-6.89, 3.59], 0.9, 1.1, 3.1, 4.25, mullions=1)  # back floor 2
    f.rect([-6.89, 3.59], [-6.89, -4.05], 0.17, 1.1, 0.7, 1.85, mullions=1)  # other floor 1
    f.rect([-6.89, 3.59], [-6.89, -4.05], 0.5, 1.1, 0.7, 1.85, mullions=1)  # other floor 1
    f.rect([-6.89, 3.59], [-6.89, -4.05], 0.83, 1.1, 0.7, 1.85, mullions=1)  # other floor 1
    f.rect([-6.89, 3.59], [-6.89, -4.05], 0.17, 1.1, 3.1, 4.25, mullions=1)  # other floor 2
    f.rect([-6.89, 3.59], [-6.89, -4.05], 0.5, 1.1, 3.1, 4.25, mullions=1)  # other floor 2
    f.rect([-6.89, 3.59], [-6.89, -4.05], 0.83, 1.1, 3.1, 4.25, mullions=1)  # other floor 2
    f.door([-6.89, -4.05], [9.7, -4.05], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-6.89, -4.05], [9.7, -4.05], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-6.89, 9.7, -4.05, 3.59, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1.5 stories; Overture h6.3 eave 4.8 ridge 7.5.'}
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
