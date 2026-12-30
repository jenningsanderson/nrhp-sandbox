#!/usr/bin/env python3
"""Ronald, Judge James T., House (75001859), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2-story frame Georgian Revival brick foundation, pedimented portico 4 fluted columns composite capitals; Photo p1 viewed white column house.
Footprint: Overture 2026-12-16.0 GERS f140c9a2-0ad0-4bf1-834c-38328ec5dc88, plan 19.5x22.8 m, fill 0.63, azimuth 154.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8.5 m, total 11.5 m. 2 stories; Overture h10.3 eave 8.5 ridge 11.5.
Gaps: Balcony simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'f140c9a2-0ad0-4bf1-834c-38328ec5dc88','version':1,
  'outline':[[-122.2939989,47.5984547],[-122.2939996,47.5985422],[-122.2940433,47.598542],[-122.2940434,47.5985609],[-122.2941073,47.5985606],[-122.2941074,47.5985715],[-122.2941152,47.5985715],[-122.2941153,47.5985833],[-122.2941693,47.5985831],[-122.2941693,47.5985735],[-122.2941773,47.5985735],[-122.2941772,47.5985675],[-122.2942211,47.5985674],[-122.2942211,47.5985573],[-122.2942679,47.5985571],[-122.2942676,47.598524],[-122.2942493,47.5985241],[-122.2942491,47.5985014],[-122.2942631,47.5985013],[-122.2942626,47.5984365],[-122.2941713,47.5984369],[-122.2941712,47.5984228],[-122.2941432,47.5984229],[-122.2941325,47.598416],[-122.2941132,47.598416],[-122.2941038,47.5984231],[-122.2940778,47.5984232],[-122.2940779,47.5984345],[-122.2940461,47.5984346],[-122.2940463,47.5984545],[-122.2939989,47.5984547]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '75001859', 'f140c9a2-0ad0-4bf1-834c-38328ec5dc88', 'Ronald, Judge James T., House'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8.5, 11.5

def build():
    f = Frame(GERS, 154.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-7.23, 8.24, -8.94, 9.19, 8.5)  # main mass 15.5x18.1 m
    f.hip_roof(-7.23, 8.24, -8.94, 9.19, 8.5, 11.5, 4.95, over=0.35)
    f.gable_roof(-5, 6, -11.94, -8.94, 8.5, 9.9, axis="y", over=0.25)  # porch roof
    f.column(-4.7, -11.64, 0, 8.1, r=0.14)  # porch column
    f.column(-1.23, -11.64, 0, 8.1, r=0.14)  # porch column
    f.column(2.23, -11.64, 0, 8.1, r=0.14)  # porch column
    f.column(5.7, -11.64, 0, 8.1, r=0.14)  # porch column
    f.chimney(5.14, 3.75, 7, 12.5, w=0.85)
    f.rect([-7.23, -8.94], [8.24, -8.94], 0.1, 1.4, 0.95, 3.7, mullions=1)  # front floor 1
    f.rect([-7.23, -8.94], [8.24, -8.94], 0.3, 1.4, 0.95, 3.7, mullions=1)  # front floor 1
    f.rect([-7.23, -8.94], [8.24, -8.94], 0.7, 1.4, 0.95, 3.7, mullions=1)  # front floor 1
    f.rect([-7.23, -8.94], [8.24, -8.94], 0.9, 1.4, 0.95, 3.7, mullions=1)  # front floor 1
    f.rect([-7.23, -8.94], [8.24, -8.94], 0.1, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-7.23, -8.94], [8.24, -8.94], 0.3, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-7.23, -8.94], [8.24, -8.94], 0.5, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-7.23, -8.94], [8.24, -8.94], 0.7, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-7.23, -8.94], [8.24, -8.94], 0.9, 1.4, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([8.24, -8.94], [8.24, 9.19], 0.12, 1.4, 0.95, 3.7, mullions=1)  # side floor 1
    f.rect([8.24, -8.94], [8.24, 9.19], 0.38, 1.4, 0.95, 3.7, mullions=1)  # side floor 1
    f.rect([8.24, -8.94], [8.24, 9.19], 0.62, 1.4, 0.95, 3.7, mullions=1)  # side floor 1
    f.rect([8.24, -8.94], [8.24, 9.19], 0.88, 1.4, 0.95, 3.7, mullions=1)  # side floor 1
    f.rect([8.24, -8.94], [8.24, 9.19], 0.12, 1.4, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([8.24, -8.94], [8.24, 9.19], 0.38, 1.4, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([8.24, -8.94], [8.24, 9.19], 0.62, 1.4, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([8.24, -8.94], [8.24, 9.19], 0.88, 1.4, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([8.24, 9.19], [-7.23, 9.19], 0.12, 1.4, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([8.24, 9.19], [-7.23, 9.19], 0.38, 1.4, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([8.24, 9.19], [-7.23, 9.19], 0.62, 1.4, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([8.24, 9.19], [-7.23, 9.19], 0.88, 1.4, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([8.24, 9.19], [-7.23, 9.19], 0.12, 1.4, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([8.24, 9.19], [-7.23, 9.19], 0.38, 1.4, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([8.24, 9.19], [-7.23, 9.19], 0.62, 1.4, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([8.24, 9.19], [-7.23, 9.19], 0.88, 1.4, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([-7.23, 9.19], [-7.23, -8.94], 0.12, 1.4, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-7.23, 9.19], [-7.23, -8.94], 0.38, 1.4, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-7.23, 9.19], [-7.23, -8.94], 0.62, 1.4, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-7.23, 9.19], [-7.23, -8.94], 0.88, 1.4, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-7.23, 9.19], [-7.23, -8.94], 0.12, 1.4, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-7.23, 9.19], [-7.23, -8.94], 0.38, 1.4, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-7.23, 9.19], [-7.23, -8.94], 0.62, 1.4, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-7.23, 9.19], [-7.23, -8.94], 0.88, 1.4, 5.2, 7.95, mullions=1)  # other floor 2
    f.door([-7.23, -8.94], [8.24, -8.94], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-7.23, -8.94], [8.24, -8.94], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-7.23, 8.24, -8.94, 9.19, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories; Overture h10.3 eave 8.5 ridge 11.5.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Balcony simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
