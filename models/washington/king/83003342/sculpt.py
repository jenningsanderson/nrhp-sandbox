#!/usr/bin/env python3
"""Old Georgetown City Hall (83003342), Seattle — individual manual sculpt.
Evidence read/seen: S7: modest 2-story clinker brick city hall/fire station, buff quoins, clock tower most impressive feature; Photo p1 viewed corner brick block (tower removed in photo).
Footprint: Overture 2026-12-16.0 GERS 68d7f632-e25d-454b-a507-bb2d2384c703, plan 35.0x25.7 m, fill 0.63, azimuth 163.2 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8.5 m, total 10 m. 2 stories; Overture h8.1 eave 8.5 tower 16.
Gaps: Clock tower restored from text, simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'68d7f632-e25d-454b-a507-bb2d2384c703','version':2,
  'outline':[[-122.3158007,47.5476943],[-122.3159719,47.5476926],[-122.315971,47.5474117],[-122.3157159,47.5474142],[-122.3157173,47.5474805],[-122.315703,47.5474806],[-122.3157035,47.5475078],[-122.3157162,47.5475076],[-122.3157164,47.5475194],[-122.3156869,47.5475197],[-122.3156882,47.5475789],[-122.3157586,47.5475783],[-122.3157602,47.547657],[-122.3158007,47.5476943]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '83003342', '68d7f632-e25d-454b-a507-bb2d2384c703', 'Old Georgetown City Hall'
WALL, ROOF, ACCENT = (0.46, 0.32, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8.5, 10

def build():
    f = Frame(GERS, 163.2)  # u along principal facade azimuth, v depth
    f.walls_rect(-16.9, 10.89, -16.52, 3.87, 8.5)  # main mass 27.8x20.4 m
    f.flat_roof(-16.9, 10.89, -16.52, 3.87, 8.62)
    f.walls_rect(-16.38, -11.88, -15.71, -11.21, 14)  # tower
    f.hip_roof(-16.38, -11.88, -15.71, -11.21, 14, 16.5, 2.15, over=0.3)
    f.arch([-16.9, -16.52], [10.89, -16.52], 0.07, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-16.9, -16.52], [10.89, -16.52], 0.21, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-16.9, -16.52], [10.89, -16.52], 0.36, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-16.9, -16.52], [10.89, -16.52], 0.5, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-16.9, -16.52], [10.89, -16.52], 0.64, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-16.9, -16.52], [10.89, -16.52], 0.79, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-16.9, -16.52], [10.89, -16.52], 0.93, 2.2, 0.1, 3.8)  # ground arch front
    f.rect([-16.9, -16.52], [10.89, -16.52], 0.07, 1.1, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-16.9, -16.52], [10.89, -16.52], 0.21, 1.1, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-16.9, -16.52], [10.89, -16.52], 0.36, 1.1, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-16.9, -16.52], [10.89, -16.52], 0.5, 1.1, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-16.9, -16.52], [10.89, -16.52], 0.64, 1.1, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-16.9, -16.52], [10.89, -16.52], 0.79, 1.1, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-16.9, -16.52], [10.89, -16.52], 0.93, 1.1, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([10.89, -16.52], [10.89, 3.87], 0.1, 1.1, 0.95, 3.7, mullions=1)  # side floor 1
    f.rect([10.89, -16.52], [10.89, 3.87], 0.3, 1.1, 0.95, 3.7, mullions=1)  # side floor 1
    f.rect([10.89, -16.52], [10.89, 3.87], 0.5, 1.1, 0.95, 3.7, mullions=1)  # side floor 1
    f.rect([10.89, -16.52], [10.89, 3.87], 0.7, 1.1, 0.95, 3.7, mullions=1)  # side floor 1
    f.rect([10.89, -16.52], [10.89, 3.87], 0.9, 1.1, 0.95, 3.7, mullions=1)  # side floor 1
    f.rect([10.89, -16.52], [10.89, 3.87], 0.1, 1.1, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([10.89, -16.52], [10.89, 3.87], 0.3, 1.1, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([10.89, -16.52], [10.89, 3.87], 0.5, 1.1, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([10.89, -16.52], [10.89, 3.87], 0.7, 1.1, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([10.89, -16.52], [10.89, 3.87], 0.9, 1.1, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([10.89, 3.87], [-16.9, 3.87], 0.08, 1.1, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([10.89, 3.87], [-16.9, 3.87], 0.25, 1.1, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([10.89, 3.87], [-16.9, 3.87], 0.42, 1.1, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([10.89, 3.87], [-16.9, 3.87], 0.58, 1.1, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([10.89, 3.87], [-16.9, 3.87], 0.75, 1.1, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([10.89, 3.87], [-16.9, 3.87], 0.92, 1.1, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([10.89, 3.87], [-16.9, 3.87], 0.08, 1.1, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([10.89, 3.87], [-16.9, 3.87], 0.25, 1.1, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([10.89, 3.87], [-16.9, 3.87], 0.42, 1.1, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([10.89, 3.87], [-16.9, 3.87], 0.58, 1.1, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([10.89, 3.87], [-16.9, 3.87], 0.75, 1.1, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([10.89, 3.87], [-16.9, 3.87], 0.92, 1.1, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([-16.9, 3.87], [-16.9, -16.52], 0.1, 1.1, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-16.9, 3.87], [-16.9, -16.52], 0.3, 1.1, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-16.9, 3.87], [-16.9, -16.52], 0.5, 1.1, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-16.9, 3.87], [-16.9, -16.52], 0.7, 1.1, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-16.9, 3.87], [-16.9, -16.52], 0.9, 1.1, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-16.9, 3.87], [-16.9, -16.52], 0.1, 1.1, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-16.9, 3.87], [-16.9, -16.52], 0.3, 1.1, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-16.9, 3.87], [-16.9, -16.52], 0.5, 1.1, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-16.9, 3.87], [-16.9, -16.52], 0.7, 1.1, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-16.9, 3.87], [-16.9, -16.52], 0.9, 1.1, 5.2, 7.95, mullions=1)  # other floor 2
    f.door([-16.9, -16.52], [10.89, -16.52], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-16.9, -16.52], [10.89, -16.52], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-16.9, 10.89, -16.52, 3.87, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-17.08, 11.07, -16.7, 4.05, 8.5, mat="trim", h0=8)  # cornice band
    f.box("wall", -16.9, 10.89, -16.52, -16.22, 8.5, 10)  # parapet front
    f.box("wall", -16.9, 10.89, 3.57, 3.87, 8.5, 10)  # parapet back
    f.box("wall", -16.9, -16.6, -16.52, 3.87, 8.5, 10)  # parapet side
    f.box("wall", 10.59, 10.89, -16.52, 3.87, 8.5, 10)  # parapet side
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
             "heightNote": '2 stories; Overture h8.1 eave 8.5 tower 16.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Clock tower restored from text, simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
