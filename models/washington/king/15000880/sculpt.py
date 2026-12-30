#!/usr/bin/env python3
"""Woolworth, F.W., Company Store (15000880), Renton — individual manual sculpt.
Evidence read/seen: S7: International Style poured concrete Woolworth 2-story + 1-story adjoining L massing; Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS 35dffa49-33bc-4d5f-b689-ebcb36ec5a2c, plan 43.5x34.8 m, fill 0.64, azimuth 71.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 8.5 m, total 9.7 m. 2 stories; Overture h9.7/floors2 eave 8.5 total 9.7.
Gaps: Text-only."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'35dffa49-33bc-4d5f-b689-ebcb36ec5a2c','version':2,
  'outline':[[-122.207019,47.4800482],[-122.2070196,47.4799914],[-122.2072439,47.4799926],[-122.2072463,47.4797753],[-122.2067747,47.4797729],[-122.2067716,47.4800469],[-122.207019,47.4800482]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '15000880', '35dffa49-33bc-4d5f-b689-ebcb36ec5a2c', 'Woolworth, F.W., Company Store'
WALL, ROOF, ACCENT = (0.84, 0.82, 0.78, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 8.5, 9.7

def build():
    f = Frame(GERS, 71.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-18.13, 16.71, -19.59, 8.21, 8.5)  # main mass 34.8x27.8 m
    f.flat_roof(-18.13, 16.71, -19.59, 8.21, 8.62)
    f.box("roof", -12.71, 11.29, -22.99, -19.59, 4.6, 4.85)  # canopy/marquee
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.05, 2.28, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.14, 2.28, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.23, 2.28, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.32, 2.28, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.41, 2.28, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.5, 2.28, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.59, 2.28, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.68, 2.28, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.77, 2.28, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.86, 2.28, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.95, 2.28, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.05, 2, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.14, 2, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.23, 2, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.32, 2, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.41, 2, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.5, 2, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.59, 2, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.68, 2, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.77, 2, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.86, 2, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([-18.13, -19.59], [16.71, -19.59], 0.95, 2, 5.2, 7.95, mullions=1)  # front floor 2
    f.rect([16.71, -19.59], [16.71, 8.21], 0.06, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([16.71, -19.59], [16.71, 8.21], 0.19, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([16.71, -19.59], [16.71, 8.21], 0.31, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([16.71, -19.59], [16.71, 8.21], 0.44, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([16.71, -19.59], [16.71, 8.21], 0.56, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([16.71, -19.59], [16.71, 8.21], 0.69, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([16.71, -19.59], [16.71, 8.21], 0.81, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([16.71, -19.59], [16.71, 8.21], 0.94, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([16.71, -19.59], [16.71, 8.21], 0.06, 2, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([16.71, -19.59], [16.71, 8.21], 0.19, 2, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([16.71, -19.59], [16.71, 8.21], 0.31, 2, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([16.71, -19.59], [16.71, 8.21], 0.44, 2, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([16.71, -19.59], [16.71, 8.21], 0.56, 2, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([16.71, -19.59], [16.71, 8.21], 0.69, 2, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([16.71, -19.59], [16.71, 8.21], 0.81, 2, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([16.71, -19.59], [16.71, 8.21], 0.94, 2, 5.2, 7.95, mullions=1)  # side floor 2
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.05, 2, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.15, 2, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.25, 2, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.35, 2, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.45, 2, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.55, 2, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.65, 2, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.75, 2, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.85, 2, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.95, 2, 0.95, 3.7, mullions=1)  # back floor 1
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.05, 2, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.15, 2, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.25, 2, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.35, 2, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.45, 2, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.55, 2, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.65, 2, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.75, 2, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.85, 2, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([16.71, 8.21], [-18.13, 8.21], 0.95, 2, 5.2, 7.95, mullions=1)  # back floor 2
    f.rect([-18.13, 8.21], [-18.13, -19.59], 0.06, 2, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-18.13, 8.21], [-18.13, -19.59], 0.19, 2, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-18.13, 8.21], [-18.13, -19.59], 0.31, 2, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-18.13, 8.21], [-18.13, -19.59], 0.44, 2, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-18.13, 8.21], [-18.13, -19.59], 0.56, 2, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-18.13, 8.21], [-18.13, -19.59], 0.69, 2, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-18.13, 8.21], [-18.13, -19.59], 0.81, 2, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-18.13, 8.21], [-18.13, -19.59], 0.94, 2, 0.95, 3.7, mullions=1)  # other floor 1
    f.rect([-18.13, 8.21], [-18.13, -19.59], 0.06, 2, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-18.13, 8.21], [-18.13, -19.59], 0.19, 2, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-18.13, 8.21], [-18.13, -19.59], 0.31, 2, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-18.13, 8.21], [-18.13, -19.59], 0.44, 2, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-18.13, 8.21], [-18.13, -19.59], 0.56, 2, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-18.13, 8.21], [-18.13, -19.59], 0.69, 2, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-18.13, 8.21], [-18.13, -19.59], 0.81, 2, 5.2, 7.95, mullions=1)  # other floor 2
    f.rect([-18.13, 8.21], [-18.13, -19.59], 0.94, 2, 5.2, 7.95, mullions=1)  # other floor 2
    f.door([-18.13, -19.59], [16.71, -19.59], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-18.13, -19.59], [16.71, -19.59], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-18.13, 16.71, -19.59, 8.21, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.box("wall", -18.13, 16.71, -19.59, -19.29, 8.5, 9.7)  # parapet front
    f.box("wall", -18.13, 16.71, 7.91, 8.21, 8.5, 9.7)  # parapet back
    f.box("wall", -18.13, -17.83, -19.59, 8.21, 8.5, 9.7)  # parapet side
    f.box("wall", 16.41, 16.71, -19.59, 8.21, 8.5, 9.7)  # parapet side
    return f

if __name__ == "__main__":
    f = build()
    here = _Path(__file__).resolve().parent
    bm.facade_texture = ml.plain_texture('concrete')
    bm.OUT = here
    model = {"slug": "candidate", "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": WALL, "roofColor": ROOF, "accentColor": ACCENT,
             "eaveHeightM": EAVE, "totalHeightM": TOTAL,
             "heightNote": '2 stories; Overture h9.7/floors2 eave 8.5 total 9.7.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
