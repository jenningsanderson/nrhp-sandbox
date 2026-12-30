#!/usr/bin/env python3
"""Dearborn, Henry H., House (97001672), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2.5 stories+basement, stucco walls, enclosed verandah around east, rectangular plan; Photo p1 viewed: stucco house, wide-eaved hip roof, dormers, chimney, curved verandah corner.
Footprint: Overture 2026-12-16.0 GERS 0ab10fe1-455f-4a22-860b-7890168b2326, plan 20.8x14.4 m, fill 0.83, azimuth 63.8 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8.5 m, total 11.5 m. 2.5 stories; Overture h12.1, eave 8.5 ridge 11.5.
Gaps: Verandah curve squared; dormers simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'0ab10fe1-455f-4a22-860b-7890168b2326','version':3,
  'outline':[[-122.3254145,47.610988],[-122.3256411,47.6108949],[-122.3255687,47.610814],[-122.3255412,47.6108244],[-122.3255352,47.610818],[-122.325503,47.6108298],[-122.3254902,47.6108176],[-122.3253575,47.6108727],[-122.3253481,47.6108777],[-122.3253394,47.6108849],[-122.3253367,47.6108931],[-122.3253387,47.6109026],[-122.325344,47.6109116],[-122.3254145,47.610988]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '97001672', '0ab10fe1-455f-4a22-860b-7890168b2326', 'Dearborn, Henry H., House'
WALL, ROOF, ACCENT = (0.88, 0.82, 0.7, 1), (0.4, 0.38, 0.34, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8.5, 11.5

def build():
    f = Frame(GERS, 63.8)  # u along principal facade azimuth, v depth
    f.walls_rect(-11.27, 7.69, -3.14, 9.97, 8.5)  # main mass 19.0x13.1 m
    f.hip_roof(-11.27, 7.69, -3.14, 9.97, 8.5, 11.5, 4.2, over=0.35)
    f.hip_roof(-6.89, 7.11, -5.34, -3.14, 3.6, 4.7, 0.66, over=0.25)  # porch roof
    f.walls_rect(-6.89, 7.11, -5.34, -3.14, 3.1, sides=("s","e","w"))  # enclosed porch
    f.walls_rect(7.69, 8.89, 0.92, 5.92, 6.5)  # projecting bay
    f.hip_roof(7.69, 8.89, 0.92, 5.92, 6.5, 7.3, 0.36, over=0.15)
    f.rect([8.89, 0.92], [8.89, 5.92], 0.5, 3, 1.0, 5.9, mullions=2)
    f.chimney(1.06, 4.73, 7, 12.6, w=0.85)
    f.walls_rect(-7.23, -5.83, -1.58, 0.02, 10, h0=8.1)  # dormer
    f.gable_roof(-7.23, -5.83, -1.58, 0.02, 10, 10.8, axis="y", over=0.15)
    f.rect([-7.23, -1.58], [-5.83, -1.58], 0.5, 0.8, 8.6, 9.8)
    f.walls_rect(2.25, 3.65, -1.58, 0.02, 10, h0=8.1)  # dormer
    f.gable_roof(2.25, 3.65, -1.58, 0.02, 10, 10.8, axis="y", over=0.15)
    f.rect([2.25, -1.58], [3.65, -1.58], 0.5, 0.8, 8.6, 9.8)
    f.rect([-11.27, -3.14], [7.69, -3.14], 0.1, 1.3, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-11.27, -3.14], [7.69, -3.14], 0.3, 1.3, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-11.27, -3.14], [7.69, -3.14], 0.7, 1.3, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-11.27, -3.14], [7.69, -3.14], 0.9, 1.3, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-11.27, -3.14], [7.69, -3.14], 0.1, 1.3, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-11.27, -3.14], [7.69, -3.14], 0.3, 1.3, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-11.27, -3.14], [7.69, -3.14], 0.5, 1.3, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-11.27, -3.14], [7.69, -3.14], 0.7, 1.3, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-11.27, -3.14], [7.69, -3.14], 0.9, 1.3, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-11.27, -3.14], [7.69, -3.14], 0.1, 1.3, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-11.27, -3.14], [7.69, -3.14], 0.3, 1.3, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-11.27, -3.14], [7.69, -3.14], 0.5, 1.3, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-11.27, -3.14], [7.69, -3.14], 0.7, 1.3, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-11.27, -3.14], [7.69, -3.14], 0.9, 1.3, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([7.69, -3.14], [7.69, 9.97], 0.12, 1.3, 0.95, 2.28, mullions=1)  # side floor 1
    f.rect([7.69, -3.14], [7.69, 9.97], 0.38, 1.3, 0.95, 2.28, mullions=1)  # side floor 1
    f.rect([7.69, -3.14], [7.69, 9.97], 0.62, 1.3, 0.95, 2.28, mullions=1)  # side floor 1
    f.rect([7.69, -3.14], [7.69, 9.97], 0.88, 1.3, 0.95, 2.28, mullions=1)  # side floor 1
    f.rect([7.69, -3.14], [7.69, 9.97], 0.12, 1.3, 3.78, 5.12, mullions=1)  # side floor 2
    f.rect([7.69, -3.14], [7.69, 9.97], 0.38, 1.3, 3.78, 5.12, mullions=1)  # side floor 2
    f.rect([7.69, -3.14], [7.69, 9.97], 0.62, 1.3, 3.78, 5.12, mullions=1)  # side floor 2
    f.rect([7.69, -3.14], [7.69, 9.97], 0.88, 1.3, 3.78, 5.12, mullions=1)  # side floor 2
    f.rect([7.69, -3.14], [7.69, 9.97], 0.12, 1.3, 6.62, 7.95, mullions=1)  # side floor 3
    f.rect([7.69, -3.14], [7.69, 9.97], 0.38, 1.3, 6.62, 7.95, mullions=1)  # side floor 3
    f.rect([7.69, -3.14], [7.69, 9.97], 0.62, 1.3, 6.62, 7.95, mullions=1)  # side floor 3
    f.rect([7.69, -3.14], [7.69, 9.97], 0.88, 1.3, 6.62, 7.95, mullions=1)  # side floor 3
    f.rect([7.69, 9.97], [-11.27, 9.97], 0.12, 1.3, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([7.69, 9.97], [-11.27, 9.97], 0.38, 1.3, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([7.69, 9.97], [-11.27, 9.97], 0.62, 1.3, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([7.69, 9.97], [-11.27, 9.97], 0.88, 1.3, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([7.69, 9.97], [-11.27, 9.97], 0.12, 1.3, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([7.69, 9.97], [-11.27, 9.97], 0.38, 1.3, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([7.69, 9.97], [-11.27, 9.97], 0.62, 1.3, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([7.69, 9.97], [-11.27, 9.97], 0.88, 1.3, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([7.69, 9.97], [-11.27, 9.97], 0.12, 1.3, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([7.69, 9.97], [-11.27, 9.97], 0.38, 1.3, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([7.69, 9.97], [-11.27, 9.97], 0.62, 1.3, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([7.69, 9.97], [-11.27, 9.97], 0.88, 1.3, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([-11.27, 9.97], [-11.27, -3.14], 0.12, 1.3, 0.95, 2.28, mullions=1)  # other floor 1
    f.rect([-11.27, 9.97], [-11.27, -3.14], 0.38, 1.3, 0.95, 2.28, mullions=1)  # other floor 1
    f.rect([-11.27, 9.97], [-11.27, -3.14], 0.62, 1.3, 0.95, 2.28, mullions=1)  # other floor 1
    f.rect([-11.27, 9.97], [-11.27, -3.14], 0.88, 1.3, 0.95, 2.28, mullions=1)  # other floor 1
    f.rect([-11.27, 9.97], [-11.27, -3.14], 0.12, 1.3, 3.78, 5.12, mullions=1)  # other floor 2
    f.rect([-11.27, 9.97], [-11.27, -3.14], 0.38, 1.3, 3.78, 5.12, mullions=1)  # other floor 2
    f.rect([-11.27, 9.97], [-11.27, -3.14], 0.62, 1.3, 3.78, 5.12, mullions=1)  # other floor 2
    f.rect([-11.27, 9.97], [-11.27, -3.14], 0.88, 1.3, 3.78, 5.12, mullions=1)  # other floor 2
    f.rect([-11.27, 9.97], [-11.27, -3.14], 0.12, 1.3, 6.62, 7.95, mullions=1)  # other floor 3
    f.rect([-11.27, 9.97], [-11.27, -3.14], 0.38, 1.3, 6.62, 7.95, mullions=1)  # other floor 3
    f.rect([-11.27, 9.97], [-11.27, -3.14], 0.62, 1.3, 6.62, 7.95, mullions=1)  # other floor 3
    f.rect([-11.27, 9.97], [-11.27, -3.14], 0.88, 1.3, 6.62, 7.95, mullions=1)  # other floor 3
    f.door([-11.27, -3.14], [7.69, -3.14], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-11.27, -3.14], [7.69, -3.14], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-11.27, 7.69, -3.14, 9.97, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2.5 stories; Overture h12.1, eave 8.5 ridge 11.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Verandah curve squared; dormers simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
