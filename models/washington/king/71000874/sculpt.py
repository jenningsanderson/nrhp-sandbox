#!/usr/bin/env python3
"""Fire Station No. 23 (71000874), Seattle — individual manual sculpt.
Evidence read/seen: S7: red brick fire station, tall first story for trucks, 5-story hose tower above green tile hip roof; Photo p1 viewed: arched apparatus doors, hip roof, tower.
Footprint: Overture 2026-12-16.0 GERS cd9daa0d-c1e6-4f00-8ec5-87fb5920ceb2, plan 32.0x29.6 m, fill 0.67, azimuth 5.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8 m, total 10.5 m. 2 stories+tower; Overture h9.0, eave 8 ridge 10.5 tower 16.
Gaps: Apparatus doors as ground arches."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'cd9daa0d-c1e6-4f00-8ec5-87fb5920ceb2','version':2,
  'outline':[[-122.3085438,47.6089202],[-122.3087171,47.608921],[-122.30872,47.6086414],[-122.3085432,47.6086406],[-122.3085426,47.6086984],[-122.3083528,47.6086975],[-122.3083516,47.6088085],[-122.3084423,47.608809],[-122.3084422,47.6088202],[-122.3084105,47.60882],[-122.3084103,47.6088413],[-122.308442,47.6088414],[-122.3084419,47.6088586],[-122.3085242,47.608859],[-122.3085239,47.6088833],[-122.3085442,47.6088834],[-122.3085438,47.6089202]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '71000874', 'cd9daa0d-c1e6-4f00-8ec5-87fb5920ceb2', 'Fire Station No. 23'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.3, 0.42, 0.36, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8, 10.5

def build():
    f = Frame(GERS, 5.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-17.17, 8.99, -9.29, 14.96, 8)  # main mass 26.2x24.2 m
    f.hip_roof(-17.17, 8.99, -9.29, 14.96, 8, 10.5, 7.76, over=0.35)
    f.walls_rect(-15.5, -11, 6.65, 11.15, 16)  # tower
    f.hip_roof(-15.5, -11, 6.65, 11.15, 16, 17.5, 2.15, over=0.3)
    f.chimney(5.07, 7.68, 6.5, 12, w=0.85)
    f.arch([-17.17, -9.29], [8.99, -9.29], 0.07, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-17.17, -9.29], [8.99, -9.29], 0.21, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-17.17, -9.29], [8.99, -9.29], 0.36, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-17.17, -9.29], [8.99, -9.29], 0.5, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-17.17, -9.29], [8.99, -9.29], 0.64, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-17.17, -9.29], [8.99, -9.29], 0.79, 2.2, 0.1, 3.7)  # ground arch front
    f.arch([-17.17, -9.29], [8.99, -9.29], 0.93, 2.2, 0.1, 3.7)  # ground arch front
    f.rect([-17.17, -9.29], [8.99, -9.29], 0.07, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-17.17, -9.29], [8.99, -9.29], 0.21, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-17.17, -9.29], [8.99, -9.29], 0.36, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-17.17, -9.29], [8.99, -9.29], 0.5, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-17.17, -9.29], [8.99, -9.29], 0.64, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-17.17, -9.29], [8.99, -9.29], 0.79, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-17.17, -9.29], [8.99, -9.29], 0.93, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([8.99, -9.29], [8.99, 14.96], 0.1, 1.1, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([8.99, -9.29], [8.99, 14.96], 0.3, 1.1, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([8.99, -9.29], [8.99, 14.96], 0.5, 1.1, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([8.99, -9.29], [8.99, 14.96], 0.7, 1.1, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([8.99, -9.29], [8.99, 14.96], 0.9, 1.1, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([8.99, -9.29], [8.99, 14.96], 0.1, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([8.99, -9.29], [8.99, 14.96], 0.3, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([8.99, -9.29], [8.99, 14.96], 0.5, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([8.99, -9.29], [8.99, 14.96], 0.7, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([8.99, -9.29], [8.99, 14.96], 0.9, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([8.99, 14.96], [-17.17, 14.96], 0.08, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([8.99, 14.96], [-17.17, 14.96], 0.25, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([8.99, 14.96], [-17.17, 14.96], 0.42, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([8.99, 14.96], [-17.17, 14.96], 0.58, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([8.99, 14.96], [-17.17, 14.96], 0.75, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([8.99, 14.96], [-17.17, 14.96], 0.92, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([8.99, 14.96], [-17.17, 14.96], 0.08, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([8.99, 14.96], [-17.17, 14.96], 0.25, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([8.99, 14.96], [-17.17, 14.96], 0.42, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([8.99, 14.96], [-17.17, 14.96], 0.58, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([8.99, 14.96], [-17.17, 14.96], 0.75, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([8.99, 14.96], [-17.17, 14.96], 0.92, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([-17.17, 14.96], [-17.17, -9.29], 0.1, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-17.17, 14.96], [-17.17, -9.29], 0.3, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-17.17, 14.96], [-17.17, -9.29], 0.5, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-17.17, 14.96], [-17.17, -9.29], 0.7, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-17.17, 14.96], [-17.17, -9.29], 0.9, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-17.17, 14.96], [-17.17, -9.29], 0.1, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-17.17, 14.96], [-17.17, -9.29], 0.3, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-17.17, 14.96], [-17.17, -9.29], 0.5, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-17.17, 14.96], [-17.17, -9.29], 0.7, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-17.17, 14.96], [-17.17, -9.29], 0.9, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.door([-17.17, -9.29], [8.99, -9.29], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-17.17, -9.29], [8.99, -9.29], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-17.17, 8.99, -9.29, 14.96, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": '2 stories+tower; Overture h9.0, eave 8 ridge 10.5 tower 16.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Apparatus doors as ground arches.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
