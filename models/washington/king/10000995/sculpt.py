#!/usr/bin/env python3
"""University Heights School (10000995), Seattle — individual manual sculpt.
Evidence read/seen: S7: 2-story H-shaped school raised brick foundation stucco quatrefoil, three brick chimneys central; Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS 3a2a8378-4acb-46b0-a8d5-e36215838dfc, plan 70.4x34.4 m, fill 0.76, azimuth 179.4 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 11 m, total 15 m. 2+raised basement; Overture h9.9 eave 11 ridge 15.
Gaps: Text-only; H plan wings."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'3a2a8378-4acb-46b0-a8d5-e36215838dfc','version':2,
  'outline':[[-122.3134836,47.6659345],[-122.3134831,47.6660199],[-122.313418,47.6660206],[-122.3134162,47.6661918],[-122.313553,47.6661931],[-122.3135528,47.6662076],[-122.3136377,47.6662081],[-122.3137206,47.6662074],[-122.3137201,47.6661925],[-122.3138585,47.6661945],[-122.3138602,47.6660245],[-122.3137778,47.6660237],[-122.3137785,47.6660042],[-122.3137798,47.665974],[-122.3136852,47.6659731],[-122.3136866,47.6658169],[-122.3137785,47.6658175],[-122.3137795,47.6657922],[-122.3137798,47.6657686],[-122.3138634,47.6657692],[-122.3138661,47.6655976],[-122.3137299,47.6655966],[-122.3137287,47.6655827],[-122.3136872,47.6655829],[-122.3136874,47.6655726],[-122.313646,47.6655722],[-122.3136042,47.6655717],[-122.3136036,47.6655822],[-122.3135731,47.6655824],[-122.313561,47.6655825],[-122.313561,47.6655957],[-122.3134798,47.6655956],[-122.313425,47.6655958],[-122.3134216,47.665766],[-122.3134881,47.6657662],[-122.313485,47.6658459],[-122.3134166,47.6658464],[-122.3134157,47.6658934],[-122.3134166,47.6659342],[-122.3134836,47.6659345]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '10000995', '3a2a8378-4acb-46b0-a8d5-e36215838dfc', 'University Heights School'
WALL, ROOF, ACCENT = (0.88, 0.82, 0.7, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 11, 15

def build():
    f = Frame(GERS, 179.4)  # u along principal facade azimuth, v depth
    f.walls_rect(-35.52, 25.83, -6.49, 4.31, 11)  # wing 0
    f.hip_roof(-35.52, 25.83, -6.49, 4.31, 11, 15, 3.46, over=0.35)
    f.walls_rect(-35.52, -25.7, -16.09, 13.91, 11)  # wing 1
    f.hip_roof(-35.52, -25.7, -16.09, 13.91, 11, 15, 3.14, over=0.35)
    f.walls_rect(16.02, 25.83, -16.09, 13.91, 11)  # wing 2
    f.hip_roof(16.02, 25.83, -16.09, 13.91, 11, 15, 3.14, over=0.35)
    f.gable_roof(-10.84, 1.16, -19.49, -16.09, 7, 8.4, axis="y", over=0.25)  # porch roof
    f.column(-10.54, -19.19, 0, 6.6, r=0.14)  # porch column
    f.column(-6.74, -19.19, 0, 6.6, r=0.14)  # porch column
    f.column(-2.94, -19.19, 0, 6.6, r=0.14)  # porch column
    f.column(0.86, -19.19, 0, 6.6, r=0.14)  # porch column
    f.chimney(-14.04, 1.91, 9.5, 16, w=0.85)
    f.chimney(-4.84, 1.91, 9.5, 16, w=0.85)
    f.chimney(4.36, 1.91, 9.5, 16, w=0.85)
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.04, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.12, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.19, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.27, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.35, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.42, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.58, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.65, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.73, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.81, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.88, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.96, 1.6, 0.95, 3.12, mullions=1)  # front floor 1
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.04, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.12, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.19, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.27, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.35, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.42, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.5, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.58, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.65, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.73, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.81, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.88, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.96, 1.6, 4.62, 6.78, mullions=1)  # front floor 2
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.04, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.12, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.19, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.27, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.35, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.42, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.5, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.58, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.65, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.73, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.81, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.88, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([-35.52, -16.09], [25.83, -16.09], 0.96, 1.6, 8.28, 10.45, mullions=1)  # front floor 3
    f.rect([25.83, -16.09], [25.83, 13.91], 0.08, 1.6, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([25.83, -16.09], [25.83, 13.91], 0.25, 1.6, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([25.83, -16.09], [25.83, 13.91], 0.42, 1.6, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([25.83, -16.09], [25.83, 13.91], 0.58, 1.6, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([25.83, -16.09], [25.83, 13.91], 0.75, 1.6, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([25.83, -16.09], [25.83, 13.91], 0.92, 1.6, 0.95, 3.12, mullions=1)  # side floor 1
    f.rect([25.83, -16.09], [25.83, 13.91], 0.08, 1.6, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([25.83, -16.09], [25.83, 13.91], 0.25, 1.6, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([25.83, -16.09], [25.83, 13.91], 0.42, 1.6, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([25.83, -16.09], [25.83, 13.91], 0.58, 1.6, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([25.83, -16.09], [25.83, 13.91], 0.75, 1.6, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([25.83, -16.09], [25.83, 13.91], 0.92, 1.6, 4.62, 6.78, mullions=1)  # side floor 2
    f.rect([25.83, -16.09], [25.83, 13.91], 0.08, 1.6, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([25.83, -16.09], [25.83, 13.91], 0.25, 1.6, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([25.83, -16.09], [25.83, 13.91], 0.42, 1.6, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([25.83, -16.09], [25.83, 13.91], 0.58, 1.6, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([25.83, -16.09], [25.83, 13.91], 0.75, 1.6, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([25.83, -16.09], [25.83, 13.91], 0.92, 1.6, 8.28, 10.45, mullions=1)  # side floor 3
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.04, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.12, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.21, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.29, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.38, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.46, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.54, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.62, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.71, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.79, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.88, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.96, 1.6, 0.95, 3.12, mullions=1)  # back floor 1
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.04, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.12, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.21, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.29, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.38, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.46, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.54, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.62, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.71, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.79, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.88, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.96, 1.6, 4.62, 6.78, mullions=1)  # back floor 2
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.04, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.12, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.21, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.29, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.38, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.46, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.54, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.62, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.71, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.79, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.88, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([25.83, 13.91], [-35.52, 13.91], 0.96, 1.6, 8.28, 10.45, mullions=1)  # back floor 3
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.08, 1.6, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.25, 1.6, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.42, 1.6, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.58, 1.6, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.75, 1.6, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.92, 1.6, 0.95, 3.12, mullions=1)  # other floor 1
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.08, 1.6, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.25, 1.6, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.42, 1.6, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.58, 1.6, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.75, 1.6, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.92, 1.6, 4.62, 6.78, mullions=1)  # other floor 2
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.08, 1.6, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.25, 1.6, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.42, 1.6, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.58, 1.6, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.75, 1.6, 8.28, 10.45, mullions=1)  # other floor 3
    f.rect([-35.52, 13.91], [-35.52, -16.09], 0.92, 1.6, 8.28, 10.45, mullions=1)  # other floor 3
    f.door([-35.52, -16.09], [25.83, -16.09], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-35.52, -16.09], [25.83, -16.09], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-35.52, 25.83, -16.09, 13.91, 0.55, mat="trim", h0=0.0)  # base/foundation band
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('stucco')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '2+raised basement; Overture h9.9 eave 11 ridge 15.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; H plan wings.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
