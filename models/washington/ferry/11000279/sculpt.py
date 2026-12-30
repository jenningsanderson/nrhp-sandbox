#!/usr/bin/env python3
"""Slagle, Jesse W. & Elizabeth, House — manual bespoke sculpt, ferry County WA.
S7 text-only: 1-story Queen Anne cross-gable drop siding post/pier, two brick chimneys, west front ell entry porch hip roof, cutaway bay, screened rear porch, metal roof.
Footprint (Overture 2026-12-16.0, GERS fcb63cf8-e14a-4895-b979-4b0024207db9): 16.5x12.5 m in frame az 84.0,
area 158 m2, fill 0.68; sculpt origin = footprint vertex-mean
anchor [-118.7361025, 48.6447071]. Front = w edge (see evidence/gaps)."""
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
 {'gersId':'fcb63cf8-e14a-4895-b979-4b0024207db9','version':2,
  'outline':[[-118.736048,48.6446945],[-118.7359927,48.6446983],[-118.736005,48.6447765],[-118.7362266,48.6447614],[-118.7362175,48.6447031],[-118.7361481,48.6447078],[-118.7361397,48.6446541],[-118.7360427,48.6446607],[-118.736048,48.6446945]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '11000279'; GERS = 'fcb63cf8-e14a-4895-b979-4b0024207db9'; NAME = 'Slagle, Jesse W. & Elizabeth, House'
AZ = 84.0  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -8.5, 7.96, -5.59, 6.91  # footprint bounds in local frame, m
POLY = [[3.83, -1.81], [7.95, -1.83], [7.96, 6.91], [-8.43, 6.91], [-8.5, 0.48], [-3.37, 0.45], [-3.3, -5.59], [3.85, -5.53]]  # actual footprint ring in local frame (fill 0.68)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 3.9)
    f.walls_rect(X0, X1, Y0, Y1, 0.6, mat="accent")  # raised foundation/base (evidence)
    f.walls_rect(-8.5, -2.74, -2.46, 6.29, 3.9)  # front gable ell
    f.gable_roof(-8.5, -2.74, -2.46, 6.29, 3.9, 6.2, axis='y', over=0.35)
    f.gable_roof(-8.5, 7.96, -5.59, 6.91, 3.9, 6.4, axis='x', over=0.35)
    # openings: front 2 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.17, 3.2, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.17, 3.2, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.17, 3.2, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.17, 3.2, mullions=2)
    f.door([X0,Y1], [X0,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -9.32, -3.56, -9.09, -4.96, 0, 0.5)
    f.shed_roof(-9.32, -3.56, -9.09, -4.96, 3.0, 3.7, low_side='y0', over=0.25)
    f.column(-9.32, -8.84, 0.5, 3.0, r=0.11)
    f.column(-6.44, -8.84, 0.5, 3.0, r=0.11)
    f.column(-3.56, -8.84, 0.5, 3.0, r=0.11)
    f.chimney(4.67, 0.66, 5.2, 7.2, w=0.75)
    f.chimney(-0.27, 0.66, 5.2, 7.0, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.84, 0.8, 0.7, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 3.9, "totalHeightM": 6.4,
             "heightNote": 'Eave 3.9m ridge 6.4m; Overture h 4.86m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-118.7361025, 48.6447071], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 3.9m ridge 6.4m; Overture h 4.86m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
