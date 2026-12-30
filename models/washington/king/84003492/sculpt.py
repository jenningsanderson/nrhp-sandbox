#!/usr/bin/env python3
"""Olson, Louis and Ellen, House (84003492), Enumclaw — individual manual sculpt.
Evidence read/seen: S7: 2.5-story wood-frame classic box 42x29ft, hip roof 2 dormers, raised concrete foundation, hip extensions; Photo p1 viewed distant house.
Footprint: Overture 2026-12-16.0 GERS c2e1d7d8-82a8-4234-8200-6ce2912129a2, plan 24.4x16.7 m, fill 0.68, azimuth 21.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 7.5 m, total 11 m. 2.5 stories; Overture h10.2 eave 7.5 ridge 11.
Gaps: Extensions simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'c2e1d7d8-82a8-4234-8200-6ce2912129a2','version':1,
  'outline':[[-121.9923616,47.2053587],[-121.9923789,47.2053672],[-121.9923553,47.2053894],[-121.9924452,47.2054336],[-121.9924688,47.2054115],[-121.9924863,47.2054202],[-121.9926391,47.205277],[-121.9925143,47.2052156],[-121.9925009,47.2052282],[-121.9924711,47.2052135],[-121.992402,47.2052782],[-121.9924318,47.2052929],[-121.9923616,47.2053587]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '84003492', 'c2e1d7d8-82a8-4234-8200-6ce2912129a2', 'Olson, Louis and Ellen, House'
WALL, ROOF, ACCENT = (0.9, 0.87, 0.8, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 7.5, 11

def build():
    f = Frame(GERS, 21.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-7, 5.8, -1.58, 7.22, 7.5)  # main mass 12.8x8.8 m
    f.hip_roof(-7, 5.8, -1.58, 7.22, 7.5, 11, 2.82, over=0.35)
    f.hip_roof(-6.1, 4.9, -3.98, -1.58, 3.8, 4.9, 0.72, over=0.25)  # porch roof
    f.column(-5.8, -3.68, 0, 3.4, r=0.14)  # porch column
    f.column(-2.34, -3.68, 0, 3.4, r=0.14)  # porch column
    f.column(1.13, -3.68, 0, 3.4, r=0.14)  # porch column
    f.column(4.6, -3.68, 0, 3.4, r=0.14)  # porch column
    f.walls_rect(-4.5, -3.1, -0.79, 0.81, 9, h0=7.1)  # dormer
    f.gable_roof(-4.5, -3.1, -0.79, 0.81, 9, 9.8, axis="y", over=0.15)
    f.rect([-4.5, -0.79], [-3.1, -0.79], 0.5, 0.8, 7.6, 8.8)
    f.walls_rect(1.9, 3.3, -0.79, 0.81, 9, h0=7.1)  # dormer
    f.gable_roof(1.9, 3.3, -0.79, 0.81, 9, 9.8, axis="y", over=0.15)
    f.rect([1.9, -0.79], [3.3, -0.79], 0.5, 0.8, 7.6, 8.8)
    f.chimney(2.6, 3.7, 6, 11.8, w=0.85)
    f.rect([-7, -1.58], [5.8, -1.58], 0.12, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-7, -1.58], [5.8, -1.58], 0.88, 1.1, 0.7, 1.95, mullions=1)  # front floor 1
    f.rect([-7, -1.58], [5.8, -1.58], 0.12, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-7, -1.58], [5.8, -1.58], 0.38, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-7, -1.58], [5.8, -1.58], 0.62, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-7, -1.58], [5.8, -1.58], 0.88, 1.1, 3.2, 4.45, mullions=1)  # front floor 2
    f.rect([-7, -1.58], [5.8, -1.58], 0.12, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([-7, -1.58], [5.8, -1.58], 0.38, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([-7, -1.58], [5.8, -1.58], 0.62, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([-7, -1.58], [5.8, -1.58], 0.88, 1.1, 5.7, 6.95, mullions=1)  # front floor 3
    f.rect([5.8, -1.58], [5.8, 7.22], 0.17, 1.1, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([5.8, -1.58], [5.8, 7.22], 0.5, 1.1, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([5.8, -1.58], [5.8, 7.22], 0.83, 1.1, 0.7, 1.95, mullions=1)  # side floor 1
    f.rect([5.8, -1.58], [5.8, 7.22], 0.17, 1.1, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([5.8, -1.58], [5.8, 7.22], 0.5, 1.1, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([5.8, -1.58], [5.8, 7.22], 0.83, 1.1, 3.2, 4.45, mullions=1)  # side floor 2
    f.rect([5.8, -1.58], [5.8, 7.22], 0.17, 1.1, 5.7, 6.95, mullions=1)  # side floor 3
    f.rect([5.8, -1.58], [5.8, 7.22], 0.5, 1.1, 5.7, 6.95, mullions=1)  # side floor 3
    f.rect([5.8, -1.58], [5.8, 7.22], 0.83, 1.1, 5.7, 6.95, mullions=1)  # side floor 3
    f.rect([5.8, 7.22], [-7, 7.22], 0.17, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([5.8, 7.22], [-7, 7.22], 0.5, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([5.8, 7.22], [-7, 7.22], 0.83, 1.1, 0.7, 1.95, mullions=1)  # back floor 1
    f.rect([5.8, 7.22], [-7, 7.22], 0.17, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([5.8, 7.22], [-7, 7.22], 0.5, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([5.8, 7.22], [-7, 7.22], 0.83, 1.1, 3.2, 4.45, mullions=1)  # back floor 2
    f.rect([5.8, 7.22], [-7, 7.22], 0.17, 1.1, 5.7, 6.95, mullions=1)  # back floor 3
    f.rect([5.8, 7.22], [-7, 7.22], 0.5, 1.1, 5.7, 6.95, mullions=1)  # back floor 3
    f.rect([5.8, 7.22], [-7, 7.22], 0.83, 1.1, 5.7, 6.95, mullions=1)  # back floor 3
    f.rect([-7, 7.22], [-7, -1.58], 0.17, 1.1, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-7, 7.22], [-7, -1.58], 0.5, 1.1, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-7, 7.22], [-7, -1.58], 0.83, 1.1, 0.7, 1.95, mullions=1)  # other floor 1
    f.rect([-7, 7.22], [-7, -1.58], 0.17, 1.1, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-7, 7.22], [-7, -1.58], 0.5, 1.1, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-7, 7.22], [-7, -1.58], 0.83, 1.1, 3.2, 4.45, mullions=1)  # other floor 2
    f.rect([-7, 7.22], [-7, -1.58], 0.17, 1.1, 5.7, 6.95, mullions=1)  # other floor 3
    f.rect([-7, 7.22], [-7, -1.58], 0.5, 1.1, 5.7, 6.95, mullions=1)  # other floor 3
    f.rect([-7, 7.22], [-7, -1.58], 0.83, 1.1, 5.7, 6.95, mullions=1)  # other floor 3
    f.door([-7, -1.58], [5.8, -1.58], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-7, -1.58], [5.8, -1.58], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-7, 5.8, -1.58, 7.22, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2.5 stories; Overture h10.2 eave 7.5 ridge 11.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Extensions simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
