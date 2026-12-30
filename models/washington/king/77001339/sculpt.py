#!/usr/bin/env python3
"""Merrill, R. D., House (77001339), Seattle — individual manual sculpt.
Evidence read/seen: S7: stuccoed brick Colonial Revival, basement+2.5 stories concrete foundation, white cement stucco; Photo p1 viewed: white classical house, pediment, regular windows, garden. Match provisional low.
Footprint: Overture 2026-12-16.0 GERS 66c3f8b7-474e-4af6-aa08-164868c99333, plan 29.5x15.4 m, fill 0.88, azimuth 178.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8.5 m, total 11 m. 2.5 stories; Overture h8.4 eave 8.5 ridge 11.
Gaps: Provisional match; garden excluded."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'66c3f8b7-474e-4af6-aa08-164868c99333','version':2,
  'outline':[[-122.3226526,47.627478],[-122.3226486,47.6276958],[-122.3226836,47.6276961],[-122.3226828,47.62774],[-122.3228278,47.6277412],[-122.3228286,47.6277011],[-122.3228398,47.6277012],[-122.3228438,47.6274795],[-122.3226526,47.627478]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '77001339', '66c3f8b7-474e-4af6-aa08-164868c99333', 'Merrill, R. D., House'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8.5, 11

def build():
    f = Frame(GERS, 178.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-9.8, 19.69, -7.57, 7.82, 8.5)  # main mass 29.5x15.4 m
    f.hip_roof(-9.8, 19.69, -7.57, 7.82, 8.5, 11, 4.92, over=0.35)
    f.walls_rect(-0.06, 9.94, -8.17, -5.07, 8.5)  # front gable projection
    f.gable_roof(-0.06, 9.94, -8.17, -5.07, 8.5, 11.5, axis="y", over=0.3)
    f.gable_roof(-0.06, 9.94, -10.17, -7.57, 4.2, 5.6, axis="y", over=0.25)  # porch roof
    f.column(0.24, -9.87, 0, 3.8, r=0.14)  # porch column
    f.column(3.38, -9.87, 0, 3.8, r=0.14)  # porch column
    f.column(6.51, -9.87, 0, 3.8, r=0.14)  # porch column
    f.column(9.64, -9.87, 0, 3.8, r=0.14)  # porch column
    f.chimney(-5.38, 1.66, 7, 12, w=0.85)
    f.chimney(15.27, 1.66, 7, 12, w=0.85)
    f.walls_rect(-5.59, -4.19, -5.6, -4, 10, h0=8.1)  # dormer
    f.gable_roof(-5.59, -4.19, -5.6, -4, 10, 10.8, axis="y", over=0.15)
    f.rect([-5.59, -5.6], [-4.19, -5.6], 0.5, 0.8, 8.6, 9.8)
    f.walls_rect(4.24, 5.64, -5.6, -4, 10, h0=8.1)  # dormer
    f.gable_roof(4.24, 5.64, -5.6, -4, 10, 10.8, axis="y", over=0.15)
    f.rect([4.24, -5.6], [5.64, -5.6], 0.5, 0.8, 8.6, 9.8)
    f.walls_rect(14.07, 15.47, -5.6, -4, 10, h0=8.1)  # dormer
    f.gable_roof(14.07, 15.47, -5.6, -4, 10, 10.8, axis="y", over=0.15)
    f.rect([14.07, -5.6], [15.47, -5.6], 0.5, 0.8, 8.6, 9.8)
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.07, 1.4, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.21, 1.4, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.36, 1.4, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.64, 1.4, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.79, 1.4, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.93, 1.4, 0.95, 2.28, mullions=1)  # front floor 1
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.07, 1.4, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.21, 1.4, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.36, 1.4, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.5, 1.4, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.64, 1.4, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.79, 1.4, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.93, 1.4, 3.78, 5.12, mullions=1)  # front floor 2
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.07, 1.4, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.21, 1.4, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.36, 1.4, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.5, 1.4, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.64, 1.4, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.79, 1.4, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([-9.8, -7.57], [19.69, -7.57], 0.93, 1.4, 6.62, 7.95, mullions=1)  # front floor 3
    f.rect([19.69, -7.57], [19.69, 7.82], 0.12, 1.4, 0.95, 2.28, mullions=1)  # side floor 1
    f.rect([19.69, -7.57], [19.69, 7.82], 0.38, 1.4, 0.95, 2.28, mullions=1)  # side floor 1
    f.rect([19.69, -7.57], [19.69, 7.82], 0.62, 1.4, 0.95, 2.28, mullions=1)  # side floor 1
    f.rect([19.69, -7.57], [19.69, 7.82], 0.88, 1.4, 0.95, 2.28, mullions=1)  # side floor 1
    f.rect([19.69, -7.57], [19.69, 7.82], 0.12, 1.4, 3.78, 5.12, mullions=1)  # side floor 2
    f.rect([19.69, -7.57], [19.69, 7.82], 0.38, 1.4, 3.78, 5.12, mullions=1)  # side floor 2
    f.rect([19.69, -7.57], [19.69, 7.82], 0.62, 1.4, 3.78, 5.12, mullions=1)  # side floor 2
    f.rect([19.69, -7.57], [19.69, 7.82], 0.88, 1.4, 3.78, 5.12, mullions=1)  # side floor 2
    f.rect([19.69, -7.57], [19.69, 7.82], 0.12, 1.4, 6.62, 7.95, mullions=1)  # side floor 3
    f.rect([19.69, -7.57], [19.69, 7.82], 0.38, 1.4, 6.62, 7.95, mullions=1)  # side floor 3
    f.rect([19.69, -7.57], [19.69, 7.82], 0.62, 1.4, 6.62, 7.95, mullions=1)  # side floor 3
    f.rect([19.69, -7.57], [19.69, 7.82], 0.88, 1.4, 6.62, 7.95, mullions=1)  # side floor 3
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.08, 1.4, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.25, 1.4, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.42, 1.4, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.58, 1.4, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.75, 1.4, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.92, 1.4, 0.95, 2.28, mullions=1)  # back floor 1
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.08, 1.4, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.25, 1.4, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.42, 1.4, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.58, 1.4, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.75, 1.4, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.92, 1.4, 3.78, 5.12, mullions=1)  # back floor 2
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.08, 1.4, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.25, 1.4, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.42, 1.4, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.58, 1.4, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.75, 1.4, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([19.69, 7.82], [-9.8, 7.82], 0.92, 1.4, 6.62, 7.95, mullions=1)  # back floor 3
    f.rect([-9.8, 7.82], [-9.8, -7.57], 0.12, 1.4, 0.95, 2.28, mullions=1)  # other floor 1
    f.rect([-9.8, 7.82], [-9.8, -7.57], 0.38, 1.4, 0.95, 2.28, mullions=1)  # other floor 1
    f.rect([-9.8, 7.82], [-9.8, -7.57], 0.62, 1.4, 0.95, 2.28, mullions=1)  # other floor 1
    f.rect([-9.8, 7.82], [-9.8, -7.57], 0.88, 1.4, 0.95, 2.28, mullions=1)  # other floor 1
    f.rect([-9.8, 7.82], [-9.8, -7.57], 0.12, 1.4, 3.78, 5.12, mullions=1)  # other floor 2
    f.rect([-9.8, 7.82], [-9.8, -7.57], 0.38, 1.4, 3.78, 5.12, mullions=1)  # other floor 2
    f.rect([-9.8, 7.82], [-9.8, -7.57], 0.62, 1.4, 3.78, 5.12, mullions=1)  # other floor 2
    f.rect([-9.8, 7.82], [-9.8, -7.57], 0.88, 1.4, 3.78, 5.12, mullions=1)  # other floor 2
    f.rect([-9.8, 7.82], [-9.8, -7.57], 0.12, 1.4, 6.62, 7.95, mullions=1)  # other floor 3
    f.rect([-9.8, 7.82], [-9.8, -7.57], 0.38, 1.4, 6.62, 7.95, mullions=1)  # other floor 3
    f.rect([-9.8, 7.82], [-9.8, -7.57], 0.62, 1.4, 6.62, 7.95, mullions=1)  # other floor 3
    f.rect([-9.8, 7.82], [-9.8, -7.57], 0.88, 1.4, 6.62, 7.95, mullions=1)  # other floor 3
    f.door([-9.8, -7.57], [19.69, -7.57], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-9.8, -7.57], [19.69, -7.57], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-9.8, 19.69, -7.57, 7.82, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2.5 stories; Overture h8.4 eave 8.5 ridge 11.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Provisional match; garden excluded.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
