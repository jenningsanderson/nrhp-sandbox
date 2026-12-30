#!/usr/bin/env python3
"""Boatman-Ainsworth Hose — manual bespoke sculpt, pierce County WA.
S7: 1.5-story plank house medium gable E-W symmetrical north facade, centre door transom hip entry porch, rear kitchen wing saltbox dormers, white dark shutters wood shingles. Photo matches.
Footprint (Overture 2026-12-16.0, GERS 001df56b-2104-42e1-8586-b9d64ce86209): 16.2x15.8 m in frame az 79.0,
area 181 m2, fill 0.63; sculpt origin = footprint vertex-mean
anchor [-122.5169112, 47.1553832]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'001df56b-2104-42e1-8586-b9d64ce86209','version':2,
  'outline':[[-122.5169616,47.1553603],[-122.5169403,47.155286],[-122.516818,47.1553023],[-122.5168385,47.1553737],[-122.5168043,47.1553783],[-122.5168198,47.1554321],[-122.5169001,47.1554213],[-122.5169045,47.1554368],[-122.5169526,47.1554303],[-122.516949,47.1554177],[-122.5170305,47.1554068],[-122.5170151,47.1553531],[-122.5169616,47.1553603]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '82004277'; GERS = '001df56b-2104-42e1-8586-b9d64ce86209'; NAME = 'Boatman-Ainsworth Hose'
AZ = 79.0  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -8.38, 7.86, -10.09, 5.7  # footprint bounds in local frame, m
POLY = [[-4.21, -1.73], [-4.19, -10.09], [5.28, -10.09], [5.19, -2.13], [7.86, -2.03], [7.8, 3.99], [1.58, 3.97], [1.61, 5.7], [-2.06, 5.69], [-2.13, 4.28], [-8.34, 4.26], [-8.38, -1.74]]  # actual footprint ring in local frame (fill 0.63)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 4.2)
    f.walls_rect(-5.94, 5.42, 4.91, 11.23, 3.4)  # rear kitchen wing saltbox
    f.gable_roof(-5.94, 5.42, 4.91, 11.23, 3.4, 5.4, axis='x', over=0.35)
    f.gable_roof(-8.38, 7.86, -10.09, 5.7, 4.2, 6.8, axis='x', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.63, 1.72, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 2.73, 3.82, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.63, 1.72, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 2.73, 3.82, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.63, 1.72, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 2.73, 3.82, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.63, 1.72, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 2.73, 3.82, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -1.88, 1.36, -14.2, -10.09, 0, 0.4)
    f.shed_roof(-1.88, 1.36, -14.2, -10.09, 2.9, 3.6, low_side='y0', over=0.25)
    f.column(-1.88, -13.95, 0.4, 2.9, r=0.11)
    f.column(1.36, -13.95, 0.4, 2.9, r=0.11)
    f.chimney(-7.08, -2.2, 5.6, 7.6, w=0.75)
    f.chimney(6.56, -2.2, 5.6, 7.6, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.88, 0.86, 0.8, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.2, "totalHeightM": 6.8,
             "heightNote": 'Eave 4.2m ridge 6.8m photo; Overture h 4.94m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.5169112, 47.1553832], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.2m ridge 6.8m photo; Overture h 4.94m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
