#!/usr/bin/env python3
"""House at 802--804 South G Street — manual bespoke sculpt, pierce County WA.
Photo+S7 cached house form.
Footprint (Overture 2026-12-16.0, GERS d3dd7efe-6f1c-4342-9664-94a55a9de404): 16.6x13.4 m in frame az 82.1,
area 215 m2, fill 0.75; sculpt origin = footprint vertex-mean
anchor [-122.4469009, 47.2554981]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'d3dd7efe-6f1c-4342-9664-94a55a9de404','version':2,
  'outline':[[-122.446779,47.2555146],[-122.4467912,47.2555708],[-122.446943,47.2555557],[-122.4470077,47.2555492],[-122.4469955,47.255493],[-122.4469308,47.2554995],[-122.4469286,47.2554892],[-122.4469936,47.2554828],[-122.4469821,47.2554298],[-122.4469171,47.2554363],[-122.4467653,47.2554515],[-122.4467768,47.2555044],[-122.446779,47.2555146]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '95000229'; GERS = 'd3dd7efe-6f1c-4342-9664-94a55a9de404'; NAME = 'House at 802--804 South G Street'
AZ = 82.1  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -7.24, 9.41, -6.59, 6.78  # footprint bounds in local frame, m
POLY = [[9.36, 0.52], [9.32, 6.78], [-2.29, 6.78], [-7.24, 6.76], [-7.11, 0.38], [-2.25, 0.52], [-2.22, -0.7], [-7.17, -0.72], [-7.08, -6.59], [-2.13, -6.57], [9.4, -6.46], [9.41, -0.6]]  # actual footprint ring in local frame (fill 0.75)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 6.6)
    f.gable_roof(-7.24, 9.41, -6.59, 6.78, 6.6, 10.8, axis='x', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.99, 2.71, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.29, 6.01, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.99, 2.71, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.29, 6.01, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.99, 2.71, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.29, 6.01, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.99, 2.71, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.29, 6.01, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -6.41, 8.58, -10.33, -6.59, 0, 0.5)
    f.shed_roof(-6.41, 8.58, -10.33, -6.59, 3.2, 3.9, low_side='y0', over=0.25)
    f.column(-6.41, -10.08, 0.5, 3.2, r=0.11)
    f.column(-2.66, -10.08, 0.5, 3.2, r=0.11)
    f.column(1.08, -10.08, 0.5, 3.2, r=0.11)
    f.column(4.83, -10.08, 0.5, 3.2, r=0.11)
    f.column(8.58, -10.08, 0.5, 3.2, r=0.11)
    f.chimney(-4.74, 0.1, 9.6, 11.6, w=0.75)
    f.chimney(6.91, 0.1, 9.6, 11.6, w=0.75)
    f.box("wall", -3.63, -2.53, -4.78, -3.58, 6.4, 7.75)  # dormer
    f.gable_roof(-3.63, -2.53, -4.78, -3.58, 7.75, 8.35, axis="y", over=0.15)
    f.rect([-3.63,-4.78], [-2.53,-4.78], 0.5, 0.65, 6.75, 7.6, mullions=1)
    f.box("wall", 4.7, 5.8, -4.78, -3.58, 6.4, 7.75)  # dormer
    f.gable_roof(4.7, 5.8, -4.78, -3.58, 7.75, 8.35, axis="y", over=0.15)
    f.rect([4.7,-4.78], [5.8,-4.78], 0.5, 0.65, 6.75, 7.6, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.7, 0.62, 0.52, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.6, "totalHeightM": 10.8,
             "heightNote": 'Eave 6.6m ridge 10.8m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4469009, 47.2554981], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.6m ridge 10.8m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
