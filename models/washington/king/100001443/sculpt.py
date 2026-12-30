#!/usr/bin/env python3
"""Colonnade Hotel (100001443), Seattle — individual manual sculpt.
Evidence read/seen: S7: 1900 Classical Revival 4-story red brick hotel, Flemish bond, site 111x113ft, brick/stone, asphalt roof; Photos not digitized — text-only.
Footprint: Overture 2026-12-16.0 GERS 94fb08c3-d589-48da-9ae1-f2482f697ae2, plan 42.1x42.2 m, fill 0.57, azimuth 165.0 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 16 m, total 18.7 m. 4 stories; Overture h18.7, eave 16 total 18.7.
Gaps: Text-only; footprint fill 0.57, plan simplified."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'94fb08c3-d589-48da-9ae1-f2482f697ae2','version':1,
  'outline':[[-122.3402291,47.6096132],[-122.3400667,47.6096784],[-122.3403105,47.6099404],[-122.3406901,47.6097817],[-122.3404514,47.6095203],[-122.3404414,47.6095246],[-122.3402952,47.6095853],[-122.3404611,47.6097675],[-122.3403955,47.6097945],[-122.3402291,47.6096132]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '100001443', '94fb08c3-d589-48da-9ae1-f2482f697ae2', 'Colonnade Hotel'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.32, 0.3, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 16, 18.7

def build():
    f = Frame(GERS, 165.0)  # u along principal facade azimuth, v depth
    f.walls_rect(-20.45, 11.35, -15.31, 16.58, 16)  # main mass 31.8x31.9 m
    f.flat_roof(-20.45, 11.35, -15.31, 16.58, 16.12)
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.07, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.21, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.36, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.64, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.79, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.93, 2.6, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.07, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.21, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.36, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.5, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.64, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.79, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.93, 1.1, 4.95, 7.45, mullions=1)  # front floor 2
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.07, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.21, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.36, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.5, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.64, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.79, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.93, 1.1, 8.95, 11.45, mullions=1)  # front floor 3
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.07, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.21, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.36, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.5, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.64, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.79, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([-20.45, -15.31], [11.35, -15.31], 0.93, 1.1, 12.95, 15.45, mullions=1)  # front floor 4
    f.rect([11.35, -15.31], [11.35, 16.58], 0.07, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([11.35, -15.31], [11.35, 16.58], 0.21, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([11.35, -15.31], [11.35, 16.58], 0.36, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([11.35, -15.31], [11.35, 16.58], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([11.35, -15.31], [11.35, 16.58], 0.64, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([11.35, -15.31], [11.35, 16.58], 0.79, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([11.35, -15.31], [11.35, 16.58], 0.93, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([11.35, -15.31], [11.35, 16.58], 0.07, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([11.35, -15.31], [11.35, 16.58], 0.21, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([11.35, -15.31], [11.35, 16.58], 0.36, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([11.35, -15.31], [11.35, 16.58], 0.5, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([11.35, -15.31], [11.35, 16.58], 0.64, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([11.35, -15.31], [11.35, 16.58], 0.79, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([11.35, -15.31], [11.35, 16.58], 0.93, 1.1, 4.95, 7.45, mullions=1)  # side floor 2
    f.rect([11.35, -15.31], [11.35, 16.58], 0.07, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([11.35, -15.31], [11.35, 16.58], 0.21, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([11.35, -15.31], [11.35, 16.58], 0.36, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([11.35, -15.31], [11.35, 16.58], 0.5, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([11.35, -15.31], [11.35, 16.58], 0.64, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([11.35, -15.31], [11.35, 16.58], 0.79, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([11.35, -15.31], [11.35, 16.58], 0.93, 1.1, 8.95, 11.45, mullions=1)  # side floor 3
    f.rect([11.35, -15.31], [11.35, 16.58], 0.07, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([11.35, -15.31], [11.35, 16.58], 0.21, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([11.35, -15.31], [11.35, 16.58], 0.36, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([11.35, -15.31], [11.35, 16.58], 0.5, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([11.35, -15.31], [11.35, 16.58], 0.64, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([11.35, -15.31], [11.35, 16.58], 0.79, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([11.35, -15.31], [11.35, 16.58], 0.93, 1.1, 12.95, 15.45, mullions=1)  # side floor 4
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.08, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.25, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.42, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.58, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.75, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.92, 1.1, 0.95, 3.45, mullions=1)  # back floor 1
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.08, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.25, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.42, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.58, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.75, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.92, 1.1, 4.95, 7.45, mullions=1)  # back floor 2
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.08, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.25, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.42, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.58, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.75, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.92, 1.1, 8.95, 11.45, mullions=1)  # back floor 3
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.08, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.25, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.42, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.58, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.75, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([11.35, 16.58], [-20.45, 16.58], 0.92, 1.1, 12.95, 15.45, mullions=1)  # back floor 4
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.07, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.21, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.36, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.5, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.64, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.79, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.93, 1.1, 0.95, 3.45, mullions=1)  # other floor 1
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.07, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.21, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.36, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.5, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.64, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.79, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.93, 1.1, 4.95, 7.45, mullions=1)  # other floor 2
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.07, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.21, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.36, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.5, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.64, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.79, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.93, 1.1, 8.95, 11.45, mullions=1)  # other floor 3
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.07, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.21, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.36, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.5, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.64, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.79, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.rect([-20.45, 16.58], [-20.45, -15.31], 0.93, 1.1, 12.95, 15.45, mullions=1)  # other floor 4
    f.door([-20.45, -15.31], [11.35, -15.31], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-20.45, -15.31], [11.35, -15.31], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-20.45, 11.35, -15.31, 16.58, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-20.63, 11.53, -15.49, 16.76, 16, mat="trim", h0=15.3)  # cornice band
    f.box("wall", -20.45, 11.35, -15.31, -15.01, 16, 18.7)  # parapet front
    f.box("wall", -20.45, 11.35, 16.28, 16.58, 16, 18.7)  # parapet back
    f.box("wall", -20.45, -20.15, -15.31, 16.58, 16, 18.7)  # parapet side
    f.box("wall", 11.05, 11.35, -15.31, 16.58, 16, 18.7)  # parapet side
    f.walls_rect(-20.55, 11.45, -15.41, 16.68, 4.68, mat="trim", h0=4.5)  # belt course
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
             "heightNote": '4 stories; Overture h18.7, eave 16 total 18.7.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": 'Text-only; footprint fill 0.57, plan simplified.'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
