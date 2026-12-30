#!/usr/bin/env python3
"""Bowles, Jesse C., House (86003162), Seattle — individual manual sculpt.
Evidence read/seen: S7: 3-story+attic Tudor brick residence (Loveless 1925), appended garage N, polygonal bay W; Photos p1 west/street facade viewed: steep shingled gables, half-timbered gable ends, tall arched windows.
Footprint: Overture 2026-12-16.0 GERS b289218c-acab-4a69-b970-6dafb9450c26, plan 36.4x15.5 m, fill 0.57, azimuth 160.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8.6 m, total 12.4 m. 3 stories+attic; Overture h6.5 rejected as eave-only/ML, eave 8.6 ridge 11.6 by photo proportion.
Gaps: Garage/greenhouse excluded; plan simplified from footprint fill 0.57; half-timbering simplified to trim bands."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'b289218c-acab-4a69-b970-6dafb9450c26','version':2,
  'outline':[[-122.2851508,47.5803726],[-122.2850558,47.5803749],[-122.2850633,47.5804684],[-122.2850433,47.5804699],[-122.2850264,47.5804746],[-122.2850135,47.5804888],[-122.2850139,47.5805044],[-122.2850258,47.5805173],[-122.2850508,47.5805215],[-122.2850635,47.5805214],[-122.2850722,47.580603],[-122.2851122,47.5806017],[-122.2851774,47.5806945],[-122.285264,47.5806681],[-122.2852112,47.5806023],[-122.2852038,47.5805105],[-122.2852102,47.5805104],[-122.2852068,47.5804531],[-122.2851577,47.5804556],[-122.2851508,47.5803726]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '86003162', 'b289218c-acab-4a69-b970-6dafb9450c26', 'Bowles, Jesse C., House'
WALL, ROOF, ACCENT = (0.62, 0.5, 0.42, 1), (0.42, 0.36, 0.3, 1), (0.16, 0.22, 0.28, 1)
EAVE, TOTAL = 8.6, 12.4

def build():
    f = Frame(GERS, 160.9)  # u along principal facade azimuth, v depth
    # main mass: 27.4 x 11.7 m, eave 8.6 m (3 stories)
    f.walls_rect(-15.75, 11.7, -7.13, 4.6, 8.6)
    f.gable_roof(-15.75, 11.7, -7.13, 4.6, 8.6, 11.6, axis="x", over=0.35)
    # openings: front 6 bays, side 3 bays, 3 floors (bay rhythm from evidence/photo)
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.12, 1.1, 0.95, 2.75)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.12, 1.1, 3.82, 5.62)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.12, 1.1, 6.69, 8.3)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.272, 1.1, 0.95, 2.75)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.272, 1.1, 3.82, 5.62)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.272, 1.1, 6.69, 8.3)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.424, 1.1, 0.95, 2.75)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.424, 1.1, 3.82, 5.62)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.424, 1.1, 6.69, 8.3)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.576, 1.1, 0.95, 2.75)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.576, 1.1, 3.82, 5.62)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.576, 1.1, 6.69, 8.3)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.728, 1.1, 0.95, 2.75)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.728, 1.1, 3.82, 5.62)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.728, 1.1, 6.69, 8.3)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.88, 1.1, 0.95, 2.75)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.88, 1.1, 3.82, 5.62)  # front
    f.arch([-15.75, -7.13], [11.7, -7.13], 0.88, 1.1, 6.69, 8.3)  # front
    f.arch([11.7, -7.13], [11.7, 4.6], 0.12, 1.1, 0.95, 2.75)  # side
    f.arch([11.7, -7.13], [11.7, 4.6], 0.12, 1.1, 3.82, 5.62)  # side
    f.arch([11.7, -7.13], [11.7, 4.6], 0.12, 1.1, 6.69, 8.3)  # side
    f.arch([11.7, -7.13], [11.7, 4.6], 0.5, 1.1, 0.95, 2.75)  # side
    f.arch([11.7, -7.13], [11.7, 4.6], 0.5, 1.1, 3.82, 5.62)  # side
    f.arch([11.7, -7.13], [11.7, 4.6], 0.5, 1.1, 6.69, 8.3)  # side
    f.arch([11.7, -7.13], [11.7, 4.6], 0.88, 1.1, 0.95, 2.75)  # side
    f.arch([11.7, -7.13], [11.7, 4.6], 0.88, 1.1, 3.82, 5.62)  # side
    f.arch([11.7, -7.13], [11.7, 4.6], 0.88, 1.1, 6.69, 8.3)  # side
    f.arch([11.7, 4.6], [-15.75, 4.6], 0.12, 1.1, 0.95, 2.75)  # back
    f.arch([11.7, 4.6], [-15.75, 4.6], 0.12, 1.1, 3.82, 5.62)  # back
    f.arch([11.7, 4.6], [-15.75, 4.6], 0.12, 1.1, 6.69, 8.3)  # back
    f.arch([11.7, 4.6], [-15.75, 4.6], 0.5, 1.1, 0.95, 2.75)  # back
    f.arch([11.7, 4.6], [-15.75, 4.6], 0.5, 1.1, 3.82, 5.62)  # back
    f.arch([11.7, 4.6], [-15.75, 4.6], 0.5, 1.1, 6.69, 8.3)  # back
    f.arch([11.7, 4.6], [-15.75, 4.6], 0.88, 1.1, 0.95, 2.75)  # back
    f.arch([11.7, 4.6], [-15.75, 4.6], 0.88, 1.1, 3.82, 5.62)  # back
    f.arch([11.7, 4.6], [-15.75, 4.6], 0.88, 1.1, 6.69, 8.3)  # back
    f.arch([-15.75, 4.6], [-15.75, -7.13], 0.12, 1.1, 0.95, 2.75)  # other
    f.arch([-15.75, 4.6], [-15.75, -7.13], 0.12, 1.1, 3.82, 5.62)  # other
    f.arch([-15.75, 4.6], [-15.75, -7.13], 0.12, 1.1, 6.69, 8.3)  # other
    f.arch([-15.75, 4.6], [-15.75, -7.13], 0.5, 1.1, 0.95, 2.75)  # other
    f.arch([-15.75, 4.6], [-15.75, -7.13], 0.5, 1.1, 3.82, 5.62)  # other
    f.arch([-15.75, 4.6], [-15.75, -7.13], 0.5, 1.1, 6.69, 8.3)  # other
    f.arch([-15.75, 4.6], [-15.75, -7.13], 0.88, 1.1, 0.95, 2.75)  # other
    f.arch([-15.75, 4.6], [-15.75, -7.13], 0.88, 1.1, 3.82, 5.62)  # other
    f.arch([-15.75, 4.6], [-15.75, -7.13], 0.88, 1.1, 6.69, 8.3)  # other
    f.door([-15.75, -7.13], [11.7, -7.13], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-15.75, -7.13], [11.7, -7.13], 0.5, w=2.3, top=0.5, n=3)
    # feature: cross_gable [6, 7, 12.0] (evidence)
    f.walls_rect(0.47, 7.47, -7.13, 4.6, 8.6)  # cross-gable wing
    f.gable_roof(0.47, 7.47, -7.13, 4.6, 8.6, 12.0, axis="y")
    # feature: cross_gable [-8, 6, 11.4] (evidence)
    f.walls_rect(-13.03, -7.03, -7.13, 4.6, 8.6)  # cross-gable wing
    f.gable_roof(-13.03, -7.03, -7.13, 4.6, 8.6, 11.4, axis="y")
    # feature: chimney [-3, 0, 12.4] (evidence)
    f.chimney(-5.03, -1.27, 7.6, 12.4, w=0.85)
    # feature: bay_window [-10, 5.6] (evidence)
    f.walls_rect(-13.13, -10.93, -7.98, -7.13, 5.6)  # projecting bay
    f.hip_roof(-13.13, -10.93, -7.98, -7.13, 5.6, 6.4, 0.7, over=0.15)
    f.rect([-13.13, -7.98], [-10.93, -7.98], 0.5, 1.3, 1.0, 5.1, mullions=2)
    f.walls_rect(-15.75, 11.7, -7.13, 4.6, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '3 stories+attic; Overture h6.5 rejected as eave-only/ML, eave 8.6 ridge 11.6 by photo proportion.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Garage/greenhouse excluded; plan simplified from footprint fill 0.57; half-timbering simplified to trim bands.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
