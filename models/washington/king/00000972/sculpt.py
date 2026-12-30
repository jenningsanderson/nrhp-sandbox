#!/usr/bin/env python3
"""Trommald Building (00000972), Enumclaw — individual manual sculpt.
Evidence read/seen: S7: 2-story Commercial brick masonry post-pier 1920; Photo p1 viewed brick storefront block tall upper windows.
Footprint: Overture 2026-12-16.0 GERS b388b1ef-d830-4e8e-aad0-34b00ae947f1, plan 31.8x17.9 m, fill 0.86, azimuth 120.9 deg; massing rooted in footprint bbox/outline, vertex-mean anchor.
Height: eave 9 m, total 9.9 m. 2 stories; Overture h9.9 eave 9 total 9.9.
Gaps: —"""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json
from _king_trancheA_helpers import Frame
import footprints
FOOTPRINTS=[
 {'gersId':'b388b1ef-d830-4e8e-aad0-34b00ae947f1','version':1,
  'outline':[[-121.9895204,47.2031902],[-121.9898543,47.2033475],[-121.9899754,47.2032302],[-121.9899584,47.2032221],[-121.9897612,47.2031291],[-121.98964,47.2030716],[-121.9895204,47.2031902]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
import build_nrhp_models as bm
REF, GERS, NAME = '00000972', 'b388b1ef-d830-4e8e-aad0-34b00ae947f1', 'Trommald Building'
WALL, ROOF, ACCENT = (0.55, 0.33, 0.27, 1), (0.34, 0.31, 0.28, 1), (0.16, 0.24, 0.32, 1)
EAVE, TOTAL = 9, 9.9

def build():
    f = Frame(GERS, 120.9)  # u along principal facade azimuth, v depth
    f.walls_rect(-13.01, 16.48, -5.75, 10.8, 9)  # main mass 29.5x16.5 m
    f.flat_roof(-13.01, 16.48, -5.75, 10.8, 9.12)
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.06, 2.36, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.17, 2.36, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.28, 2.36, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.39, 2.36, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.5, 2.36, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.61, 2.36, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.72, 2.36, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.83, 2.36, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.94, 2.36, 0.35, 3.6, mullions=2)  # storefront front
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.06, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.17, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.28, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.39, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.5, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.61, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.72, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.83, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([-13.01, -5.75], [16.48, -5.75], 0.94, 1.6, 5.45, 8.45, mullions=1)  # front floor 2
    f.rect([16.48, -5.75], [16.48, 10.8], 0.1, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([16.48, -5.75], [16.48, 10.8], 0.3, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([16.48, -5.75], [16.48, 10.8], 0.5, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([16.48, -5.75], [16.48, 10.8], 0.7, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([16.48, -5.75], [16.48, 10.8], 0.9, 2.6, 0.35, 3.6, mullions=2)  # storefront side
    f.rect([16.48, -5.75], [16.48, 10.8], 0.1, 1.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([16.48, -5.75], [16.48, 10.8], 0.3, 1.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([16.48, -5.75], [16.48, 10.8], 0.5, 1.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([16.48, -5.75], [16.48, 10.8], 0.7, 1.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([16.48, -5.75], [16.48, 10.8], 0.9, 1.6, 5.45, 8.45, mullions=1)  # side floor 2
    f.rect([16.48, 10.8], [-13.01, 10.8], 0.06, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.48, 10.8], [-13.01, 10.8], 0.19, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.48, 10.8], [-13.01, 10.8], 0.31, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.48, 10.8], [-13.01, 10.8], 0.44, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.48, 10.8], [-13.01, 10.8], 0.56, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.48, 10.8], [-13.01, 10.8], 0.69, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.48, 10.8], [-13.01, 10.8], 0.81, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.48, 10.8], [-13.01, 10.8], 0.94, 1.6, 0.95, 3.95, mullions=1)  # back floor 1
    f.rect([16.48, 10.8], [-13.01, 10.8], 0.06, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([16.48, 10.8], [-13.01, 10.8], 0.19, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([16.48, 10.8], [-13.01, 10.8], 0.31, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([16.48, 10.8], [-13.01, 10.8], 0.44, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([16.48, 10.8], [-13.01, 10.8], 0.56, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([16.48, 10.8], [-13.01, 10.8], 0.69, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([16.48, 10.8], [-13.01, 10.8], 0.81, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([16.48, 10.8], [-13.01, 10.8], 0.94, 1.6, 5.45, 8.45, mullions=1)  # back floor 2
    f.rect([-13.01, 10.8], [-13.01, -5.75], 0.1, 1.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-13.01, 10.8], [-13.01, -5.75], 0.3, 1.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-13.01, 10.8], [-13.01, -5.75], 0.5, 1.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-13.01, 10.8], [-13.01, -5.75], 0.7, 1.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-13.01, 10.8], [-13.01, -5.75], 0.9, 1.6, 0.95, 3.95, mullions=1)  # other floor 1
    f.rect([-13.01, 10.8], [-13.01, -5.75], 0.1, 1.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-13.01, 10.8], [-13.01, -5.75], 0.3, 1.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-13.01, 10.8], [-13.01, -5.75], 0.5, 1.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-13.01, 10.8], [-13.01, -5.75], 0.7, 1.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.rect([-13.01, 10.8], [-13.01, -5.75], 0.9, 1.6, 5.45, 8.45, mullions=1)  # other floor 2
    f.door([-13.01, -5.75], [16.48, -5.75], 0.5, w=1.3, h0=0.0, h1=2.5, double=False)
    f.steps([-13.01, -5.75], [16.48, -5.75], 0.5, w=2.3, top=0.5, n=3)
    f.walls_rect(-13.01, 16.48, -5.75, 10.8, 0.55, mat="trim", h0=0.0)  # base/foundation band
    f.walls_rect(-13.19, 16.66, -5.93, 10.98, 9, mat="trim", h0=8.5)  # cornice band
    f.box("wall", -13.01, 16.48, -5.75, -5.45, 9, 9.9)  # parapet front
    f.box("wall", -13.01, 16.48, 10.5, 10.8, 9, 9.9)  # parapet back
    f.box("wall", -13.01, -12.71, -5.75, 10.8, 9, 9.9)  # parapet side
    f.box("wall", 16.18, 16.48, -5.75, 10.8, 9, 9.9)  # parapet side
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
             "heightNote": '2 stories; Overture h9.9 eave 9 total 9.9.'}
    res = bm.write_gltf(model, f.B.g, b"")
    out = here / "candidate.gltf"
    data = json.loads(out.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt (%s/sculpt.py); no photo textures" % REF
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
                      "anchorLonLat": [round(f.anchor[0], 7), round(f.anchor[1], 7)],
                      "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
                      "inference": '—'}
    out.write_text(json.dumps(data, separators=(",", ":")))
    print(REF, out.stat().st_size, "bytes", res["triangles"], "tris anchor", [round(a,7) for a in f.anchor])
