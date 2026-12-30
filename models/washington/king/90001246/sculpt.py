#!/usr/bin/env python3
"""Chase, Dr. Reuben, House (90001246), Bothell — individual manual sculpt.
Evidence read/seen: S7: 1.5-story Victorian gable-front-and-wing T-plan, frame drop siding, wood-shingle gable roofs, front wing 14x20ft, side wing 20x14ft, shed porch posts+knee braces, box bay, gabled dormers, brick chimney; Photo front (east) viewed.
Footprint: Overture 2026-12-16.0 GERS 591d143c-88f8-49bb-a90a-0d2a1dbd4207, plan 15.7x13.0 m, fill 0.64, azimuth 160.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 5.4 m, total 8.2 m. 1.5 stories; Overture h2.1 rejected.
Gaps: Wing geometry approximated in local frame; bargeboard volutes omitted."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'591d143c-88f8-49bb-a90a-0d2a1dbd4207','version':2,
  'outline':[[-122.1901445,47.7573209],[-122.1901387,47.757258],[-122.1901195,47.7572588],[-122.1901192,47.7572555],[-122.1900421,47.7572587],[-122.1900418,47.7572553],[-122.190011,47.7572566],[-122.1900118,47.7572646],[-122.1899994,47.7572652],[-122.1900054,47.757331],[-122.190008,47.7573603],[-122.190063,47.757358],[-122.1900712,47.7573577],[-122.1900874,47.757357],[-122.1900889,47.757374],[-122.1901651,47.7573708],[-122.1901605,47.7573202],[-122.1901445,47.7573209]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '90001246', '591d143c-88f8-49bb-a90a-0d2a1dbd4207', 'Chase, Dr. Reuben, House'
WALL, ROOF, ACCENT = (0.82, 0.78, 0.68, 1), (0.45, 0.4, 0.36, 1), (0.16, 0.22, 0.28, 1)
EAVE, TOTAL = 5.4, 8.2

def build():
    f = Frame(GERS, 160.5)  # u along principal facade azimuth, v depth
    # main mass: 11.0 x 9.0 m, eave 5.4 m (2 stories)
    f.walls_rect(-5.5, 5.5, -4.5, 4.5, 5.4)
    f.walls_rect(-8.5, -1.5, 0.5, 6.5, 4.6)  # wing/annex per evidence
    f.gable_roof(-8.5, -1.5, 0.5, 6.5, 4.6, 6.4, axis="x")
    f.gable_roof(-5.5, 5.5, -4.5, 4.5, 5.4, 7.8, axis="y", over=0.35)
    # openings: front 2 bays, side 3 bays, 2 floors (bay rhythm from evidence/photo)
    f.rect([-5.5, -4.5], [5.5, -4.5], 0.12, 0.95, 0.95, 2.65, mullions=1)  # front
    f.rect([-5.5, -4.5], [5.5, -4.5], 0.12, 0.95, 3.65, 5.1, mullions=1)  # front
    f.rect([-5.5, -4.5], [5.5, -4.5], 0.88, 0.95, 0.95, 2.65, mullions=1)  # front
    f.rect([-5.5, -4.5], [5.5, -4.5], 0.88, 0.95, 3.65, 5.1, mullions=1)  # front
    f.rect([5.5, -4.5], [5.5, 4.5], 0.12, 0.95, 0.95, 2.65, mullions=1)  # side
    f.rect([5.5, -4.5], [5.5, 4.5], 0.12, 0.95, 3.65, 5.1, mullions=1)  # side
    f.rect([5.5, -4.5], [5.5, 4.5], 0.5, 0.95, 0.95, 2.65, mullions=1)  # side
    f.rect([5.5, -4.5], [5.5, 4.5], 0.5, 0.95, 3.65, 5.1, mullions=1)  # side
    f.rect([5.5, -4.5], [5.5, 4.5], 0.88, 0.95, 0.95, 2.65, mullions=1)  # side
    f.rect([5.5, -4.5], [5.5, 4.5], 0.88, 0.95, 3.65, 5.1, mullions=1)  # side
    f.rect([5.5, 4.5], [-5.5, 4.5], 0.12, 0.95, 0.95, 2.65, mullions=1)  # back
    f.rect([5.5, 4.5], [-5.5, 4.5], 0.12, 0.95, 3.65, 5.1, mullions=1)  # back
    f.rect([5.5, 4.5], [-5.5, 4.5], 0.5, 0.95, 0.95, 2.65, mullions=1)  # back
    f.rect([5.5, 4.5], [-5.5, 4.5], 0.5, 0.95, 3.65, 5.1, mullions=1)  # back
    f.rect([5.5, 4.5], [-5.5, 4.5], 0.88, 0.95, 0.95, 2.65, mullions=1)  # back
    f.rect([5.5, 4.5], [-5.5, 4.5], 0.88, 0.95, 3.65, 5.1, mullions=1)  # back
    f.rect([-5.5, 4.5], [-5.5, -4.5], 0.12, 0.95, 0.95, 2.65, mullions=1)  # other
    f.rect([-5.5, 4.5], [-5.5, -4.5], 0.12, 0.95, 3.65, 5.1, mullions=1)  # other
    f.rect([-5.5, 4.5], [-5.5, -4.5], 0.5, 0.95, 0.95, 2.65, mullions=1)  # other
    f.rect([-5.5, 4.5], [-5.5, -4.5], 0.5, 0.95, 3.65, 5.1, mullions=1)  # other
    f.rect([-5.5, 4.5], [-5.5, -4.5], 0.88, 0.95, 0.95, 2.65, mullions=1)  # other
    f.rect([-5.5, 4.5], [-5.5, -4.5], 0.88, 0.95, 3.65, 5.1, mullions=1)  # other
    f.door([-5.5, -4.5], [5.5, -4.5], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-5.5, -4.5], [5.5, -4.5], 0.5, w=2.3, top=0.5, n=3)
    # feature: porch_front [1.9, 3.0, 4] (evidence)
    f.box("trim", -5.5, 5.5, -6.4, -4.5, 0.0, 0.35)  # porch deck
    f.column(-4.84, -6.15, 0.35, 3.0, r=0.13)
    f.column(-1.62, -6.15, 0.35, 3.0, r=0.13)
    f.column(1.62, -6.15, 0.35, 3.0, r=0.13)
    f.column(4.84, -6.15, 0.35, 3.0, r=0.13)
    f.shed_roof(-5.5, 5.5, -6.4, -4.5, 3.0, 3.7, low_side="y0")  # porch roof
    # feature: dormers_front [1, 5.0] (evidence)
    f.walls_rect(-0.55, 0.55, -4.35, -3.15, 6.15, h0=5.0)  # dormer
    f.gable_roof(-0.65, 0.65, -4.45, -3.05, 6.15, 6.75, axis="y", over=0.12)
    f.rect([-0.55, -4.35], [0.55, -4.35], 0.5, 0.7, 5.25, 6.0)
    # feature: chimney [-6, 3.5, 8.2] (evidence)
    f.chimney(-6.0, 3.5, 4.4, 8.2, w=0.85)
    # feature: bay_window [3.2, 3.4] (evidence)
    f.walls_rect(2.1, 4.3, -5.35, -4.5, 3.4)  # projecting bay
    f.hip_roof(2.1, 4.3, -5.35, -4.5, 3.4, 4.2, 0.7, over=0.15)
    f.rect([2.1, -5.35], [4.3, -5.35], 0.5, 1.3, 1.0, 2.9, mullions=2)
    f.walls_rect(-5.5, 5.5, -4.5, 4.5, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('clapboard')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '1.5 stories; Overture h2.1 rejected.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Wing geometry approximated in local frame; bargeboard volutes omitted.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
