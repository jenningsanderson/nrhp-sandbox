#!/usr/bin/env python3
"""Meeker, Ezra, Mansion — manual bespoke sculpt, pierce County WA.
Photo: Italianate mansion 2-level porch arched windows bracketed eaves. S7 cached.
Footprint (Overture 2026-12-16.0, GERS ab841cf3-d3b2-4548-99cd-3d65258d221d): 17.3x20.3 m in frame az 90.0,
area 254 m2, fill 0.72; sculpt origin = footprint vertex-mean
anchor [-122.2905871, 47.1909612]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'ab841cf3-d3b2-4548-99cd-3d65258d221d','version':2,
  'outline':[[-122.2905205,47.1909581],[-122.29053,47.1909582],[-122.2905304,47.191051],[-122.2906021,47.1910509],[-122.2906021,47.1910424],[-122.2906379,47.1910423],[-122.2906379,47.1910292],[-122.2907005,47.1910291],[-122.2907004,47.1910077],[-122.2907238,47.1910077],[-122.2907237,47.1909703],[-122.2907003,47.1909704],[-122.2907002,47.1909441],[-122.2906796,47.1909441],[-122.2906794,47.1908671],[-122.2905298,47.1908673],[-122.2905299,47.1909054],[-122.2905183,47.1909058],[-122.2905109,47.1909083],[-122.2905052,47.1909118],[-122.2904988,47.1909172],[-122.2904952,47.190923],[-122.2904944,47.1909322],[-122.2904966,47.1909413],[-122.2905042,47.1909502],[-122.2905134,47.1909563],[-122.2905205,47.1909581]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '71000879'; GERS = 'ab841cf3-d3b2-4548-99cd-3d65258d221d'; NAME = 'Meeker, Ezra, Mansion'
AZ = 90.0  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -10.3, 7.0, -10.4, 9.9  # footprint bounds in local frame, m
POLY = [[5.0, -0.3], [4.3, -0.3], [4.3, 9.9], [-1.1, 9.9], [-1.1, 9.0], [-3.8, 9.0], [-3.8, 7.5], [-8.6, 7.5], [-8.6, 5.1], [-10.3, 5.1], [-10.3, 1.0], [-8.6, 1.0], [-8.6, -1.9], [-7.0, -1.9], [-7.0, -10.4], [4.3, -10.4], [4.3, -6.2], [5.2, -6.1], [5.8, -5.8], [6.2, -5.5], [6.7, -4.9], [7.0, -4.2], [7.0, -3.2], [6.8, -2.2], [6.3, -1.2], [5.6, -0.5]]  # actual footprint ring in local frame (fill 0.72)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 7.0)
    f.gable_roof(-10.3, 7.0, -10.4, 9.9, 7.0, 10.6, axis='x', over=0.35)
    # openings: front 4 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.05, 2.87, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.55, 6.37, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.05, 2.87, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.55, 6.37, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.05, 2.87, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.55, 6.37, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.05, 2.87, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.55, 6.37, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -9.95, 6.65, -16.49, -10.4, 0, 0.8)
    f.shed_roof(-9.95, 6.65, -16.49, -10.4, 3.8, 4.5, low_side='y0', over=0.25)
    f.column(-9.95, -16.24, 0.8, 3.8, r=0.11)
    f.column(-6.63, -16.24, 0.8, 3.8, r=0.11)
    f.column(-3.31, -16.24, 0.8, 3.8, r=0.11)
    f.column(0.01, -16.24, 0.8, 3.8, r=0.11)
    f.column(3.33, -16.24, 0.8, 3.8, r=0.11)
    f.column(6.65, -16.24, 0.8, 3.8, r=0.11)
    f.chimney(3.54, -0.25, 9.4, 11.4, w=0.75)
    f.box("wall", -2.2, -1.1, -7.35, -6.15, 6.8, 8.15)  # dormer
    f.gable_roof(-2.2, -1.1, -7.35, -6.15, 8.15, 8.75, axis="y", over=0.15)
    f.rect([-2.2,-7.35], [-1.1,-7.35], 0.5, 0.65, 7.15, 8.0, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.86, 0.82, 0.74, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.0, "totalHeightM": 10.6,
             "heightNote": 'Eave 7.0m ridge 10.6m; Overture h 8.2m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.2905871, 47.1909612], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 7.0m ridge 10.6m; Overture h 8.2m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
