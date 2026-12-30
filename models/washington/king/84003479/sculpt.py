#!/usr/bin/env python3
"""Church of the Blessed Sacrament, Priory, and School (84003479), Seattle — individual manual sculpt.
Evidence read/seen: S7: Late Gothic Revival concrete/brick, sandstone trim, long nave+aisles, transepts, chancel, single 182ft tower S of east facade with octagonal copper spire, twin lancet belfry; Photo p1 viewed: spire over houses. Priory/school in complex not modelled (matched building only).
Footprint: Overture 2026-12-16.0 GERS f5cec89f-ddb0-4c0a-8e8d-e4461f56b197, plan 59.7x38.8 m, fill 0.65, azimuth 80.6 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 13 m, total 18 m. Nave eave 13 ridge 18; tower 182ft=55.5m per S7.
Gaps: Priory and school excluded; buttresses/tracery simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'f5cec89f-ddb0-4c0a-8e8d-e4461f56b197','version':3,
  'outline':[[-122.3193781,47.666572],[-122.3194025,47.666572],[-122.3194026,47.6662595],[-122.3193788,47.6662594],[-122.3193788,47.666242],[-122.3192981,47.666242],[-122.3192981,47.6662633],[-122.3192666,47.6662633],[-122.3192666,47.6662857],[-122.3192666,47.6663033],[-122.3192188,47.6663033],[-122.3191942,47.6662885],[-122.3191464,47.6662885],[-122.3191319,47.6663035],[-122.3190763,47.6663035],[-122.3190763,47.6663103],[-122.3190435,47.6663103],[-122.3190435,47.6663395],[-122.3188372,47.6663395],[-122.3188372,47.6663184],[-122.3187054,47.6663183],[-122.3187054,47.6663321],[-122.3186615,47.6663321],[-122.3186615,47.6663938],[-122.3186614,47.6664409],[-122.3186614,47.666475],[-122.3186614,47.6665297],[-122.3187174,47.6665297],[-122.3187174,47.6665511],[-122.3188263,47.6665511],[-122.3188263,47.6665255],[-122.3190449,47.6665256],[-122.3190449,47.6665697],[-122.3191385,47.6665697],[-122.319158,47.6665809],[-122.3191946,47.6665809],[-122.3192093,47.6665699],[-122.3193257,47.6665699],[-122.3193257,47.6665891],[-122.3193781,47.6665891],[-122.3193781,47.666572]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '84003479', 'f5cec89f-ddb0-4c0a-8e8d-e4461f56b197', 'Church of the Blessed Sacrament, Priory, and School'
WALL, ROOF, ACCENT = (0.62, 0.5, 0.42, 1), (0.36, 0.4, 0.38, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 13, 18

def build():
    f = Frame(GERS, 80.6)  # u along principal facade azimuth, v depth
    f.walls_rect(-22, 26.13, -11.95, 19.36, 13)  # main mass 48.1x31.3 m
    f.gable_roof(-22, 26.13, -11.95, 19.36, 13, 18, axis="x", over=0.35)
    f.walls_rect(18.53, 26.03, -10.06, -2.56, 38)  # tower
    f.hip_roof(18.53, 26.03, -10.06, -2.56, 38, 55.5, 3.65, over=0.3)
    f.walls_rect(-1.53, 10.47, -11.95, 19.36, 13)  # cross-gable wing
    f.gable_roof(-1.53, 10.47, -11.95, 19.36, 13, 19, axis="y", over=0.3)
    f.B.gothic(f.P(*[-22, -11.95]), f.P(*[26.13, -11.95]), 0.06, 1.6, 0.95, 5.95)  # front floor 1
    f.B.gothic(f.P(*[-22, -11.95]), f.P(*[26.13, -11.95]), 0.19, 1.6, 0.95, 5.95)  # front floor 1
    f.B.gothic(f.P(*[-22, -11.95]), f.P(*[26.13, -11.95]), 0.31, 1.6, 0.95, 5.95)  # front floor 1
    f.B.gothic(f.P(*[-22, -11.95]), f.P(*[26.13, -11.95]), 0.69, 1.6, 0.95, 5.95)  # front floor 1
    f.B.gothic(f.P(*[-22, -11.95]), f.P(*[26.13, -11.95]), 0.81, 1.6, 0.95, 5.95)  # front floor 1
    f.B.gothic(f.P(*[-22, -11.95]), f.P(*[26.13, -11.95]), 0.94, 1.6, 0.95, 5.95)  # front floor 1
    f.B.gothic(f.P(*[-22, -11.95]), f.P(*[26.13, -11.95]), 0.06, 1.6, 7.45, 12.45)  # front floor 2
    f.B.gothic(f.P(*[-22, -11.95]), f.P(*[26.13, -11.95]), 0.19, 1.6, 7.45, 12.45)  # front floor 2
    f.B.gothic(f.P(*[-22, -11.95]), f.P(*[26.13, -11.95]), 0.31, 1.6, 7.45, 12.45)  # front floor 2
    f.B.gothic(f.P(*[-22, -11.95]), f.P(*[26.13, -11.95]), 0.44, 1.6, 7.45, 12.45)  # front floor 2
    f.B.gothic(f.P(*[-22, -11.95]), f.P(*[26.13, -11.95]), 0.56, 1.6, 7.45, 12.45)  # front floor 2
    f.B.gothic(f.P(*[-22, -11.95]), f.P(*[26.13, -11.95]), 0.69, 1.6, 7.45, 12.45)  # front floor 2
    f.B.gothic(f.P(*[-22, -11.95]), f.P(*[26.13, -11.95]), 0.81, 1.6, 7.45, 12.45)  # front floor 2
    f.B.gothic(f.P(*[-22, -11.95]), f.P(*[26.13, -11.95]), 0.94, 1.6, 7.45, 12.45)  # front floor 2
    f.B.gothic(f.P(*[26.13, -11.95]), f.P(*[26.13, 19.36]), 0.17, 1.6, 0.95, 5.95)  # side floor 1
    f.B.gothic(f.P(*[26.13, -11.95]), f.P(*[26.13, 19.36]), 0.5, 1.6, 0.95, 5.95)  # side floor 1
    f.B.gothic(f.P(*[26.13, -11.95]), f.P(*[26.13, 19.36]), 0.83, 1.6, 0.95, 5.95)  # side floor 1
    f.B.gothic(f.P(*[26.13, -11.95]), f.P(*[26.13, 19.36]), 0.17, 1.6, 7.45, 12.45)  # side floor 2
    f.B.gothic(f.P(*[26.13, -11.95]), f.P(*[26.13, 19.36]), 0.5, 1.6, 7.45, 12.45)  # side floor 2
    f.B.gothic(f.P(*[26.13, -11.95]), f.P(*[26.13, 19.36]), 0.83, 1.6, 7.45, 12.45)  # side floor 2
    f.B.gothic(f.P(*[26.13, 19.36]), f.P(*[-22, 19.36]), 0.07, 1.6, 0.95, 5.95)  # back floor 1
    f.B.gothic(f.P(*[26.13, 19.36]), f.P(*[-22, 19.36]), 0.21, 1.6, 0.95, 5.95)  # back floor 1
    f.B.gothic(f.P(*[26.13, 19.36]), f.P(*[-22, 19.36]), 0.36, 1.6, 0.95, 5.95)  # back floor 1
    f.B.gothic(f.P(*[26.13, 19.36]), f.P(*[-22, 19.36]), 0.5, 1.6, 0.95, 5.95)  # back floor 1
    f.B.gothic(f.P(*[26.13, 19.36]), f.P(*[-22, 19.36]), 0.64, 1.6, 0.95, 5.95)  # back floor 1
    f.B.gothic(f.P(*[26.13, 19.36]), f.P(*[-22, 19.36]), 0.79, 1.6, 0.95, 5.95)  # back floor 1
    f.B.gothic(f.P(*[26.13, 19.36]), f.P(*[-22, 19.36]), 0.93, 1.6, 0.95, 5.95)  # back floor 1
    f.B.gothic(f.P(*[26.13, 19.36]), f.P(*[-22, 19.36]), 0.07, 1.6, 7.45, 12.45)  # back floor 2
    f.B.gothic(f.P(*[26.13, 19.36]), f.P(*[-22, 19.36]), 0.21, 1.6, 7.45, 12.45)  # back floor 2
    f.B.gothic(f.P(*[26.13, 19.36]), f.P(*[-22, 19.36]), 0.36, 1.6, 7.45, 12.45)  # back floor 2
    f.B.gothic(f.P(*[26.13, 19.36]), f.P(*[-22, 19.36]), 0.5, 1.6, 7.45, 12.45)  # back floor 2
    f.B.gothic(f.P(*[26.13, 19.36]), f.P(*[-22, 19.36]), 0.64, 1.6, 7.45, 12.45)  # back floor 2
    f.B.gothic(f.P(*[26.13, 19.36]), f.P(*[-22, 19.36]), 0.79, 1.6, 7.45, 12.45)  # back floor 2
    f.B.gothic(f.P(*[26.13, 19.36]), f.P(*[-22, 19.36]), 0.93, 1.6, 7.45, 12.45)  # back floor 2
    f.B.gothic(f.P(*[-22, 19.36]), f.P(*[-22, -11.95]), 0.17, 1.6, 0.95, 5.95)  # other floor 1
    f.B.gothic(f.P(*[-22, 19.36]), f.P(*[-22, -11.95]), 0.5, 1.6, 0.95, 5.95)  # other floor 1
    f.B.gothic(f.P(*[-22, 19.36]), f.P(*[-22, -11.95]), 0.83, 1.6, 0.95, 5.95)  # other floor 1
    f.B.gothic(f.P(*[-22, 19.36]), f.P(*[-22, -11.95]), 0.17, 1.6, 7.45, 12.45)  # other floor 2
    f.B.gothic(f.P(*[-22, 19.36]), f.P(*[-22, -11.95]), 0.5, 1.6, 7.45, 12.45)  # other floor 2
    f.B.gothic(f.P(*[-22, 19.36]), f.P(*[-22, -11.95]), 0.83, 1.6, 7.45, 12.45)  # other floor 2
    f.door([-22, -11.95], [26.13, -11.95], 0.5, w=2.2, h0=0.0, h1=4.2, double=False)
    f.steps([-22, -11.95], [26.13, -11.95], 0.5, w=3.2, top=0.5, n=3)
    f.walls_rect(-22, 26.13, -11.95, 19.36, 0.55, mat="trim", h0=0.0)  # base/foundation band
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
             "heightNote": 'Nave eave 13 ridge 18; tower 182ft=55.5m per S7.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Priory and school excluded; buttresses/tracery simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
