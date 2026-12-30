#!/usr/bin/env python3
"""Sunrise Comfort Station — manual bespoke sculpt, pierce County WA.
S7 cached, photos not digitized; NPS comfort station inferred labelled.
Footprint (Overture 2026-12-16.0, GERS 4444ff95-e8aa-487d-9297-42696a547594): 10.0x5.6 m in frame az 170.2,
area 56 m2, fill 0.73; sculpt origin = footprint vertex-mean
anchor [-121.6598509, 46.9110249]. Front = s edge (see evidence/gaps)."""
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path: _sys.path.insert(0, str(_p))
import json, math
from pathlib import Path
import build_nrhp_models as bm
import footprints
FOOTPRINTS=[
 {'gersId':'4444ff95-e8aa-487d-9297-42696a547594','version':2,
  'outline':[[-121.659898,46.9110651],[-121.6598765,46.9109764],[-121.6598038,46.9109846],[-121.6598253,46.9110733],[-121.659898,46.9110651]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '91000207'; GERS = '4444ff95-e8aa-487d-9297-42696a547594'; NAME = 'Sunrise Comfort Station'
AZ = 170.2  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -5.0, 5.0, -2.79, 2.79  # footprint bounds in local frame, m
POLY = [[-4.95, -2.79], [5.0, -2.79], [4.95, 2.79], [-5.0, 2.79]]  # actual footprint ring in local frame (fill 0.73)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 3.2)
    f.gable_roof(-5.0, 5.0, -2.79, 2.79, 3.2, 5.6, axis='x', over=0.35)
    # openings: front 3 bays x 1 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.96, 2.62, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.96, 2.62, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.96, 2.62, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.96, 2.62, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -4.8, 4.8, -4.46, -2.79, 0, 0.3)
    f.shed_roof(-4.8, 4.8, -4.46, -2.79, 2.8, 3.5, low_side='y0', over=0.25)
    f.column(-4.8, -4.21, 0.3, 2.8, r=0.11)
    f.column(-1.6, -4.21, 0.3, 2.8, r=0.11)
    f.column(1.6, -4.21, 0.3, 2.8, r=0.11)
    f.column(4.8, -4.21, 0.3, 2.8, r=0.11)
    f.chimney(0.0, 0.0, 4.4, 6.4, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stone')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.48, 0.38, 1], "roofColor": [0.45, 0.42, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 3.2, "totalHeightM": 5.6,
             "heightNote": 'Eave 3.2m; Overture h 3.8m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-121.6598509, 46.9110249], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 3.2m; Overture h 3.8m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
