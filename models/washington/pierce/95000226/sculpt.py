#!/usr/bin/env python3
"""Building at 712--716 Sixth Avenue — manual bespoke sculpt, pierce County WA.
S7: single-story brick 3 storefronts heavy timber, three bays brick piers pilasters transoms soldier course metal molding arches plaques, exposed basement rear. Photo: storefronts awnings.
Footprint (Overture 2026-12-16.0, GERS 156ea05d-2177-4e12-b705-3f5b8e0e39f2): 16.6x10.3 m in frame az 80.9,
area 137 m2, fill 0.71; sculpt origin = footprint vertex-mean
anchor [-122.4472592, 47.2571842]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'156ea05d-2177-4e12-b705-3f5b8e0e39f2','version':2,
  'outline':[[-122.4472684,47.257166],[-122.447266,47.2571561],[-122.4472391,47.2571592],[-122.4472419,47.2571704],[-122.4472255,47.2571723],[-122.4472238,47.2571657],[-122.4472058,47.2571678],[-122.4472066,47.2571709],[-122.447181,47.2571739],[-122.4471823,47.2571792],[-122.4471522,47.2571826],[-122.4471699,47.2572549],[-122.4471979,47.2572518],[-122.4471993,47.2572577],[-122.4473396,47.2572417],[-122.4473319,47.2572106],[-122.44738,47.2572051],[-122.4473695,47.2571624],[-122.447323,47.2571677],[-122.4473216,47.2571622],[-122.447308,47.2571637],[-122.4473062,47.2571567],[-122.4472902,47.2571585],[-122.4472914,47.2571634],[-122.4472684,47.257166]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '95000226'; GERS = '156ea05d-2177-4e12-b705-3f5b8e0e39f2'; NAME = 'Building at 712--716 Sixth Avenue'
AZ = 80.9  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -8.62, 7.97, -3.0, 7.29  # footprint bounds in local frame, m
POLY = [[-1.01, -1.86], [-0.98, -2.98], [1.04, -3.0], [1.05, -1.69], [2.26, -1.68], [2.35, -2.4], [3.66, -2.41], [3.71, -2.11], [5.65, -2.02], [5.63, -1.51], [7.97, -1.48], [7.85, 6.64], [5.73, 6.68], [5.73, 7.29], [-5.01, 7.29], [-4.97, 3.73], [-8.62, 3.71], [-8.58, -1.06], [-5.02, -1.02], [-5.02, -1.63], [-4.02, -1.69], [-4.03, -2.39], [-2.71, -2.4], [-2.73, -1.89]]  # actual footprint ring in local frame (fill 0.71)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 4.6)
    f.walls_rect(X0, X1, Y0, Y1, 1.4, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-8.62, 7.97, -3.0, 7.29, 4.6)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.05, 4.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 3 bays x 1 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 3.2, 0.35, 3.91, mullions=3)  # storefront bay
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.35, 3.91, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.35, 3.91, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.35, 3.91, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.6, 0.42, 0.34, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.6, "totalHeightM": 4.6,
             "heightNote": 'Parapet 4.6m; Overture h 5.40m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4472592, 47.2571842], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 4.6m; Overture h 5.40m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
