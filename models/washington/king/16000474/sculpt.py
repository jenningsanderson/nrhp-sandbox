#!/usr/bin/env python3
"""Seattle Art Museum (16000474), Seattle — individual manual sculpt.
Evidence read/seen: S7: Art Moderne concrete/sandstone museum, single-story front west facade terrace; Photos NOT digitized — text-only. Footprint named Seattle Asian Art Museum.
Footprint: Overture 2026-12-16.0 GERS 0314651a-00a5-4c2b-9a36-e89558dc66ac, plan 77.3x49.9 m, fill 0.65, azimuth 150.7 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8 m, total 10 m. 1-2 stories; Overture h8.5 eave 8 total 10.
Gaps: Text-only; wings/terrace simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'0314651a-00a5-4c2b-9a36-e89558dc66ac','version':2,
  'outline':[[-122.3146034,47.6304582],[-122.3144695,47.6302761],[-122.3144587,47.6302536],[-122.3144464,47.6302286],[-122.3144254,47.6302076],[-122.3143983,47.6301893],[-122.3142537,47.6299927],[-122.3142612,47.6299902],[-122.3142494,47.6299743],[-122.3142409,47.6299738],[-122.3142335,47.6299707],[-122.3142292,47.6299655],[-122.3142291,47.6299596],[-122.3142339,47.6299542],[-122.3142206,47.6299362],[-122.3141079,47.6299738],[-122.314137,47.6300135],[-122.3140234,47.6300514],[-122.3140369,47.6300697],[-122.3139747,47.6300904],[-122.3139717,47.6300863],[-122.3136998,47.6301771],[-122.3138013,47.6303152],[-122.313783,47.6303213],[-122.3138377,47.6303956],[-122.3140183,47.6303354],[-122.3140748,47.6304123],[-122.3141266,47.630395],[-122.3142972,47.630627],[-122.3143546,47.6306078],[-122.3143679,47.6306259],[-122.3144196,47.6306086],[-122.3144303,47.6306232],[-122.3144943,47.6306018],[-122.3145084,47.6306209],[-122.3145585,47.6306042],[-122.3145445,47.6305851],[-122.3145621,47.6305792],[-122.3145405,47.6305497],[-122.3146526,47.6305123],[-122.3146391,47.6304941],[-122.3146326,47.6304935],[-122.3146265,47.6304912],[-122.3146222,47.6304874],[-122.3146206,47.6304828],[-122.3146219,47.6304782],[-122.3146272,47.6304739],[-122.3146132,47.6304549],[-122.3146034,47.6304582]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '16000474', '0314651a-00a5-4c2b-9a36-e89558dc66ac', 'Seattle Art Museum'
WALL, ROOF, ACCENT = (0.82, 0.74, 0.62, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8, 10

def build():
    f = Frame(GERS, 150.7)  # u along principal facade azimuth, v depth
    f.walls_rect(-29.51, 32.82, -9.09, 31.14, 8)  # main mass 62.3x40.2 m
    f.flat_roof(-29.51, 32.82, -9.09, 31.14, 8.12)
    f.shed_roof(-6.34, 9.66, -13.09, -9.09, 6.5, 7, low_side="y0", over=0.25)  # porch roof
    f.column(-6.04, -12.79, 0, 6.6, r=0.14)  # porch column
    f.column(-2.96, -12.79, 0, 6.6, r=0.14)  # porch column
    f.column(0.12, -12.79, 0, 6.6, r=0.14)  # porch column
    f.column(3.2, -12.79, 0, 6.6, r=0.14)  # porch column
    f.column(6.28, -12.79, 0, 6.6, r=0.14)  # porch column
    f.column(9.36, -12.79, 0, 6.6, r=0.14)  # porch column
    f.walls_rect(-20.16, 23.47, -7.08, -4.26, 7.5, mat="accent", h0=4)  # clerestory/glass band
    f.flat_roof(-20.16, 23.47, -7.08, -4.26, 7.62)
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.04, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.11, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.18, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.25, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.32, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.39, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.61, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.68, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.75, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.82, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.89, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.96, 1.4, 0.95, 3.45, mullions=1)  # front floor 1
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.04, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.11, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.18, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.25, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.32, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.39, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.46, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.54, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.61, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.68, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.75, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.82, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.89, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-29.51, -9.09], [32.82, -9.09], 0.96, 1.4, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([32.82, -9.09], [32.82, 31.14], 0.06, 1.4, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([32.82, -9.09], [32.82, 31.14], 0.19, 1.4, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([32.82, -9.09], [32.82, 31.14], 0.31, 1.4, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([32.82, -9.09], [32.82, 31.14], 0.44, 1.4, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([32.82, -9.09], [32.82, 31.14], 0.56, 1.4, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([32.82, -9.09], [32.82, 31.14], 0.69, 1.4, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([32.82, -9.09], [32.82, 31.14], 0.81, 1.4, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([32.82, -9.09], [32.82, 31.14], 0.94, 1.4, 0.95, 3.45, mullions=1)  # side floor 1
    f.rect([32.82, -9.09], [32.82, 31.14], 0.06, 1.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([32.82, -9.09], [32.82, 31.14], 0.19, 1.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([32.82, -9.09], [32.82, 31.14], 0.31, 1.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([32.82, -9.09], [32.82, 31.14], 0.44, 1.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([32.82, -9.09], [32.82, 31.14], 0.56, 1.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([32.82, -9.09], [32.82, 31.14], 0.69, 1.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([32.82, -9.09], [32.82, 31.14], 0.81, 1.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([32.82, -9.09], [32.82, 31.14], 0.94, 1.4, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.04, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.12, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.19, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.27, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.35, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.42, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.5, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.58, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.65, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.73, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.81, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.88, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.96, 1.4, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.04, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.12, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.19, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.27, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.35, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.42, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.5, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.58, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.65, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.73, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.81, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.88, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([32.82, 31.14], [-29.51, 31.14], 0.96, 1.4, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.06, 1.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.19, 1.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.31, 1.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.44, 1.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.56, 1.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.69, 1.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.81, 1.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.94, 1.4, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.06, 1.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.19, 1.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.31, 1.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.44, 1.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.56, 1.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.69, 1.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.81, 1.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-29.51, 31.14], [-29.51, -9.09], 0.94, 1.4, 4.95, 7.45, mullions=1)  # other floor 2
    f.door([-29.51, -9.09], [32.82, -9.09], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-29.51, -9.09], [32.82, -9.09], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-29.51, 32.82, -9.09, 31.14, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.box("wall", -29.51, 32.82, -9.09, -8.79, 8, 10)  # parapet front
    f.box("wall", -29.51, 32.82, 30.84, 31.14, 8, 10)  # parapet back
    f.box("wall", -29.51, -29.21, -9.09, 31.14, 8, 10)  # parapet side
    f.box("wall", 32.52, 32.82, -9.09, 31.14, 8, 10)  # parapet side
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
             "heightNote": '1-2 stories; Overture h8.5 eave 8 total 10.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; wings/terrace simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
