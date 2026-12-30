#!/usr/bin/env python3
"""Fir Lodge (100006070), Seattle — individual manual sculpt.
Evidence read/seen: Nomination Text+Photos NOT DIGITIZED. Overture footprint named Alki Homestead / Fir Lodge, h10.1; lodge massing from footprint only, labelled not-digitized low confidence.
Footprint: Overture 2026-12-16.0 GERS 4b53f8af-9b5b-4f75-a1ae-558cfbc9adfa, plan 28.0x24.5 m, fill 0.57, azimuth 64.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 7 m, total 10.1 m. Overture h10.1, eave 7 ridge 10.1 assumed.
Gaps: NOT DIGITIZED; log detail/form inferred."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'4b53f8af-9b5b-4f75-a1ae-558cfbc9adfa','version':2,
  'outline':[[-122.4109539,47.5785735],[-122.4109518,47.5786181],[-122.4111863,47.5786233],[-122.4111906,47.5785353],[-122.4112416,47.5785364],[-122.4112422,47.5785255],[-122.4112577,47.5785258],[-122.4112604,47.5784683],[-122.4111863,47.5784667],[-122.4111881,47.5784292],[-122.4111785,47.578429],[-122.4111787,47.578425],[-122.41105,47.5784221],[-122.411048,47.5784649],[-122.4109592,47.578463],[-122.4109539,47.5785735]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100006070', '4b53f8af-9b5b-4f75-a1ae-558cfbc9adfa', 'Fir Lodge'
WALL, ROOF, ACCENT = (0.52, 0.4, 0.3, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 7, 10.1

def build():
    f = Frame(GERS, 64.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-6.38, 14.78, -7.66, 10.83, 7)  # main mass 21.2x18.5 m
    f.hip_roof(-6.38, 14.78, -7.66, 10.83, 7, 10.1, 5.91, over=0.35)
    f.hip_roof(-1.8, 10.2, -10.26, -7.66, 3.8, 4.9, 0.78, over=0.25)  # porch roof
    f.column(-1.5, -9.96, 0, 3.4, r=0.14)  # porch column
    f.column(2.3, -9.96, 0, 3.4, r=0.14)  # porch column
    f.column(6.1, -9.96, 0, 3.4, r=0.14)  # porch column
    f.column(9.9, -9.96, 0, 3.4, r=0.14)  # porch column
    f.chimney(9.49, 3.43, 5.5, 11, w=1.1)
    f.rect([-6.38, -7.66], [14.78, -7.66], 0.08, 1.1, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-6.38, -7.66], [14.78, -7.66], 0.25, 1.1, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-6.38, -7.66], [14.78, -7.66], 0.75, 1.1, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-6.38, -7.66], [14.78, -7.66], 0.92, 1.1, 0.95, 2.95, mullions=1)  # front floor 1
    f.rect([-6.38, -7.66], [14.78, -7.66], 0.08, 1.1, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-6.38, -7.66], [14.78, -7.66], 0.25, 1.1, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-6.38, -7.66], [14.78, -7.66], 0.42, 1.1, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-6.38, -7.66], [14.78, -7.66], 0.58, 1.1, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-6.38, -7.66], [14.78, -7.66], 0.75, 1.1, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([-6.38, -7.66], [14.78, -7.66], 0.92, 1.1, 4.45, 6.45, mullions=1)  # front floor 2
    f.rect([14.78, -7.66], [14.78, 10.83], 0.1, 1.1, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([14.78, -7.66], [14.78, 10.83], 0.3, 1.1, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([14.78, -7.66], [14.78, 10.83], 0.5, 1.1, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([14.78, -7.66], [14.78, 10.83], 0.7, 1.1, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([14.78, -7.66], [14.78, 10.83], 0.9, 1.1, 0.95, 2.95, mullions=1)  # side floor 1
    f.rect([14.78, -7.66], [14.78, 10.83], 0.1, 1.1, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([14.78, -7.66], [14.78, 10.83], 0.3, 1.1, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([14.78, -7.66], [14.78, 10.83], 0.5, 1.1, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([14.78, -7.66], [14.78, 10.83], 0.7, 1.1, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([14.78, -7.66], [14.78, 10.83], 0.9, 1.1, 4.45, 6.45, mullions=1)  # side floor 2
    f.rect([14.78, 10.83], [-6.38, 10.83], 0.1, 1.1, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([14.78, 10.83], [-6.38, 10.83], 0.3, 1.1, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([14.78, 10.83], [-6.38, 10.83], 0.5, 1.1, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([14.78, 10.83], [-6.38, 10.83], 0.7, 1.1, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([14.78, 10.83], [-6.38, 10.83], 0.9, 1.1, 0.95, 2.95, mullions=1)  # back floor 1
    f.rect([14.78, 10.83], [-6.38, 10.83], 0.1, 1.1, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([14.78, 10.83], [-6.38, 10.83], 0.3, 1.1, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([14.78, 10.83], [-6.38, 10.83], 0.5, 1.1, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([14.78, 10.83], [-6.38, 10.83], 0.7, 1.1, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([14.78, 10.83], [-6.38, 10.83], 0.9, 1.1, 4.45, 6.45, mullions=1)  # back floor 2
    f.rect([-6.38, 10.83], [-6.38, -7.66], 0.1, 1.1, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.38, 10.83], [-6.38, -7.66], 0.3, 1.1, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.38, 10.83], [-6.38, -7.66], 0.5, 1.1, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.38, 10.83], [-6.38, -7.66], 0.7, 1.1, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.38, 10.83], [-6.38, -7.66], 0.9, 1.1, 0.95, 2.95, mullions=1)  # other floor 1
    f.rect([-6.38, 10.83], [-6.38, -7.66], 0.1, 1.1, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-6.38, 10.83], [-6.38, -7.66], 0.3, 1.1, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-6.38, 10.83], [-6.38, -7.66], 0.5, 1.1, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-6.38, 10.83], [-6.38, -7.66], 0.7, 1.1, 4.45, 6.45, mullions=1)  # other floor 2
    f.rect([-6.38, 10.83], [-6.38, -7.66], 0.9, 1.1, 4.45, 6.45, mullions=1)  # other floor 2
    f.door([-6.38, -7.66], [14.78, -7.66], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-6.38, -7.66], [14.78, -7.66], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-6.38, 14.78, -7.66, 10.83, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": 'Overture h10.1, eave 7 ridge 10.1 assumed.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'NOT DIGITIZED; log detail/form inferred.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
