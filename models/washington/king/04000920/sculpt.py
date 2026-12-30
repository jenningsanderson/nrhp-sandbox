#!/usr/bin/env python3
"""Vincent School (04000920), Carnation — individual manual sculpt.
Evidence read/seen: S7: rural school/community clubhouse brick other; Photo p1 viewed 1-story gable school cupola bell, band windows.
Footprint: Overture 2026-12-16.0 GERS e70cc7ec-d6d7-4c72-89f3-1af98c016406, plan 18.0x13.2 m, fill 0.56, azimuth 130.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 4.5 m, total 7 m. 1 story; Overture h6 eave 4.5 ridge 7.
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
 {'gersId':'e70cc7ec-d6d7-4c72-89f3-1af98c016406','version':2,
  'outline':[[-121.9793319,47.6735511],[-121.979253,47.6735795],[-121.9793467,47.6736975],[-121.9794821,47.6736487],[-121.9794377,47.6735928],[-121.9793812,47.6736132],[-121.9793319,47.6735511]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '04000920', 'e70cc7ec-d6d7-4c72-89f3-1af98c016406', 'Vincent School'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 4.5, 7

def build():
    f = Frame(GERS, 130.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-6.49, 6.97, -3.31, 6.58, 4.5)  # main mass 13.5x9.9 m
    f.gable_roof(-6.49, 6.97, -3.31, 6.58, 4.5, 7, axis="x", over=0.35)
    f.walls_rect(-0.86, 1.34, 0.53, 2.73, 5.71, h0=4.5)  # cupola
    f.hip_roof(-0.86, 1.34, 0.53, 2.73, 5.71, 6.7, 0.9, over=0.2)
    f.gable_roof(-3.26, 3.74, -5.71, -3.31, 3.6, 5, axis="y", over=0.25)  # porch roof
    f.column(-2.96, -5.41, 0, 3.2, r=0.14)  # porch column
    f.column(0.24, -5.41, 0, 3.2, r=0.14)  # porch column
    f.column(3.44, -5.41, 0, 3.2, r=0.14)  # porch column
    f.chimney(4.95, 2.62, 3, 8, w=0.85)
    f.rect([-6.49, -3.31], [6.97, -3.31], 0.08, 1.7, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-6.49, -3.31], [6.97, -3.31], 0.25, 1.7, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-6.49, -3.31], [6.97, -3.31], 0.75, 1.7, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([-6.49, -3.31], [6.97, -3.31], 0.92, 1.7, 0.95, 3.95, mullions=1)  # front floor 1
    f.rect([6.97, -3.31], [6.97, 6.58], 0.12, 1.7, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([6.97, -3.31], [6.97, 6.58], 0.38, 1.7, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([6.97, -3.31], [6.97, 6.58], 0.62, 1.7, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([6.97, -3.31], [6.97, 6.58], 0.88, 1.7, 0.95, 3.95, mullions=1)  # side floor 1
    f.rect([6.97, 6.58], [-6.49, 6.58], 0.1, 1.7, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([6.97, 6.58], [-6.49, 6.58], 0.3, 1.7, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([6.97, 6.58], [-6.49, 6.58], 0.5, 1.7, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([6.97, 6.58], [-6.49, 6.58], 0.7, 1.7, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([6.97, 6.58], [-6.49, 6.58], 0.9, 1.7, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([-6.49, 6.58], [-6.49, -3.31], 0.12, 1.7, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-6.49, 6.58], [-6.49, -3.31], 0.38, 1.7, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-6.49, 6.58], [-6.49, -3.31], 0.62, 1.7, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-6.49, 6.58], [-6.49, -3.31], 0.88, 1.7, 0.95, 3.95, mullions=1)  # other floor 1
    f.door([-6.49, -3.31], [6.97, -3.31], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-6.49, -3.31], [6.97, -3.31], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-6.49, 6.97, -3.31, 6.58, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '1 story; Overture h6 eave 4.5 ridge 7.'}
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
