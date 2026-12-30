#!/usr/bin/env python3
"""Union Station (74001960), Seattle — individual manual sculpt.
Evidence read/seen: S7: monumental reinforced concrete brick veneer terra-cotta cornices, two 3-story office wings; Photo p1 viewed station block pediment (King St tower behind excluded). Footprint 505 Union Station merged.
Footprint: Overture 2026-12-16.0 GERS e2c2cacf-4bca-415c-8f0c-2341ae026e55, plan 71.7x49.0 m, fill 0.85, azimuth 176.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 17 m, total 22 m. 3 stories wings; Overture h23.6/floors10 eave 17 ridge 22.
Gaps: Merged footprint; train shed excluded."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'e2c2cacf-4bca-415c-8f0c-2341ae026e55','version':3,
  'outline':[[-122.3282503,47.5978086],[-122.3283659,47.5978091],[-122.3283664,47.5978603],[-122.3283667,47.5978942],[-122.3283672,47.5979377],[-122.3282574,47.5979377],[-122.3282576,47.5979588],[-122.3282603,47.5982333],[-122.3283813,47.5982294],[-122.3288003,47.5981979],[-122.3288009,47.5981631],[-122.3288013,47.5981436],[-122.3288342,47.5981437],[-122.3288533,47.5981438],[-122.3288583,47.597611],[-122.3288073,47.5976108],[-122.3288073,47.5975872],[-122.3286083,47.5975865],[-122.3282523,47.5975852],[-122.3282503,47.5978086]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '74001960', 'e2c2cacf-4bca-415c-8f0c-2341ae026e55', 'Union Station'
WALL, ROOF, ACCENT = (0.78, 0.68, 0.56, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 17, 22

def build():
    f = Frame(GERS, 176.5)  # u along principal facade azimuth, v depth
    f.walls_rect(-31, 31, -17, 17, 17)  # main mass 62.0x34.0 m
    f.hip_roof(-31, 31, -17, 17, 17, 22, 10.88, over=0.35)
    f.gable_roof(-10, 10, -21, -17, 14, 15.4, axis="y", over=0.25)  # porch roof
    f.column(-9.7, -20.7, 0, 13.6, r=0.14)  # porch column
    f.column(-5.82, -20.7, 0, 13.6, r=0.14)  # porch column
    f.column(-1.94, -20.7, 0, 13.6, r=0.14)  # porch column
    f.column(1.94, -20.7, 0, 13.6, r=0.14)  # porch column
    f.column(5.82, -20.7, 0, 13.6, r=0.14)  # porch column
    f.column(9.7, -20.7, 0, 13.6, r=0.14)  # porch column
    f.arch([-31, -17], [31, -17], 0.04, 1.8, 0.95, 5.12)  # front floor 1
    f.arch([-31, -17], [31, -17], 0.12, 1.8, 0.95, 5.12)  # front floor 1
    f.arch([-31, -17], [31, -17], 0.19, 1.8, 0.95, 5.12)  # front floor 1
    f.arch([-31, -17], [31, -17], 0.27, 1.8, 0.95, 5.12)  # front floor 1
    f.arch([-31, -17], [31, -17], 0.35, 1.8, 0.95, 5.12)  # front floor 1
    f.arch([-31, -17], [31, -17], 0.42, 1.8, 0.95, 5.12)  # front floor 1
    f.arch([-31, -17], [31, -17], 0.58, 1.8, 0.95, 5.12)  # front floor 1
    f.arch([-31, -17], [31, -17], 0.65, 1.8, 0.95, 5.12)  # front floor 1
    f.arch([-31, -17], [31, -17], 0.73, 1.8, 0.95, 5.12)  # front floor 1
    f.arch([-31, -17], [31, -17], 0.81, 1.8, 0.95, 5.12)  # front floor 1
    f.arch([-31, -17], [31, -17], 0.88, 1.8, 0.95, 5.12)  # front floor 1
    f.arch([-31, -17], [31, -17], 0.96, 1.8, 0.95, 5.12)  # front floor 1
    f.arch([-31, -17], [31, -17], 0.04, 1.8, 6.62, 10.78)  # front floor 2
    f.arch([-31, -17], [31, -17], 0.12, 1.8, 6.62, 10.78)  # front floor 2
    f.arch([-31, -17], [31, -17], 0.19, 1.8, 6.62, 10.78)  # front floor 2
    f.arch([-31, -17], [31, -17], 0.27, 1.8, 6.62, 10.78)  # front floor 2
    f.arch([-31, -17], [31, -17], 0.35, 1.8, 6.62, 10.78)  # front floor 2
    f.arch([-31, -17], [31, -17], 0.42, 1.8, 6.62, 10.78)  # front floor 2
    f.arch([-31, -17], [31, -17], 0.5, 1.8, 6.62, 10.78)  # front floor 2
    f.arch([-31, -17], [31, -17], 0.58, 1.8, 6.62, 10.78)  # front floor 2
    f.arch([-31, -17], [31, -17], 0.65, 1.8, 6.62, 10.78)  # front floor 2
    f.arch([-31, -17], [31, -17], 0.73, 1.8, 6.62, 10.78)  # front floor 2
    f.arch([-31, -17], [31, -17], 0.81, 1.8, 6.62, 10.78)  # front floor 2
    f.arch([-31, -17], [31, -17], 0.88, 1.8, 6.62, 10.78)  # front floor 2
    f.arch([-31, -17], [31, -17], 0.96, 1.8, 6.62, 10.78)  # front floor 2
    f.arch([-31, -17], [31, -17], 0.04, 1.8, 12.28, 16.45)  # front floor 3
    f.arch([-31, -17], [31, -17], 0.12, 1.8, 12.28, 16.45)  # front floor 3
    f.arch([-31, -17], [31, -17], 0.19, 1.8, 12.28, 16.45)  # front floor 3
    f.arch([-31, -17], [31, -17], 0.27, 1.8, 12.28, 16.45)  # front floor 3
    f.arch([-31, -17], [31, -17], 0.35, 1.8, 12.28, 16.45)  # front floor 3
    f.arch([-31, -17], [31, -17], 0.42, 1.8, 12.28, 16.45)  # front floor 3
    f.arch([-31, -17], [31, -17], 0.5, 1.8, 12.28, 16.45)  # front floor 3
    f.arch([-31, -17], [31, -17], 0.58, 1.8, 12.28, 16.45)  # front floor 3
    f.arch([-31, -17], [31, -17], 0.65, 1.8, 12.28, 16.45)  # front floor 3
    f.arch([-31, -17], [31, -17], 0.73, 1.8, 12.28, 16.45)  # front floor 3
    f.arch([-31, -17], [31, -17], 0.81, 1.8, 12.28, 16.45)  # front floor 3
    f.arch([-31, -17], [31, -17], 0.88, 1.8, 12.28, 16.45)  # front floor 3
    f.arch([-31, -17], [31, -17], 0.96, 1.8, 12.28, 16.45)  # front floor 3
    f.arch([31, -17], [31, 17], 0.07, 1.8, 0.95, 5.12)  # side floor 1
    f.arch([31, -17], [31, 17], 0.21, 1.8, 0.95, 5.12)  # side floor 1
    f.arch([31, -17], [31, 17], 0.36, 1.8, 0.95, 5.12)  # side floor 1
    f.arch([31, -17], [31, 17], 0.5, 1.8, 0.95, 5.12)  # side floor 1
    f.arch([31, -17], [31, 17], 0.64, 1.8, 0.95, 5.12)  # side floor 1
    f.arch([31, -17], [31, 17], 0.79, 1.8, 0.95, 5.12)  # side floor 1
    f.arch([31, -17], [31, 17], 0.93, 1.8, 0.95, 5.12)  # side floor 1
    f.arch([31, -17], [31, 17], 0.07, 1.8, 6.62, 10.78)  # side floor 2
    f.arch([31, -17], [31, 17], 0.21, 1.8, 6.62, 10.78)  # side floor 2
    f.arch([31, -17], [31, 17], 0.36, 1.8, 6.62, 10.78)  # side floor 2
    f.arch([31, -17], [31, 17], 0.5, 1.8, 6.62, 10.78)  # side floor 2
    f.arch([31, -17], [31, 17], 0.64, 1.8, 6.62, 10.78)  # side floor 2
    f.arch([31, -17], [31, 17], 0.79, 1.8, 6.62, 10.78)  # side floor 2
    f.arch([31, -17], [31, 17], 0.93, 1.8, 6.62, 10.78)  # side floor 2
    f.arch([31, -17], [31, 17], 0.07, 1.8, 12.28, 16.45)  # side floor 3
    f.arch([31, -17], [31, 17], 0.21, 1.8, 12.28, 16.45)  # side floor 3
    f.arch([31, -17], [31, 17], 0.36, 1.8, 12.28, 16.45)  # side floor 3
    f.arch([31, -17], [31, 17], 0.5, 1.8, 12.28, 16.45)  # side floor 3
    f.arch([31, -17], [31, 17], 0.64, 1.8, 12.28, 16.45)  # side floor 3
    f.arch([31, -17], [31, 17], 0.79, 1.8, 12.28, 16.45)  # side floor 3
    f.arch([31, -17], [31, 17], 0.93, 1.8, 12.28, 16.45)  # side floor 3
    f.arch([31, 17], [-31, 17], 0.04, 1.8, 0.95, 5.12)  # back floor 1
    f.arch([31, 17], [-31, 17], 0.12, 1.8, 0.95, 5.12)  # back floor 1
    f.arch([31, 17], [-31, 17], 0.21, 1.8, 0.95, 5.12)  # back floor 1
    f.arch([31, 17], [-31, 17], 0.29, 1.8, 0.95, 5.12)  # back floor 1
    f.arch([31, 17], [-31, 17], 0.38, 1.8, 0.95, 5.12)  # back floor 1
    f.arch([31, 17], [-31, 17], 0.46, 1.8, 0.95, 5.12)  # back floor 1
    f.arch([31, 17], [-31, 17], 0.54, 1.8, 0.95, 5.12)  # back floor 1
    f.arch([31, 17], [-31, 17], 0.62, 1.8, 0.95, 5.12)  # back floor 1
    f.arch([31, 17], [-31, 17], 0.71, 1.8, 0.95, 5.12)  # back floor 1
    f.arch([31, 17], [-31, 17], 0.79, 1.8, 0.95, 5.12)  # back floor 1
    f.arch([31, 17], [-31, 17], 0.88, 1.8, 0.95, 5.12)  # back floor 1
    f.arch([31, 17], [-31, 17], 0.96, 1.8, 0.95, 5.12)  # back floor 1
    f.arch([31, 17], [-31, 17], 0.04, 1.8, 6.62, 10.78)  # back floor 2
    f.arch([31, 17], [-31, 17], 0.12, 1.8, 6.62, 10.78)  # back floor 2
    f.arch([31, 17], [-31, 17], 0.21, 1.8, 6.62, 10.78)  # back floor 2
    f.arch([31, 17], [-31, 17], 0.29, 1.8, 6.62, 10.78)  # back floor 2
    f.arch([31, 17], [-31, 17], 0.38, 1.8, 6.62, 10.78)  # back floor 2
    f.arch([31, 17], [-31, 17], 0.46, 1.8, 6.62, 10.78)  # back floor 2
    f.arch([31, 17], [-31, 17], 0.54, 1.8, 6.62, 10.78)  # back floor 2
    f.arch([31, 17], [-31, 17], 0.62, 1.8, 6.62, 10.78)  # back floor 2
    f.arch([31, 17], [-31, 17], 0.71, 1.8, 6.62, 10.78)  # back floor 2
    f.arch([31, 17], [-31, 17], 0.79, 1.8, 6.62, 10.78)  # back floor 2
    f.arch([31, 17], [-31, 17], 0.88, 1.8, 6.62, 10.78)  # back floor 2
    f.arch([31, 17], [-31, 17], 0.96, 1.8, 6.62, 10.78)  # back floor 2
    f.arch([31, 17], [-31, 17], 0.04, 1.8, 12.28, 16.45)  # back floor 3
    f.arch([31, 17], [-31, 17], 0.12, 1.8, 12.28, 16.45)  # back floor 3
    f.arch([31, 17], [-31, 17], 0.21, 1.8, 12.28, 16.45)  # back floor 3
    f.arch([31, 17], [-31, 17], 0.29, 1.8, 12.28, 16.45)  # back floor 3
    f.arch([31, 17], [-31, 17], 0.38, 1.8, 12.28, 16.45)  # back floor 3
    f.arch([31, 17], [-31, 17], 0.46, 1.8, 12.28, 16.45)  # back floor 3
    f.arch([31, 17], [-31, 17], 0.54, 1.8, 12.28, 16.45)  # back floor 3
    f.arch([31, 17], [-31, 17], 0.62, 1.8, 12.28, 16.45)  # back floor 3
    f.arch([31, 17], [-31, 17], 0.71, 1.8, 12.28, 16.45)  # back floor 3
    f.arch([31, 17], [-31, 17], 0.79, 1.8, 12.28, 16.45)  # back floor 3
    f.arch([31, 17], [-31, 17], 0.88, 1.8, 12.28, 16.45)  # back floor 3
    f.arch([31, 17], [-31, 17], 0.96, 1.8, 12.28, 16.45)  # back floor 3
    f.arch([-31, 17], [-31, -17], 0.07, 1.8, 0.95, 5.12)  # other floor 1
    f.arch([-31, 17], [-31, -17], 0.21, 1.8, 0.95, 5.12)  # other floor 1
    f.arch([-31, 17], [-31, -17], 0.36, 1.8, 0.95, 5.12)  # other floor 1
    f.arch([-31, 17], [-31, -17], 0.5, 1.8, 0.95, 5.12)  # other floor 1
    f.arch([-31, 17], [-31, -17], 0.64, 1.8, 0.95, 5.12)  # other floor 1
    f.arch([-31, 17], [-31, -17], 0.79, 1.8, 0.95, 5.12)  # other floor 1
    f.arch([-31, 17], [-31, -17], 0.93, 1.8, 0.95, 5.12)  # other floor 1
    f.arch([-31, 17], [-31, -17], 0.07, 1.8, 6.62, 10.78)  # other floor 2
    f.arch([-31, 17], [-31, -17], 0.21, 1.8, 6.62, 10.78)  # other floor 2
    f.arch([-31, 17], [-31, -17], 0.36, 1.8, 6.62, 10.78)  # other floor 2
    f.arch([-31, 17], [-31, -17], 0.5, 1.8, 6.62, 10.78)  # other floor 2
    f.arch([-31, 17], [-31, -17], 0.64, 1.8, 6.62, 10.78)  # other floor 2
    f.arch([-31, 17], [-31, -17], 0.79, 1.8, 6.62, 10.78)  # other floor 2
    f.arch([-31, 17], [-31, -17], 0.93, 1.8, 6.62, 10.78)  # other floor 2
    f.arch([-31, 17], [-31, -17], 0.07, 1.8, 12.28, 16.45)  # other floor 3
    f.arch([-31, 17], [-31, -17], 0.21, 1.8, 12.28, 16.45)  # other floor 3
    f.arch([-31, 17], [-31, -17], 0.36, 1.8, 12.28, 16.45)  # other floor 3
    f.arch([-31, 17], [-31, -17], 0.5, 1.8, 12.28, 16.45)  # other floor 3
    f.arch([-31, 17], [-31, -17], 0.64, 1.8, 12.28, 16.45)  # other floor 3
    f.arch([-31, 17], [-31, -17], 0.79, 1.8, 12.28, 16.45)  # other floor 3
    f.arch([-31, 17], [-31, -17], 0.93, 1.8, 12.28, 16.45)  # other floor 3
    f.door([-31, -17], [31, -17], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-31, -17], [31, -17], 0.5, w=2.3, top=0.5, n=3)
    f.disc([-31, -17], [31, -17], 0.5, 2.4, 15.4, ring=True)  # rose/round window
    f.walls_rect(-31, 31, -17, 17, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-31.18, 31.18, -17.18, 17.18, 17, mat="trim", h0=16.2)  # cornice band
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
             "heightNote": '3 stories wings; Overture h23.6/floors10 eave 17 ridge 22.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Merged footprint; train shed excluded.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
