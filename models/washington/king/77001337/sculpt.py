#!/usr/bin/env python3
"""Cornish School (77001337), Seattle — individual manual sculpt.
Evidence read/seen: S7: 1921 Spanish Colonial Revival, brick stuccoed 3 sides, terra-cotta trim, 177ft6 long x 48-65ft, 2-3 stories E / 5 W slope; Photo p1 viewed: stucco block, arched loggia, tile hip roof behind trees.
Footprint: Overture 2026-12-16.0 GERS 08e5b666-1e22-489f-b1fe-4e0d739b46d6, plan 58.4x22.4 m, fill 0.73, azimuth 94.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 10.5 m, total 13.5 m. 3 stories main; Overture h10.7, eave 10.5 ridge 13.5.
Gaps: Slope story split simplified; loggia as ground arches."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '77001337', '08e5b666-1e22-489f-b1fe-4e0d739b46d6', 'Cornish School'
WALL, ROOF, ACCENT = (0.88, 0.82, 0.7, 1), (0.62, 0.36, 0.26, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 10.5, 13.5

def build():
    f = Frame(GERS, 94.5)  # u along principal facade azimuth, v depth
    f.walls_rect(-21.68, 30.32, -7.95, 9.05, 10.5)  # main mass 52.0x17.0 m
    f.hip_roof(-21.68, 30.32, -7.95, 9.05, 10.5, 13.5, 5.44, over=0.35)
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.05, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.14, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.23, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.32, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.41, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.5, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.59, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.68, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.77, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.86, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.95, 2.2, 0.1, 3.2)  # ground arch front
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.05, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.14, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.23, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.32, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.41, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.5, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.59, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.68, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.77, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.86, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.95, 1.1, 4.45, 6.45)  # front floor 2
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.05, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.14, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.23, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.32, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.41, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.5, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.59, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.68, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.77, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.86, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([-21.68, -7.95], [30.32, -7.95], 0.95, 1.1, 7.95, 9.95)  # front floor 3
    f.arch([30.32, -7.95], [30.32, 9.05], 0.12, 1.1, 0.95, 2.95)  # side floor 1
    f.arch([30.32, -7.95], [30.32, 9.05], 0.38, 1.1, 0.95, 2.95)  # side floor 1
    f.arch([30.32, -7.95], [30.32, 9.05], 0.62, 1.1, 0.95, 2.95)  # side floor 1
    f.arch([30.32, -7.95], [30.32, 9.05], 0.88, 1.1, 0.95, 2.95)  # side floor 1
    f.arch([30.32, -7.95], [30.32, 9.05], 0.12, 1.1, 4.45, 6.45)  # side floor 2
    f.arch([30.32, -7.95], [30.32, 9.05], 0.38, 1.1, 4.45, 6.45)  # side floor 2
    f.arch([30.32, -7.95], [30.32, 9.05], 0.62, 1.1, 4.45, 6.45)  # side floor 2
    f.arch([30.32, -7.95], [30.32, 9.05], 0.88, 1.1, 4.45, 6.45)  # side floor 2
    f.arch([30.32, -7.95], [30.32, 9.05], 0.12, 1.1, 7.95, 9.95)  # side floor 3
    f.arch([30.32, -7.95], [30.32, 9.05], 0.38, 1.1, 7.95, 9.95)  # side floor 3
    f.arch([30.32, -7.95], [30.32, 9.05], 0.62, 1.1, 7.95, 9.95)  # side floor 3
    f.arch([30.32, -7.95], [30.32, 9.05], 0.88, 1.1, 7.95, 9.95)  # side floor 3
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.05, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.15, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.25, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.35, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.45, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.55, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.65, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.75, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.85, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.95, 1.1, 0.95, 2.95)  # back floor 1
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.05, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.15, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.25, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.35, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.45, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.55, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.65, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.75, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.85, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.95, 1.1, 4.45, 6.45)  # back floor 2
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.05, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.15, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.25, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.35, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.45, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.55, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.65, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.75, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.85, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([30.32, 9.05], [-21.68, 9.05], 0.95, 1.1, 7.95, 9.95)  # back floor 3
    f.arch([-21.68, 9.05], [-21.68, -7.95], 0.12, 1.1, 0.95, 2.95)  # other floor 1
    f.arch([-21.68, 9.05], [-21.68, -7.95], 0.38, 1.1, 0.95, 2.95)  # other floor 1
    f.arch([-21.68, 9.05], [-21.68, -7.95], 0.62, 1.1, 0.95, 2.95)  # other floor 1
    f.arch([-21.68, 9.05], [-21.68, -7.95], 0.88, 1.1, 0.95, 2.95)  # other floor 1
    f.arch([-21.68, 9.05], [-21.68, -7.95], 0.12, 1.1, 4.45, 6.45)  # other floor 2
    f.arch([-21.68, 9.05], [-21.68, -7.95], 0.38, 1.1, 4.45, 6.45)  # other floor 2
    f.arch([-21.68, 9.05], [-21.68, -7.95], 0.62, 1.1, 4.45, 6.45)  # other floor 2
    f.arch([-21.68, 9.05], [-21.68, -7.95], 0.88, 1.1, 4.45, 6.45)  # other floor 2
    f.arch([-21.68, 9.05], [-21.68, -7.95], 0.12, 1.1, 7.95, 9.95)  # other floor 3
    f.arch([-21.68, 9.05], [-21.68, -7.95], 0.38, 1.1, 7.95, 9.95)  # other floor 3
    f.arch([-21.68, 9.05], [-21.68, -7.95], 0.62, 1.1, 7.95, 9.95)  # other floor 3
    f.arch([-21.68, 9.05], [-21.68, -7.95], 0.88, 1.1, 7.95, 9.95)  # other floor 3
    f.door([-21.68, -7.95], [30.32, -7.95], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-21.68, -7.95], [30.32, -7.95], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-21.68, 30.32, -7.95, 9.05, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '3 stories main; Overture h10.7, eave 10.5 ridge 13.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Slope story split simplified; loggia as ground arches.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
