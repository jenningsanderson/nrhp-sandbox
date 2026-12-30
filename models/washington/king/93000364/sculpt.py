#!/usr/bin/env python3
"""First Methodist Protestant Church of Seattle (93000364), Seattle — individual manual sculpt.
Evidence read/seen: S7: Late Gothic/Colonial Revival rock-faced sandstone+brick church; Photo p1 viewed: stone church, corner tower+spire, gabled nave, arched entry loggia, dormers. Footprint is Kaiser hospital campus, church centred on anchor.
Footprint: Overture 2026-12-16.0 GERS 2a5981e5-c2de-48bd-bf50-d7a736780713, plan 115.0x84.5 m, fill 0.45, azimuth 171.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 10 m, total 15 m. Nave eave 10 ridge 15 tower spire 24 by photo.
Gaps: Footprint campus-merged fit low; parish wing simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'2a5981e5-c2de-48bd-bf50-d7a736780713','version':2,
  'outline':[[-122.3117989,47.6194251],[-122.311783,47.6194269],[-122.3117828,47.6194591],[-122.3118258,47.6194592],[-122.3118248,47.6195977],[-122.3117166,47.6195974],[-122.3117162,47.6196496],[-122.3117158,47.6197008],[-122.3118258,47.6197012],[-122.3118238,47.6199793],[-122.3117626,47.6199791],[-122.3117622,47.6200366],[-122.311762,47.6200536],[-122.3117617,47.6201099],[-122.3117782,47.62011],[-122.311778,47.6201449],[-122.3115272,47.6201442],[-122.3115262,47.6202858],[-122.3117629,47.6202865],[-122.3117623,47.6203686],[-122.3117476,47.6203686],[-122.3117475,47.620387],[-122.3117651,47.620387],[-122.3117649,47.6204203],[-122.3119079,47.6204208],[-122.3119083,47.6203761],[-122.311994,47.6203763],[-122.3119939,47.6203912],[-122.3121087,47.6203916],[-122.312263,47.6203921],[-122.3124065,47.6203925],[-122.3125073,47.6203865],[-122.3125079,47.6203419],[-122.3124872,47.6203418],[-122.3124874,47.6203259],[-122.3125807,47.6203265],[-122.312586,47.6199271],[-122.3124325,47.6199262],[-122.3123933,47.6199259],[-122.3121954,47.6199248],[-122.3121958,47.6198897],[-122.3120875,47.6198891],[-122.3120878,47.6198617],[-122.3120039,47.6198611],[-122.3120078,47.6195685],[-122.3120087,47.6195045],[-122.3120279,47.6195047],[-122.3120284,47.6194728],[-122.3119919,47.6194726],[-122.3119928,47.6194],[-122.3118703,47.6193993],[-122.3118579,47.6194063],[-122.3118444,47.6194127],[-122.3118299,47.6194179],[-122.3118147,47.6194221],[-122.3117989,47.6194251]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '93000364', '2a5981e5-c2de-48bd-bf50-d7a736780713', 'First Methodist Protestant Church of Seattle'
WALL, ROOF, ACCENT = (0.66, 0.6, 0.52, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 10, 15

def build():
    f = Frame(GERS, 171.5)  # u along principal facade azimuth, v depth
    f.walls_rect(-18, 18, -10, 10, 10)  # main mass 36.0x20.0 m
    f.gable_roof(-18, 18, -10, 10, 10, 15, axis="x", over=0.35)
    f.walls_rect(-18.62, -11.62, -9.5, -2.5, 19)  # tower
    f.hip_roof(-18.62, -11.62, -9.5, -2.5, 19, 24, 3.4, over=0.3)
    f.walls_rect(-1.4, 8.6, -10, 10, 10)  # cross-gable wing
    f.gable_roof(-1.4, 8.6, -10, 10, 10, 15.5, axis="y", over=0.3)
    f.walls_rect(-9.7, -8.3, -7.2, -5.6, 11.5, h0=9.6)  # dormer
    f.gable_roof(-9.7, -8.3, -7.2, -5.6, 11.5, 12.3, axis="y", over=0.15)
    f.rect([-9.7, -7.2], [-8.3, -7.2], 0.5, 0.8, 10.1, 11.3)
    f.walls_rect(8.3, 9.7, -7.2, -5.6, 11.5, h0=9.6)  # dormer
    f.gable_roof(8.3, 9.7, -7.2, -5.6, 11.5, 12.3, axis="y", over=0.15)
    f.rect([8.3, -7.2], [9.7, -7.2], 0.5, 0.8, 10.1, 11.3)
    f.arch([-18, -10], [18, -10], 0.08, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18, -10], [18, -10], 0.25, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18, -10], [18, -10], 0.42, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18, -10], [18, -10], 0.58, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18, -10], [18, -10], 0.75, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-18, -10], [18, -10], 0.92, 2.2, 0.1, 3.8)  # ground arch front
    f.B.gothic(f.P(*[-18, -10]), f.P(*[18, -10]), 0.08, 1.6, 5.95, 9.45)  # front floor 2
    f.B.gothic(f.P(*[-18, -10]), f.P(*[18, -10]), 0.25, 1.6, 5.95, 9.45)  # front floor 2
    f.B.gothic(f.P(*[-18, -10]), f.P(*[18, -10]), 0.42, 1.6, 5.95, 9.45)  # front floor 2
    f.B.gothic(f.P(*[-18, -10]), f.P(*[18, -10]), 0.58, 1.6, 5.95, 9.45)  # front floor 2
    f.B.gothic(f.P(*[-18, -10]), f.P(*[18, -10]), 0.75, 1.6, 5.95, 9.45)  # front floor 2
    f.B.gothic(f.P(*[-18, -10]), f.P(*[18, -10]), 0.92, 1.6, 5.95, 9.45)  # front floor 2
    f.B.gothic(f.P(*[18, -10]), f.P(*[18, 10]), 0.17, 1.6, 0.95, 4.45)  # side floor 1
    f.B.gothic(f.P(*[18, -10]), f.P(*[18, 10]), 0.5, 1.6, 0.95, 4.45)  # side floor 1
    f.B.gothic(f.P(*[18, -10]), f.P(*[18, 10]), 0.83, 1.6, 0.95, 4.45)  # side floor 1
    f.B.gothic(f.P(*[18, -10]), f.P(*[18, 10]), 0.17, 1.6, 5.95, 9.45)  # side floor 2
    f.B.gothic(f.P(*[18, -10]), f.P(*[18, 10]), 0.5, 1.6, 5.95, 9.45)  # side floor 2
    f.B.gothic(f.P(*[18, -10]), f.P(*[18, 10]), 0.83, 1.6, 5.95, 9.45)  # side floor 2
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.1, 1.6, 0.95, 4.45)  # back floor 1
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.3, 1.6, 0.95, 4.45)  # back floor 1
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.5, 1.6, 0.95, 4.45)  # back floor 1
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.7, 1.6, 0.95, 4.45)  # back floor 1
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.9, 1.6, 0.95, 4.45)  # back floor 1
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.1, 1.6, 5.95, 9.45)  # back floor 2
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.3, 1.6, 5.95, 9.45)  # back floor 2
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.5, 1.6, 5.95, 9.45)  # back floor 2
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.7, 1.6, 5.95, 9.45)  # back floor 2
    f.B.gothic(f.P(*[18, 10]), f.P(*[-18, 10]), 0.9, 1.6, 5.95, 9.45)  # back floor 2
    f.B.gothic(f.P(*[-18, 10]), f.P(*[-18, -10]), 0.17, 1.6, 0.95, 4.45)  # other floor 1
    f.B.gothic(f.P(*[-18, 10]), f.P(*[-18, -10]), 0.5, 1.6, 0.95, 4.45)  # other floor 1
    f.B.gothic(f.P(*[-18, 10]), f.P(*[-18, -10]), 0.83, 1.6, 0.95, 4.45)  # other floor 1
    f.B.gothic(f.P(*[-18, 10]), f.P(*[-18, -10]), 0.17, 1.6, 5.95, 9.45)  # other floor 2
    f.B.gothic(f.P(*[-18, 10]), f.P(*[-18, -10]), 0.5, 1.6, 5.95, 9.45)  # other floor 2
    f.B.gothic(f.P(*[-18, 10]), f.P(*[-18, -10]), 0.83, 1.6, 5.95, 9.45)  # other floor 2
    f.door([-18, -10], [18, -10], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-18, -10], [18, -10], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-18, 18, -10, 10, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": 'Nave eave 10 ridge 15 tower spire 24 by photo.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Footprint campus-merged fit low; parish wing simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
