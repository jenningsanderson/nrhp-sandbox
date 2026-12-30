#!/usr/bin/env python3
"""Jovita Land Company Model Home--Corbett House (04000158), Federal Way — individual manual sculpt.
Evidence read/seen: S7: 2-story American Foursquare, prominent hipped roof; Photo p1 is streetscape, house not clear — text-led.
Footprint: Overture 2026-12-16.0 GERS e6697b79-c7de-4d3a-9844-2d89a018e286, plan 14.3x9.9 m, fill 0.99, azimuth 90.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 6.5 m, total 9.5 m. 2 stories; Overture h5.0 low eave 6.5 ridge 9.5.
Gaps: Photo unclear; porch/dormer inferred Foursquare."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'e6697b79-c7de-4d3a-9844-2d89a018e286','version':2,
  'outline':[[-122.2760806,47.2755167],[-122.2760794,47.2756049],[-122.2762677,47.2756061],[-122.2762689,47.2755167],[-122.2760806,47.2755167]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '04000158', 'e6697b79-c7de-4d3a-9844-2d89a018e286', 'Jovita Land Company Model Home--Corbett House'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 6.5, 9.5

def build():
    f = Frame(GERS, 90.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-7.16, 7.16, -4.91, 4.97, 6.5)  # main mass 14.3x9.9 m
    f.hip_roof(-7.16, 7.16, -4.91, 4.97, 6.5, 9.5, 3.16, over=0.35)
    f.hip_roof(-5.5, 5.5, -7.31, -4.91, 3.6, 4.7, 0.72, over=0.25)  # porch roof
    f.column(-5.2, -7.01, 0, 3.2, r=0.14)  # porch column
    f.column(-1.73, -7.01, 0, 3.2, r=0.14)  # porch column
    f.column(1.73, -7.01, 0, 3.2, r=0.14)  # porch column
    f.column(5.2, -7.01, 0, 3.2, r=0.14)  # porch column
    f.walls_rect(-0.7, 0.7, -3.93, -2.33, 8, h0=6.1)  # dormer
    f.gable_roof(-0.7, 0.7, -3.93, -2.33, 8, 8.8, axis="y", over=0.15)
    f.rect([-0.7, -3.93], [0.7, -3.93], 0.5, 0.8, 6.6, 7.8)
    f.chimney(3.58, 1.52, 5, 10.4, w=0.85)
    f.rect([-7.16, -4.91], [7.16, -4.91], 0.12, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-7.16, -4.91], [7.16, -4.91], 0.88, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-7.16, -4.91], [7.16, -4.91], 0.12, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-7.16, -4.91], [7.16, -4.91], 0.38, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-7.16, -4.91], [7.16, -4.91], 0.62, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-7.16, -4.91], [7.16, -4.91], 0.88, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([7.16, -4.91], [7.16, 4.97], 0.17, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([7.16, -4.91], [7.16, 4.97], 0.5, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([7.16, -4.91], [7.16, 4.97], 0.83, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([7.16, -4.91], [7.16, 4.97], 0.17, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([7.16, -4.91], [7.16, 4.97], 0.5, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([7.16, -4.91], [7.16, 4.97], 0.83, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([7.16, 4.97], [-7.16, 4.97], 0.17, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([7.16, 4.97], [-7.16, 4.97], 0.5, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([7.16, 4.97], [-7.16, 4.97], 0.83, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([7.16, 4.97], [-7.16, 4.97], 0.17, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([7.16, 4.97], [-7.16, 4.97], 0.5, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([7.16, 4.97], [-7.16, 4.97], 0.83, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([-7.16, 4.97], [-7.16, -4.91], 0.17, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-7.16, 4.97], [-7.16, -4.91], 0.5, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-7.16, 4.97], [-7.16, -4.91], 0.83, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-7.16, 4.97], [-7.16, -4.91], 0.17, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-7.16, 4.97], [-7.16, -4.91], 0.5, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-7.16, 4.97], [-7.16, -4.91], 0.83, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.door([-7.16, -4.91], [7.16, -4.91], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-7.16, -4.91], [7.16, -4.91], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-7.16, 7.16, -4.91, 4.97, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories; Overture h5.0 low eave 6.5 ridge 9.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Photo unclear; porch/dormer inferred Foursquare.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
