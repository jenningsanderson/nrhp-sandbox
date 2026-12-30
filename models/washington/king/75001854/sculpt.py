#!/usr/bin/env python3
"""Coliseum Theater (75001854), Seattle — individual manual sculpt.
Evidence read/seen: S7: 1916 Second Renaissance Revival movie palace by Priteca, exterior unaltered except marquee; Photo p1 viewed (night): ornate terra-cotta facade, huge arched entrance vault, domed centre, parapet.
Footprint: Overture 2026-12-16.0 GERS 9c9a0987-e586-4624-9bb1-7e1684e05a75, plan 43.5x48.1 m, fill 0.55, azimuth 16.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 16 m, total 19 m. Theatre block; Overture h11.1/floors3, eave 16 parapet 19 by photo.
Gaps: Ornament/marquee simplified; auditorium volume plain."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'9c9a0987-e586-4624-9bb1-7e1684e05a75','version':1,
  'outline':[[-122.3355122,47.6112054],[-122.3356599,47.6111422],[-122.3357612,47.6110996],[-122.3356206,47.6109477],[-122.3356697,47.6109271],[-122.3356221,47.6108756],[-122.3356047,47.6108829],[-122.3355944,47.6108717],[-122.3355556,47.610888],[-122.3355381,47.6108878],[-122.3355097,47.6108745],[-122.3354967,47.6108607],[-122.335485,47.6108656],[-122.3354747,47.6108546],[-122.3351361,47.6109993],[-122.3353193,47.6111941],[-122.3353561,47.6111784],[-122.335419,47.6112452],[-122.3355122,47.6112054]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '75001854', '9c9a0987-e586-4624-9bb1-7e1684e05a75', 'Coliseum Theater'
WALL, ROOF, ACCENT = (0.85, 0.78, 0.66, 1), (0.32, 0.3, 0.28, 1), (0.25, 0.3, 0.38, 1)
EAVE, TOTAL = 16, 19

def build():
    f = Frame(GERS, 16.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-8.6, 23.66, -20.97, 14.72, 16)  # main mass 32.3x35.7 m
    f.flat_roof(-8.6, 23.66, -20.97, 14.72, 16.12)
    f.box("roof", 0.53, 14.53, -24.47, -20.97, 5.5, 5.75)  # canopy/marquee
    f.walls_rect(6.43, 8.63, -4.22, -2.02, 17.65, h0=16)  # cupola
    f.hip_roof(6.43, 8.63, -4.22, -2.02, 17.65, 19, 0.9, over=0.2)
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.07, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.21, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.36, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.5, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.64, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.79, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.93, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.07, 1.5, 6.28, 10.12)  # front floor 2
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.21, 1.5, 6.28, 10.12)  # front floor 2
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.36, 1.5, 6.28, 10.12)  # front floor 2
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.5, 1.5, 6.28, 10.12)  # front floor 2
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.64, 1.5, 6.28, 10.12)  # front floor 2
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.79, 1.5, 6.28, 10.12)  # front floor 2
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.93, 1.5, 6.28, 10.12)  # front floor 2
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.07, 1.5, 11.62, 15.45)  # front floor 3
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.21, 1.5, 11.62, 15.45)  # front floor 3
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.36, 1.5, 11.62, 15.45)  # front floor 3
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.5, 1.5, 11.62, 15.45)  # front floor 3
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.64, 1.5, 11.62, 15.45)  # front floor 3
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.79, 1.5, 11.62, 15.45)  # front floor 3
    f.arch([-8.6, -20.97], [23.66, -20.97], 0.93, 1.5, 11.62, 15.45)  # front floor 3
    f.arch([23.66, -20.97], [23.66, 14.72], 0.08, 1.5, 0.95, 4.78)  # side floor 1
    f.arch([23.66, -20.97], [23.66, 14.72], 0.25, 1.5, 0.95, 4.78)  # side floor 1
    f.arch([23.66, -20.97], [23.66, 14.72], 0.42, 1.5, 0.95, 4.78)  # side floor 1
    f.arch([23.66, -20.97], [23.66, 14.72], 0.58, 1.5, 0.95, 4.78)  # side floor 1
    f.arch([23.66, -20.97], [23.66, 14.72], 0.75, 1.5, 0.95, 4.78)  # side floor 1
    f.arch([23.66, -20.97], [23.66, 14.72], 0.92, 1.5, 0.95, 4.78)  # side floor 1
    f.arch([23.66, -20.97], [23.66, 14.72], 0.08, 1.5, 6.28, 10.12)  # side floor 2
    f.arch([23.66, -20.97], [23.66, 14.72], 0.25, 1.5, 6.28, 10.12)  # side floor 2
    f.arch([23.66, -20.97], [23.66, 14.72], 0.42, 1.5, 6.28, 10.12)  # side floor 2
    f.arch([23.66, -20.97], [23.66, 14.72], 0.58, 1.5, 6.28, 10.12)  # side floor 2
    f.arch([23.66, -20.97], [23.66, 14.72], 0.75, 1.5, 6.28, 10.12)  # side floor 2
    f.arch([23.66, -20.97], [23.66, 14.72], 0.92, 1.5, 6.28, 10.12)  # side floor 2
    f.arch([23.66, -20.97], [23.66, 14.72], 0.08, 1.5, 11.62, 15.45)  # side floor 3
    f.arch([23.66, -20.97], [23.66, 14.72], 0.25, 1.5, 11.62, 15.45)  # side floor 3
    f.arch([23.66, -20.97], [23.66, 14.72], 0.42, 1.5, 11.62, 15.45)  # side floor 3
    f.arch([23.66, -20.97], [23.66, 14.72], 0.58, 1.5, 11.62, 15.45)  # side floor 3
    f.arch([23.66, -20.97], [23.66, 14.72], 0.75, 1.5, 11.62, 15.45)  # side floor 3
    f.arch([23.66, -20.97], [23.66, 14.72], 0.92, 1.5, 11.62, 15.45)  # side floor 3
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.08, 1.5, 0.95, 4.78)  # back floor 1
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.25, 1.5, 0.95, 4.78)  # back floor 1
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.42, 1.5, 0.95, 4.78)  # back floor 1
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.58, 1.5, 0.95, 4.78)  # back floor 1
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.75, 1.5, 0.95, 4.78)  # back floor 1
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.92, 1.5, 0.95, 4.78)  # back floor 1
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.08, 1.5, 6.28, 10.12)  # back floor 2
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.25, 1.5, 6.28, 10.12)  # back floor 2
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.42, 1.5, 6.28, 10.12)  # back floor 2
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.58, 1.5, 6.28, 10.12)  # back floor 2
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.75, 1.5, 6.28, 10.12)  # back floor 2
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.92, 1.5, 6.28, 10.12)  # back floor 2
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.08, 1.5, 11.62, 15.45)  # back floor 3
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.25, 1.5, 11.62, 15.45)  # back floor 3
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.42, 1.5, 11.62, 15.45)  # back floor 3
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.58, 1.5, 11.62, 15.45)  # back floor 3
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.75, 1.5, 11.62, 15.45)  # back floor 3
    f.arch([23.66, 14.72], [-8.6, 14.72], 0.92, 1.5, 11.62, 15.45)  # back floor 3
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.08, 1.5, 0.95, 4.78)  # other floor 1
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.25, 1.5, 0.95, 4.78)  # other floor 1
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.42, 1.5, 0.95, 4.78)  # other floor 1
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.58, 1.5, 0.95, 4.78)  # other floor 1
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.75, 1.5, 0.95, 4.78)  # other floor 1
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.92, 1.5, 0.95, 4.78)  # other floor 1
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.08, 1.5, 6.28, 10.12)  # other floor 2
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.25, 1.5, 6.28, 10.12)  # other floor 2
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.42, 1.5, 6.28, 10.12)  # other floor 2
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.58, 1.5, 6.28, 10.12)  # other floor 2
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.75, 1.5, 6.28, 10.12)  # other floor 2
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.92, 1.5, 6.28, 10.12)  # other floor 2
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.08, 1.5, 11.62, 15.45)  # other floor 3
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.25, 1.5, 11.62, 15.45)  # other floor 3
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.42, 1.5, 11.62, 15.45)  # other floor 3
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.58, 1.5, 11.62, 15.45)  # other floor 3
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.75, 1.5, 11.62, 15.45)  # other floor 3
    f.arch([-8.6, 14.72], [-8.6, -20.97], 0.92, 1.5, 11.62, 15.45)  # other floor 3
    f.door([-8.6, -20.97], [23.66, -20.97], 0.5, w=4, h0=0.0, h1=5, double=False)
    f.steps([-8.6, -20.97], [23.66, -20.97], 0.5, w=5, top=0.5, n=3)
    f.walls_rect(-8.6, 23.66, -20.97, 14.72, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-8.78, 23.84, -21.15, 14.9, 16, mat="trim", h0=15.3)  # cornice band
    f.box("wall", -8.6, 23.66, -20.97, -20.67, 16, 19)  # parapet front
    f.box("wall", -8.6, 23.66, 14.42, 14.72, 16, 19)  # parapet back
    f.box("wall", -8.6, -8.3, -20.97, 14.72, 16, 19)  # parapet side
    f.box("wall", 23.36, 23.66, -20.97, 14.72, 16, 19)  # parapet side
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('stone')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": 'Theatre block; Overture h11.1/floors3, eave 16 parapet 19 by photo.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Ornament/marquee simplified; auditorium volume plain.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
