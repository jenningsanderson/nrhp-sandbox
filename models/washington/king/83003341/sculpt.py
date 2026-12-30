#!/usr/bin/env python3
"""Interlake Public School (83003341), Seattle — individual manual sculpt.
Evidence read/seen: S7: wood-frame school 2 stories+daylight basement, brick/stone foundation, hipped/gabled roofs ventilators, central Ionic portico, pediment; Photo p1 viewed long school, big windows.
Footprint: Overture 2026-12-16.0 GERS c38b23cd-caf6-4bc4-89db-74ee6d59f61d, plan 73.2x29.7 m, fill 0.84, azimuth 0.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 11 m, total 14.5 m. 2+basement; Overture h12.5/floors3 eave 11 ridge 14.5.
Gaps: Ventilators omitted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '83003341', 'c38b23cd-caf6-4bc4-89db-74ee6d59f61d', 'Interlake Public School'
WALL, ROOF, ACCENT = (0.82, 0.76, 0.66, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 11, 14.5

def build():
    f = Frame(GERS, 0.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-33.64, 33.44, -14.99, 12.22, 11)  # main mass 67.1x27.2 m
    f.hip_roof(-33.64, 33.44, -14.99, 12.22, 11, 14.5, 8.71, over=0.35)
    f.gable_roof(-6.1, 5.9, -17.99, -14.99, 6.5, 7.9, axis="y", over=0.25)  # porch roof
    f.column(-5.8, -17.69, 0, 6.1, r=0.14)  # porch column
    f.column(-2, -17.69, 0, 6.1, r=0.14)  # porch column
    f.column(1.8, -17.69, 0, 6.1, r=0.14)  # porch column
    f.column(5.6, -17.69, 0, 6.1, r=0.14)  # porch column
    f.walls_rect(-7.1, 6.9, -14.99, 12.22, 11)  # cross-gable wing
    f.gable_roof(-7.1, 6.9, -14.99, 12.22, 11, 15, axis="y", over=0.3)
    f.chimney(-23.58, 1.34, 9.5, 15.5, w=0.85)
    f.chimney(23.38, 1.34, 9.5, 15.5, w=0.85)
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.04, 1.8, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.12, 1.8, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.19, 1.8, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.27, 1.8, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.35, 1.8, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.42, 1.8, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.58, 1.8, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.65, 1.8, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.73, 1.8, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.81, 1.8, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.88, 1.8, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.96, 1.8, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.04, 1.8, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.12, 1.8, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.19, 1.8, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.27, 1.8, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.35, 1.8, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.42, 1.8, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.5, 1.8, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.58, 1.8, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.65, 1.8, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.73, 1.8, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.81, 1.8, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.88, 1.8, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.96, 1.8, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.04, 1.8, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.12, 1.8, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.19, 1.8, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.27, 1.8, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.35, 1.8, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.42, 1.8, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.5, 1.8, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.58, 1.8, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.65, 1.8, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.73, 1.8, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.81, 1.8, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.88, 1.8, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-33.64, -14.99], [33.44, -14.99], 0.96, 1.8, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([33.44, -14.99], [33.44, 12.22], 0.12, 1.8, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([33.44, -14.99], [33.44, 12.22], 0.38, 1.8, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([33.44, -14.99], [33.44, 12.22], 0.62, 1.8, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([33.44, -14.99], [33.44, 12.22], 0.88, 1.8, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([33.44, -14.99], [33.44, 12.22], 0.12, 1.8, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([33.44, -14.99], [33.44, 12.22], 0.38, 1.8, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([33.44, -14.99], [33.44, 12.22], 0.62, 1.8, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([33.44, -14.99], [33.44, 12.22], 0.88, 1.8, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([33.44, -14.99], [33.44, 12.22], 0.12, 1.8, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([33.44, -14.99], [33.44, 12.22], 0.38, 1.8, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([33.44, -14.99], [33.44, 12.22], 0.62, 1.8, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([33.44, -14.99], [33.44, 12.22], 0.88, 1.8, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.04, 1.8, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.12, 1.8, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.21, 1.8, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.29, 1.8, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.38, 1.8, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.46, 1.8, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.54, 1.8, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.62, 1.8, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.71, 1.8, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.79, 1.8, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.88, 1.8, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.96, 1.8, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.04, 1.8, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.12, 1.8, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.21, 1.8, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.29, 1.8, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.38, 1.8, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.46, 1.8, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.54, 1.8, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.62, 1.8, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.71, 1.8, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.79, 1.8, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.88, 1.8, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.96, 1.8, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.04, 1.8, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.12, 1.8, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.21, 1.8, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.29, 1.8, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.38, 1.8, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.46, 1.8, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.54, 1.8, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.62, 1.8, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.71, 1.8, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.79, 1.8, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.88, 1.8, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([33.44, 12.22], [-33.64, 12.22], 0.96, 1.8, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([-33.64, 12.22], [-33.64, -14.99], 0.12, 1.8, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-33.64, 12.22], [-33.64, -14.99], 0.38, 1.8, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-33.64, 12.22], [-33.64, -14.99], 0.62, 1.8, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-33.64, 12.22], [-33.64, -14.99], 0.88, 1.8, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-33.64, 12.22], [-33.64, -14.99], 0.12, 1.8, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-33.64, 12.22], [-33.64, -14.99], 0.38, 1.8, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-33.64, 12.22], [-33.64, -14.99], 0.62, 1.8, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-33.64, 12.22], [-33.64, -14.99], 0.88, 1.8, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-33.64, 12.22], [-33.64, -14.99], 0.12, 1.8, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-33.64, 12.22], [-33.64, -14.99], 0.38, 1.8, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-33.64, 12.22], [-33.64, -14.99], 0.62, 1.8, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-33.64, 12.22], [-33.64, -14.99], 0.88, 1.8, 8.28, 10.45, mullions=1)  # other floor 3
    f.door([-33.64, -14.99], [33.44, -14.99], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-33.64, -14.99], [33.44, -14.99], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-33.64, 33.44, -14.99, 12.22, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2+basement; Overture h12.5/floors3 eave 11 ridge 14.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Ventilators omitted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
