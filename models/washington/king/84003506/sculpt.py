#!/usr/bin/env python3
"""Temple de Hirsch (84003506), Seattle — individual manual sculpt.
Evidence read/seen: S7: rectangular gable temple twin towers flanking west facade projecting portico concrete stairs platform; Photo p1 viewed stone temple arched windows twin towers.
Footprint: Overture 2026-12-16.0 GERS 30bc347b-db53-40cc-85cc-90bbf3ee97e5, plan 94.0x90.4 m, fill 0.52, azimuth 14.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 14 m, total 19 m. Tall hall; Overture h29 eave 14 ridge 19 towers 22.
Gaps: Campus footprint fill 0.52."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'30bc347b-db53-40cc-85cc-90bbf3ee97e5','version':1,
  'outline':[[-122.3118332,47.6134462],[-122.3118336,47.613636],[-122.3117349,47.6136825],[-122.3116793,47.6137531],[-122.3116766,47.6138331],[-122.3117272,47.6139055],[-122.3118206,47.6139549],[-122.3119368,47.6139708],[-122.3120343,47.6139539],[-122.312051,47.6139793],[-122.3120985,47.6139792],[-122.3120985,47.6140216],[-122.3122164,47.6140215],[-122.3122163,47.6139491],[-122.3122302,47.613949],[-122.3122297,47.6137023],[-122.3122668,47.6137023],[-122.3122667,47.6136806],[-122.3124995,47.6136804],[-122.3124996,47.6137107],[-122.312391,47.6137108],[-122.3123916,47.6140097],[-122.312661,47.6140095],[-122.3126605,47.6137086],[-122.3125512,47.6137086],[-122.3125512,47.6136809],[-122.3126625,47.6136809],[-122.3126617,47.613249],[-122.3126034,47.613249],[-122.3126034,47.6132326],[-122.3124378,47.6132327],[-122.3124379,47.6132646],[-122.312364,47.6132647],[-122.3123641,47.6133576],[-122.3122568,47.6133576],[-122.3122568,47.613345],[-122.3121714,47.613345],[-122.3121717,47.6135093],[-122.3121179,47.6135094],[-122.3121179,47.6134767],[-122.3119318,47.6134768],[-122.3119317,47.6134181],[-122.3119092,47.6134181],[-122.3119091,47.6133295],[-122.3116786,47.6133296],[-122.3116788,47.6134463],[-122.3118332,47.6134462]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '84003506', '30bc347b-db53-40cc-85cc-90bbf3ee97e5', 'Temple de Hirsch'
WALL, ROOF, ACCENT = (0.8, 0.74, 0.64, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 14, 19

def build():
    f = Frame(GERS, 14.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-26, 26, -15, 15, 14)  # main mass 52.0x30.0 m
    f.gable_roof(-26, 26, -15, 15, 14, 19, axis="x", over=0.35)
    f.walls_rect(-26.34, -17.34, -15, -6, 20)  # tower
    f.flat_roof(-26.34, -17.34, -15, -6, 20.12)
    f.walls_rect(17.34, 26.34, -15, -6, 20)  # tower
    f.flat_roof(17.34, 26.34, -15, -6, 20.12)
    f.gable_roof(-9, 9, -19, -15, 11, 12.4, axis="y", over=0.25)  # porch roof
    f.column(-8.7, -18.7, 0, 10.6, r=0.14)  # porch column
    f.column(-5.22, -18.7, 0, 10.6, r=0.14)  # porch column
    f.column(-1.74, -18.7, 0, 10.6, r=0.14)  # porch column
    f.column(1.74, -18.7, 0, 10.6, r=0.14)  # porch column
    f.column(5.22, -18.7, 0, 10.6, r=0.14)  # porch column
    f.column(8.7, -18.7, 0, 10.6, r=0.14)  # porch column
    f.arch([-26, -15], [26, -15], 0.06, 1.8, 0.95, 6.45)  # front floor 1
    f.arch([-26, -15], [26, -15], 0.19, 1.8, 0.95, 6.45)  # front floor 1
    f.arch([-26, -15], [26, -15], 0.31, 1.8, 0.95, 6.45)  # front floor 1
    f.arch([-26, -15], [26, -15], 0.69, 1.8, 0.95, 6.45)  # front floor 1
    f.arch([-26, -15], [26, -15], 0.81, 1.8, 0.95, 6.45)  # front floor 1
    f.arch([-26, -15], [26, -15], 0.94, 1.8, 0.95, 6.45)  # front floor 1
    f.arch([-26, -15], [26, -15], 0.06, 1.8, 7.95, 13.45)  # front floor 2
    f.arch([-26, -15], [26, -15], 0.19, 1.8, 7.95, 13.45)  # front floor 2
    f.arch([-26, -15], [26, -15], 0.31, 1.8, 7.95, 13.45)  # front floor 2
    f.arch([-26, -15], [26, -15], 0.44, 1.8, 7.95, 13.45)  # front floor 2
    f.arch([-26, -15], [26, -15], 0.56, 1.8, 7.95, 13.45)  # front floor 2
    f.arch([-26, -15], [26, -15], 0.69, 1.8, 7.95, 13.45)  # front floor 2
    f.arch([-26, -15], [26, -15], 0.81, 1.8, 7.95, 13.45)  # front floor 2
    f.arch([-26, -15], [26, -15], 0.94, 1.8, 7.95, 13.45)  # front floor 2
    f.arch([26, -15], [26, 15], 0.08, 1.8, 0.95, 6.45)  # side floor 1
    f.arch([26, -15], [26, 15], 0.25, 1.8, 0.95, 6.45)  # side floor 1
    f.arch([26, -15], [26, 15], 0.42, 1.8, 0.95, 6.45)  # side floor 1
    f.arch([26, -15], [26, 15], 0.58, 1.8, 0.95, 6.45)  # side floor 1
    f.arch([26, -15], [26, 15], 0.75, 1.8, 0.95, 6.45)  # side floor 1
    f.arch([26, -15], [26, 15], 0.92, 1.8, 0.95, 6.45)  # side floor 1
    f.arch([26, -15], [26, 15], 0.08, 1.8, 7.95, 13.45)  # side floor 2
    f.arch([26, -15], [26, 15], 0.25, 1.8, 7.95, 13.45)  # side floor 2
    f.arch([26, -15], [26, 15], 0.42, 1.8, 7.95, 13.45)  # side floor 2
    f.arch([26, -15], [26, 15], 0.58, 1.8, 7.95, 13.45)  # side floor 2
    f.arch([26, -15], [26, 15], 0.75, 1.8, 7.95, 13.45)  # side floor 2
    f.arch([26, -15], [26, 15], 0.92, 1.8, 7.95, 13.45)  # side floor 2
    f.arch([26, 15], [-26, 15], 0.07, 1.8, 0.95, 6.45)  # back floor 1
    f.arch([26, 15], [-26, 15], 0.21, 1.8, 0.95, 6.45)  # back floor 1
    f.arch([26, 15], [-26, 15], 0.36, 1.8, 0.95, 6.45)  # back floor 1
    f.arch([26, 15], [-26, 15], 0.5, 1.8, 0.95, 6.45)  # back floor 1
    f.arch([26, 15], [-26, 15], 0.64, 1.8, 0.95, 6.45)  # back floor 1
    f.arch([26, 15], [-26, 15], 0.79, 1.8, 0.95, 6.45)  # back floor 1
    f.arch([26, 15], [-26, 15], 0.93, 1.8, 0.95, 6.45)  # back floor 1
    f.arch([26, 15], [-26, 15], 0.07, 1.8, 7.95, 13.45)  # back floor 2
    f.arch([26, 15], [-26, 15], 0.21, 1.8, 7.95, 13.45)  # back floor 2
    f.arch([26, 15], [-26, 15], 0.36, 1.8, 7.95, 13.45)  # back floor 2
    f.arch([26, 15], [-26, 15], 0.5, 1.8, 7.95, 13.45)  # back floor 2
    f.arch([26, 15], [-26, 15], 0.64, 1.8, 7.95, 13.45)  # back floor 2
    f.arch([26, 15], [-26, 15], 0.79, 1.8, 7.95, 13.45)  # back floor 2
    f.arch([26, 15], [-26, 15], 0.93, 1.8, 7.95, 13.45)  # back floor 2
    f.arch([-26, 15], [-26, -15], 0.08, 1.8, 0.95, 6.45)  # other floor 1
    f.arch([-26, 15], [-26, -15], 0.25, 1.8, 0.95, 6.45)  # other floor 1
    f.arch([-26, 15], [-26, -15], 0.42, 1.8, 0.95, 6.45)  # other floor 1
    f.arch([-26, 15], [-26, -15], 0.58, 1.8, 0.95, 6.45)  # other floor 1
    f.arch([-26, 15], [-26, -15], 0.75, 1.8, 0.95, 6.45)  # other floor 1
    f.arch([-26, 15], [-26, -15], 0.92, 1.8, 0.95, 6.45)  # other floor 1
    f.arch([-26, 15], [-26, -15], 0.08, 1.8, 7.95, 13.45)  # other floor 2
    f.arch([-26, 15], [-26, -15], 0.25, 1.8, 7.95, 13.45)  # other floor 2
    f.arch([-26, 15], [-26, -15], 0.42, 1.8, 7.95, 13.45)  # other floor 2
    f.arch([-26, 15], [-26, -15], 0.58, 1.8, 7.95, 13.45)  # other floor 2
    f.arch([-26, 15], [-26, -15], 0.75, 1.8, 7.95, 13.45)  # other floor 2
    f.arch([-26, 15], [-26, -15], 0.92, 1.8, 7.95, 13.45)  # other floor 2
    f.door([-26, -15], [26, -15], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-26, -15], [26, -15], 0.5, w=2.3, top=0.5, n=3)
    f.disc([-26, -15], [26, -15], 0.5, 2.2, 12.4, ring=True)  # rose/round window
    f.walls_rect(-26, 26, -15, 15, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": 'Tall hall; Overture h29 eave 14 ridge 19 towers 22.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Campus footprint fill 0.52.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
