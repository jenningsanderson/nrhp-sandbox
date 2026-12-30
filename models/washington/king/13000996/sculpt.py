#!/usr/bin/env python3
"""Dose, Charles P. and Ida, House (13000996), Seattle — individual manual sculpt.
Evidence read/seen: S7: brick/stucco/wood residence above grade, concrete stairs/driveway; Photos not digitized — text-only. Index match provisional, dist 1549m, footprint identity doubtful.
Footprint: Overture 2026-12-16.0 GERS af50e50e-9efd-4027-bc50-e65236de033d, plan 22.4x12.0 m, fill 0.72, azimuth 82.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 6.5 m, total 9.5 m. 2 stories assumed; Overture h7.1 eave 6.5 ridge 9.5.
Gaps: Text-only; footprint fit low (provisional far match), ships noted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'af50e50e-9efd-4027-bc50-e65236de033d','version':2,
  'outline':[[-122.3152317,47.5838987],[-122.3152288,47.583817],[-122.3152064,47.5838174],[-122.3151937,47.5838078],[-122.3151679,47.5838082],[-122.3151622,47.5838126],[-122.3151441,47.5838129],[-122.3151439,47.5838082],[-122.3151162,47.5838087],[-122.3151052,47.5838168],[-122.3150603,47.5838176],[-122.3150483,47.5838106],[-122.3149923,47.5838116],[-122.3149832,47.5838198],[-122.314956,47.5838203],[-122.3149569,47.5838468],[-122.3149378,47.5838471],[-122.3149387,47.5838726],[-122.3149522,47.5838724],[-122.3149532,47.5839007],[-122.3150051,47.5838998],[-122.3150048,47.5838939],[-122.3150606,47.583893],[-122.3150608,47.5839003],[-122.3151232,47.5838993],[-122.315123,47.583893],[-122.3151843,47.583892],[-122.3151845,47.5838994],[-122.3152317,47.5838987]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '13000996', 'af50e50e-9efd-4027-bc50-e65236de033d', 'Dose, Charles P. and Ida, House'
WALL, ROOF, ACCENT = (0.7, 0.58, 0.46, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 6.5, 9.5

def build():
    f = Frame(GERS, 82.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-9.91, 9.11, -4.18, 5.98, 6.5)  # main mass 19.0x10.2 m
    f.hip_roof(-9.91, 9.11, -4.18, 5.98, 6.5, 9.5, 3.25, over=0.35)
    f.hip_roof(-4.4, 3.6, -6.38, -4.18, 3.4, 4.5, 0.66, over=0.25)  # porch roof
    f.column(-4.1, -6.08, 0, 3, r=0.14)  # porch column
    f.column(-1.63, -6.08, 0, 3, r=0.14)  # porch column
    f.column(0.84, -6.08, 0, 3, r=0.14)  # porch column
    f.column(3.3, -6.08, 0, 3, r=0.14)  # porch column
    f.walls_rect(-8.1, -4.1, -5.18, -4.18, 5.5)  # projecting bay
    f.hip_roof(-8.1, -4.1, -5.18, -4.18, 5.5, 6.3, 0.3, over=0.15)
    f.rect([-8.1, -5.18], [-4.1, -5.18], 0.5, 2.4, 1.0, 4.9, mullions=2)
    f.chimney(4.36, 1.92, 5, 10.2, w=0.85)
    f.rect([-9.91, -4.18], [9.11, -4.18], 0.1, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-9.91, -4.18], [9.11, -4.18], 0.3, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-9.91, -4.18], [9.11, -4.18], 0.7, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-9.91, -4.18], [9.11, -4.18], 0.9, 1.1, 0.95, 2.7, mullions=1)  # front floor 1
    f.rect([-9.91, -4.18], [9.11, -4.18], 0.1, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-9.91, -4.18], [9.11, -4.18], 0.3, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-9.91, -4.18], [9.11, -4.18], 0.5, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-9.91, -4.18], [9.11, -4.18], 0.7, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([-9.91, -4.18], [9.11, -4.18], 0.9, 1.1, 4.2, 5.95, mullions=1)  # front floor 2
    f.rect([9.11, -4.18], [9.11, 5.98], 0.17, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([9.11, -4.18], [9.11, 5.98], 0.5, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([9.11, -4.18], [9.11, 5.98], 0.83, 1.1, 0.95, 2.7, mullions=1)  # side floor 1
    f.rect([9.11, -4.18], [9.11, 5.98], 0.17, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([9.11, -4.18], [9.11, 5.98], 0.5, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([9.11, -4.18], [9.11, 5.98], 0.83, 1.1, 4.2, 5.95, mullions=1)  # side floor 2
    f.rect([9.11, 5.98], [-9.91, 5.98], 0.12, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([9.11, 5.98], [-9.91, 5.98], 0.38, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([9.11, 5.98], [-9.91, 5.98], 0.62, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([9.11, 5.98], [-9.91, 5.98], 0.88, 1.1, 0.95, 2.7, mullions=1)  # back floor 1
    f.rect([9.11, 5.98], [-9.91, 5.98], 0.12, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([9.11, 5.98], [-9.91, 5.98], 0.38, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([9.11, 5.98], [-9.91, 5.98], 0.62, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([9.11, 5.98], [-9.91, 5.98], 0.88, 1.1, 4.2, 5.95, mullions=1)  # back floor 2
    f.rect([-9.91, 5.98], [-9.91, -4.18], 0.17, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-9.91, 5.98], [-9.91, -4.18], 0.5, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-9.91, 5.98], [-9.91, -4.18], 0.83, 1.1, 0.95, 2.7, mullions=1)  # other floor 1
    f.rect([-9.91, 5.98], [-9.91, -4.18], 0.17, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-9.91, 5.98], [-9.91, -4.18], 0.5, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.rect([-9.91, 5.98], [-9.91, -4.18], 0.83, 1.1, 4.2, 5.95, mullions=1)  # other floor 2
    f.door([-9.91, -4.18], [9.11, -4.18], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-9.91, -4.18], [9.11, -4.18], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-9.91, 9.11, -4.18, 5.98, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('brick')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '2 stories assumed; Overture h7.1 eave 6.5 ridge 9.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; footprint fit low (provisional far match), ships noted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
