#!/usr/bin/env python3
"""King Street Station (73001877), Seattle — individual manual sculpt.
Evidence read/seen: S7: red brick station terra-cotta/cast-stone ornament, tile roof, campanile tower after St Marks Venice, rectangular building; Photo p1 viewed: clock tower, low station block. Footprint is King Street Center merged.
Footprint: Overture 2026-12-16.0 GERS 36a37eb6-7258-4490-aa9c-23812f513c1b, plan 80.1x102.8 m, fill 0.51, azimuth 146.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 14 m, total 18 m. Station eave 14 ridge 18, tower 74m approx by photo proportion vs Overture h38 rejected for tower.
Gaps: Footprint merged fit low; train shed excluded; clock simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'36a37eb6-7258-4490-aa9c-23812f513c1b','version':3,
  'outline':[[-122.3304284,47.5987821],[-122.3304307,47.5991275],[-122.3313383,47.5991315],[-122.331338,47.5991232],[-122.3313665,47.599121],[-122.3313919,47.5991088],[-122.331405,47.5990921],[-122.3314044,47.5990737],[-122.3314169,47.5990743],[-122.3314163,47.5984575],[-122.3310514,47.5984578],[-122.3309604,47.5984579],[-122.3309064,47.5984579],[-122.3309054,47.5987131],[-122.3309217,47.5987129],[-122.3309222,47.5987303],[-122.3308856,47.5987299],[-122.3308535,47.5987459],[-122.3308298,47.5987701],[-122.3308277,47.598793],[-122.3308006,47.5987934],[-122.3308003,47.5987824],[-122.3304284,47.5987821]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '73001877', '36a37eb6-7258-4490-aa9c-23812f513c1b', 'King Street Station'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.55, 0.36, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 14, 18

def build():
    f = Frame(GERS, 146.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-35, 35, -17, 17, 14)  # main mass 70.0x34.0 m
    f.hip_roof(-35, 35, -17, 17, 14, 18, 10.88, over=0.35)
    f.walls_rect(22.1, 31.1, 4, 13, 62)  # tower
    f.hip_roof(22.1, 31.1, 4, 13, 62, 74, 4.4, over=0.3)
    f.box("roof", -20, 20, -21, -17, 6, 6.25)  # canopy/marquee
    f.arch([-35, -17], [35, -17], 0.05, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-35, -17], [35, -17], 0.14, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-35, -17], [35, -17], 0.23, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-35, -17], [35, -17], 0.32, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-35, -17], [35, -17], 0.41, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-35, -17], [35, -17], 0.5, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-35, -17], [35, -17], 0.59, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-35, -17], [35, -17], 0.68, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-35, -17], [35, -17], 0.77, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-35, -17], [35, -17], 0.86, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-35, -17], [35, -17], 0.95, 2.2, 0.1, 3.8)  # ground arch front
    f.arch([-35, -17], [35, -17], 0.05, 1.8, 5.62, 8.78)  # front floor 2
    f.arch([-35, -17], [35, -17], 0.14, 1.8, 5.62, 8.78)  # front floor 2
    f.arch([-35, -17], [35, -17], 0.23, 1.8, 5.62, 8.78)  # front floor 2
    f.arch([-35, -17], [35, -17], 0.32, 1.8, 5.62, 8.78)  # front floor 2
    f.arch([-35, -17], [35, -17], 0.41, 1.8, 5.62, 8.78)  # front floor 2
    f.arch([-35, -17], [35, -17], 0.5, 1.8, 5.62, 8.78)  # front floor 2
    f.arch([-35, -17], [35, -17], 0.59, 1.8, 5.62, 8.78)  # front floor 2
    f.arch([-35, -17], [35, -17], 0.68, 1.8, 5.62, 8.78)  # front floor 2
    f.arch([-35, -17], [35, -17], 0.77, 1.8, 5.62, 8.78)  # front floor 2
    f.arch([-35, -17], [35, -17], 0.86, 1.8, 5.62, 8.78)  # front floor 2
    f.arch([-35, -17], [35, -17], 0.95, 1.8, 5.62, 8.78)  # front floor 2
    f.arch([-35, -17], [35, -17], 0.05, 1.8, 10.28, 13.45)  # front floor 3
    f.arch([-35, -17], [35, -17], 0.14, 1.8, 10.28, 13.45)  # front floor 3
    f.arch([-35, -17], [35, -17], 0.23, 1.8, 10.28, 13.45)  # front floor 3
    f.arch([-35, -17], [35, -17], 0.32, 1.8, 10.28, 13.45)  # front floor 3
    f.arch([-35, -17], [35, -17], 0.41, 1.8, 10.28, 13.45)  # front floor 3
    f.arch([-35, -17], [35, -17], 0.5, 1.8, 10.28, 13.45)  # front floor 3
    f.arch([-35, -17], [35, -17], 0.59, 1.8, 10.28, 13.45)  # front floor 3
    f.arch([-35, -17], [35, -17], 0.68, 1.8, 10.28, 13.45)  # front floor 3
    f.arch([-35, -17], [35, -17], 0.77, 1.8, 10.28, 13.45)  # front floor 3
    f.arch([-35, -17], [35, -17], 0.86, 1.8, 10.28, 13.45)  # front floor 3
    f.arch([-35, -17], [35, -17], 0.95, 1.8, 10.28, 13.45)  # front floor 3
    f.arch([35, -17], [35, 17], 0.1, 1.8, 0.95, 4.12)  # side floor 1
    f.arch([35, -17], [35, 17], 0.3, 1.8, 0.95, 4.12)  # side floor 1
    f.arch([35, -17], [35, 17], 0.5, 1.8, 0.95, 4.12)  # side floor 1
    f.arch([35, -17], [35, 17], 0.7, 1.8, 0.95, 4.12)  # side floor 1
    f.arch([35, -17], [35, 17], 0.9, 1.8, 0.95, 4.12)  # side floor 1
    f.arch([35, -17], [35, 17], 0.1, 1.8, 5.62, 8.78)  # side floor 2
    f.arch([35, -17], [35, 17], 0.3, 1.8, 5.62, 8.78)  # side floor 2
    f.arch([35, -17], [35, 17], 0.5, 1.8, 5.62, 8.78)  # side floor 2
    f.arch([35, -17], [35, 17], 0.7, 1.8, 5.62, 8.78)  # side floor 2
    f.arch([35, -17], [35, 17], 0.9, 1.8, 5.62, 8.78)  # side floor 2
    f.arch([35, -17], [35, 17], 0.1, 1.8, 10.28, 13.45)  # side floor 3
    f.arch([35, -17], [35, 17], 0.3, 1.8, 10.28, 13.45)  # side floor 3
    f.arch([35, -17], [35, 17], 0.5, 1.8, 10.28, 13.45)  # side floor 3
    f.arch([35, -17], [35, 17], 0.7, 1.8, 10.28, 13.45)  # side floor 3
    f.arch([35, -17], [35, 17], 0.9, 1.8, 10.28, 13.45)  # side floor 3
    f.arch([35, 17], [-35, 17], 0.05, 1.8, 0.95, 4.12)  # back floor 1
    f.arch([35, 17], [-35, 17], 0.15, 1.8, 0.95, 4.12)  # back floor 1
    f.arch([35, 17], [-35, 17], 0.25, 1.8, 0.95, 4.12)  # back floor 1
    f.arch([35, 17], [-35, 17], 0.35, 1.8, 0.95, 4.12)  # back floor 1
    f.arch([35, 17], [-35, 17], 0.45, 1.8, 0.95, 4.12)  # back floor 1
    f.arch([35, 17], [-35, 17], 0.55, 1.8, 0.95, 4.12)  # back floor 1
    f.arch([35, 17], [-35, 17], 0.65, 1.8, 0.95, 4.12)  # back floor 1
    f.arch([35, 17], [-35, 17], 0.75, 1.8, 0.95, 4.12)  # back floor 1
    f.arch([35, 17], [-35, 17], 0.85, 1.8, 0.95, 4.12)  # back floor 1
    f.arch([35, 17], [-35, 17], 0.95, 1.8, 0.95, 4.12)  # back floor 1
    f.arch([35, 17], [-35, 17], 0.05, 1.8, 5.62, 8.78)  # back floor 2
    f.arch([35, 17], [-35, 17], 0.15, 1.8, 5.62, 8.78)  # back floor 2
    f.arch([35, 17], [-35, 17], 0.25, 1.8, 5.62, 8.78)  # back floor 2
    f.arch([35, 17], [-35, 17], 0.35, 1.8, 5.62, 8.78)  # back floor 2
    f.arch([35, 17], [-35, 17], 0.45, 1.8, 5.62, 8.78)  # back floor 2
    f.arch([35, 17], [-35, 17], 0.55, 1.8, 5.62, 8.78)  # back floor 2
    f.arch([35, 17], [-35, 17], 0.65, 1.8, 5.62, 8.78)  # back floor 2
    f.arch([35, 17], [-35, 17], 0.75, 1.8, 5.62, 8.78)  # back floor 2
    f.arch([35, 17], [-35, 17], 0.85, 1.8, 5.62, 8.78)  # back floor 2
    f.arch([35, 17], [-35, 17], 0.95, 1.8, 5.62, 8.78)  # back floor 2
    f.arch([35, 17], [-35, 17], 0.05, 1.8, 10.28, 13.45)  # back floor 3
    f.arch([35, 17], [-35, 17], 0.15, 1.8, 10.28, 13.45)  # back floor 3
    f.arch([35, 17], [-35, 17], 0.25, 1.8, 10.28, 13.45)  # back floor 3
    f.arch([35, 17], [-35, 17], 0.35, 1.8, 10.28, 13.45)  # back floor 3
    f.arch([35, 17], [-35, 17], 0.45, 1.8, 10.28, 13.45)  # back floor 3
    f.arch([35, 17], [-35, 17], 0.55, 1.8, 10.28, 13.45)  # back floor 3
    f.arch([35, 17], [-35, 17], 0.65, 1.8, 10.28, 13.45)  # back floor 3
    f.arch([35, 17], [-35, 17], 0.75, 1.8, 10.28, 13.45)  # back floor 3
    f.arch([35, 17], [-35, 17], 0.85, 1.8, 10.28, 13.45)  # back floor 3
    f.arch([35, 17], [-35, 17], 0.95, 1.8, 10.28, 13.45)  # back floor 3
    f.arch([-35, 17], [-35, -17], 0.1, 1.8, 0.95, 4.12)  # other floor 1
    f.arch([-35, 17], [-35, -17], 0.3, 1.8, 0.95, 4.12)  # other floor 1
    f.arch([-35, 17], [-35, -17], 0.5, 1.8, 0.95, 4.12)  # other floor 1
    f.arch([-35, 17], [-35, -17], 0.7, 1.8, 0.95, 4.12)  # other floor 1
    f.arch([-35, 17], [-35, -17], 0.9, 1.8, 0.95, 4.12)  # other floor 1
    f.arch([-35, 17], [-35, -17], 0.1, 1.8, 5.62, 8.78)  # other floor 2
    f.arch([-35, 17], [-35, -17], 0.3, 1.8, 5.62, 8.78)  # other floor 2
    f.arch([-35, 17], [-35, -17], 0.5, 1.8, 5.62, 8.78)  # other floor 2
    f.arch([-35, 17], [-35, -17], 0.7, 1.8, 5.62, 8.78)  # other floor 2
    f.arch([-35, 17], [-35, -17], 0.9, 1.8, 5.62, 8.78)  # other floor 2
    f.arch([-35, 17], [-35, -17], 0.1, 1.8, 10.28, 13.45)  # other floor 3
    f.arch([-35, 17], [-35, -17], 0.3, 1.8, 10.28, 13.45)  # other floor 3
    f.arch([-35, 17], [-35, -17], 0.5, 1.8, 10.28, 13.45)  # other floor 3
    f.arch([-35, 17], [-35, -17], 0.7, 1.8, 10.28, 13.45)  # other floor 3
    f.arch([-35, 17], [-35, -17], 0.9, 1.8, 10.28, 13.45)  # other floor 3
    f.door([-35, -17], [35, -17], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-35, -17], [35, -17], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-35, 35, -17, 17, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": 'Station eave 14 ridge 18, tower 74m approx by photo proportion vs Overture h38 rejected for tower.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Footprint merged fit low; train shed excluded; clock simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
