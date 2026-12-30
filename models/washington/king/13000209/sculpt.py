#!/usr/bin/env python3
"""Supply Laundry Building (13000209), Seattle — individual manual sculpt.
Evidence read/seen: S7: L-shaped brick industrial 9 bays east 7 north, bearing brick post-beam, buttresses, triple segmental-arch windows circular openings; Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS 9c9c130b-49c0-410d-b5e5-79fe103ad04f, plan 57.6x38.3 m, fill 0.59, azimuth 163.5 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 11 m, total 12.6 m. 2 stories; Overture h12.6/floors2 eave 11 total 12.6.
Gaps: Text-only; L plan simplified wings."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'9c9c130b-49c0-410d-b5e5-79fe103ad04f','version':2,
  'outline':[[-122.3305615,47.6230368],[-122.3310433,47.6230364],[-122.3310431,47.622922],[-122.3308818,47.6229222],[-122.3308816,47.6228413],[-122.3308814,47.622731],[-122.3308814,47.6227175],[-122.3308473,47.6227175],[-122.3308471,47.6225996],[-122.3308319,47.6225895],[-122.3305605,47.6225898],[-122.3305609,47.6227809],[-122.3305615,47.6230368]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '13000209', '9c9c130b-49c0-410d-b5e5-79fe103ad04f', 'Supply Laundry Building'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 11, 12.6

def build():
    f = Frame(GERS, 163.5)  # u along principal facade azimuth, v depth
    f.walls_rect(-24.19, 20.08, -7.59, 21.79, 11)  # main mass 44.3x29.4 m
    f.flat_roof(-24.19, 20.08, -7.59, 21.79, 11.12)
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.06, 1.7, 0.95, 4.95)  # front floor 1
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.17, 1.7, 0.95, 4.95)  # front floor 1
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.28, 1.7, 0.95, 4.95)  # front floor 1
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.39, 1.7, 0.95, 4.95)  # front floor 1
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.61, 1.7, 0.95, 4.95)  # front floor 1
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.72, 1.7, 0.95, 4.95)  # front floor 1
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.83, 1.7, 0.95, 4.95)  # front floor 1
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.94, 1.7, 0.95, 4.95)  # front floor 1
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.06, 1.7, 6.45, 10.45)  # front floor 2
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.17, 1.7, 6.45, 10.45)  # front floor 2
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.28, 1.7, 6.45, 10.45)  # front floor 2
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.39, 1.7, 6.45, 10.45)  # front floor 2
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.5, 1.7, 6.45, 10.45)  # front floor 2
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.61, 1.7, 6.45, 10.45)  # front floor 2
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.72, 1.7, 6.45, 10.45)  # front floor 2
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.83, 1.7, 6.45, 10.45)  # front floor 2
    f.arch([-24.19, -7.59], [20.08, -7.59], 0.94, 1.7, 6.45, 10.45)  # front floor 2
    f.arch([20.08, -7.59], [20.08, 21.79], 0.07, 1.7, 0.95, 4.95)  # side floor 1
    f.arch([20.08, -7.59], [20.08, 21.79], 0.21, 1.7, 0.95, 4.95)  # side floor 1
    f.arch([20.08, -7.59], [20.08, 21.79], 0.36, 1.7, 0.95, 4.95)  # side floor 1
    f.arch([20.08, -7.59], [20.08, 21.79], 0.5, 1.7, 0.95, 4.95)  # side floor 1
    f.arch([20.08, -7.59], [20.08, 21.79], 0.64, 1.7, 0.95, 4.95)  # side floor 1
    f.arch([20.08, -7.59], [20.08, 21.79], 0.79, 1.7, 0.95, 4.95)  # side floor 1
    f.arch([20.08, -7.59], [20.08, 21.79], 0.93, 1.7, 0.95, 4.95)  # side floor 1
    f.arch([20.08, -7.59], [20.08, 21.79], 0.07, 1.7, 6.45, 10.45)  # side floor 2
    f.arch([20.08, -7.59], [20.08, 21.79], 0.21, 1.7, 6.45, 10.45)  # side floor 2
    f.arch([20.08, -7.59], [20.08, 21.79], 0.36, 1.7, 6.45, 10.45)  # side floor 2
    f.arch([20.08, -7.59], [20.08, 21.79], 0.5, 1.7, 6.45, 10.45)  # side floor 2
    f.arch([20.08, -7.59], [20.08, 21.79], 0.64, 1.7, 6.45, 10.45)  # side floor 2
    f.arch([20.08, -7.59], [20.08, 21.79], 0.79, 1.7, 6.45, 10.45)  # side floor 2
    f.arch([20.08, -7.59], [20.08, 21.79], 0.93, 1.7, 6.45, 10.45)  # side floor 2
    f.arch([20.08, 21.79], [-24.19, 21.79], 0.06, 1.7, 0.95, 4.95)  # back floor 1
    f.arch([20.08, 21.79], [-24.19, 21.79], 0.19, 1.7, 0.95, 4.95)  # back floor 1
    f.arch([20.08, 21.79], [-24.19, 21.79], 0.31, 1.7, 0.95, 4.95)  # back floor 1
    f.arch([20.08, 21.79], [-24.19, 21.79], 0.44, 1.7, 0.95, 4.95)  # back floor 1
    f.arch([20.08, 21.79], [-24.19, 21.79], 0.56, 1.7, 0.95, 4.95)  # back floor 1
    f.arch([20.08, 21.79], [-24.19, 21.79], 0.69, 1.7, 0.95, 4.95)  # back floor 1
    f.arch([20.08, 21.79], [-24.19, 21.79], 0.81, 1.7, 0.95, 4.95)  # back floor 1
    f.arch([20.08, 21.79], [-24.19, 21.79], 0.94, 1.7, 0.95, 4.95)  # back floor 1
    f.arch([20.08, 21.79], [-24.19, 21.79], 0.06, 1.7, 6.45, 10.45)  # back floor 2
    f.arch([20.08, 21.79], [-24.19, 21.79], 0.19, 1.7, 6.45, 10.45)  # back floor 2
    f.arch([20.08, 21.79], [-24.19, 21.79], 0.31, 1.7, 6.45, 10.45)  # back floor 2
    f.arch([20.08, 21.79], [-24.19, 21.79], 0.44, 1.7, 6.45, 10.45)  # back floor 2
    f.arch([20.08, 21.79], [-24.19, 21.79], 0.56, 1.7, 6.45, 10.45)  # back floor 2
    f.arch([20.08, 21.79], [-24.19, 21.79], 0.69, 1.7, 6.45, 10.45)  # back floor 2
    f.arch([20.08, 21.79], [-24.19, 21.79], 0.81, 1.7, 6.45, 10.45)  # back floor 2
    f.arch([20.08, 21.79], [-24.19, 21.79], 0.94, 1.7, 6.45, 10.45)  # back floor 2
    f.arch([-24.19, 21.79], [-24.19, -7.59], 0.07, 1.7, 0.95, 4.95)  # other floor 1
    f.arch([-24.19, 21.79], [-24.19, -7.59], 0.21, 1.7, 0.95, 4.95)  # other floor 1
    f.arch([-24.19, 21.79], [-24.19, -7.59], 0.36, 1.7, 0.95, 4.95)  # other floor 1
    f.arch([-24.19, 21.79], [-24.19, -7.59], 0.5, 1.7, 0.95, 4.95)  # other floor 1
    f.arch([-24.19, 21.79], [-24.19, -7.59], 0.64, 1.7, 0.95, 4.95)  # other floor 1
    f.arch([-24.19, 21.79], [-24.19, -7.59], 0.79, 1.7, 0.95, 4.95)  # other floor 1
    f.arch([-24.19, 21.79], [-24.19, -7.59], 0.93, 1.7, 0.95, 4.95)  # other floor 1
    f.arch([-24.19, 21.79], [-24.19, -7.59], 0.07, 1.7, 6.45, 10.45)  # other floor 2
    f.arch([-24.19, 21.79], [-24.19, -7.59], 0.21, 1.7, 6.45, 10.45)  # other floor 2
    f.arch([-24.19, 21.79], [-24.19, -7.59], 0.36, 1.7, 6.45, 10.45)  # other floor 2
    f.arch([-24.19, 21.79], [-24.19, -7.59], 0.5, 1.7, 6.45, 10.45)  # other floor 2
    f.arch([-24.19, 21.79], [-24.19, -7.59], 0.64, 1.7, 6.45, 10.45)  # other floor 2
    f.arch([-24.19, 21.79], [-24.19, -7.59], 0.79, 1.7, 6.45, 10.45)  # other floor 2
    f.arch([-24.19, 21.79], [-24.19, -7.59], 0.93, 1.7, 6.45, 10.45)  # other floor 2
    f.door([-24.19, -7.59], [20.08, -7.59], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-24.19, -7.59], [20.08, -7.59], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-24.19, 20.08, -7.59, 21.79, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-24.37, 20.26, -7.77, 21.97, 11, mat="trim", h0=10.5)  # cornice band
    f.box("wall", -24.19, 20.08, -7.59, -7.29, 11, 12.6)  # parapet front
    f.box("wall", -24.19, 20.08, 21.49, 21.79, 11, 12.6)  # parapet back
    f.box("wall", -24.19, -23.89, -7.59, 21.79, 11, 12.6)  # parapet side
    f.box("wall", 19.78, 20.08, -7.59, 21.79, 11, 12.6)  # parapet side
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
             "heightNote": '2 stories; Overture h12.6/floors2 eave 11 total 12.6.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; L plan simplified wings.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
