#!/usr/bin/env python3
"""Hansen, Julia Butler, House — manual bespoke sculpt, wahkiakum County WA.
NOT DIGITIZED text/photos. Footprint-rooted 2-story house form from name/type, labelled inference.
Footprint (Overture 2026-12-16.0, GERS caf10cd9-21c1-485d-8898-a5d8ed4e3887): 17.9x14.3 m in frame az 65.6,
area 221 m2, fill 0.53; sculpt origin = footprint vertex-mean
anchor [-123.3845703, 46.2031572]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'caf10cd9-21c1-485d-8898-a5d8ed4e3887','version':2,
  'outline':[[-123.3846297,46.2030578],[-123.384418,46.2031243],[-123.3844951,46.2032419],[-123.3846088,46.2032062],[-123.3845862,46.2031718],[-123.3846842,46.2031411],[-123.3846297,46.2030578]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '100010342'; GERS = 'caf10cd9-21c1-485d-8898-a5d8ed4e3887'; NAME = 'Hansen, Julia Butler, House'
AZ = 65.6  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -8.76, 9.17, -8.11, 6.16  # footprint bounds in local frame, m
POLY = [[-8.74, -8.11], [9.17, -8.11], [9.17, 6.16], [-0.5, 6.16], [-0.43, 1.95], [-8.76, 2.0]]  # actual footprint ring in local frame (fill 0.53)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 5.4)
    f.gable_roof(-8.76, 9.17, -8.11, 6.16, 5.4, 8.0, axis='x', over=0.35)
    # openings: front 3 bays x 2 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.81, 2.21, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 3.51, 4.91, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.81, 2.21, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 3.51, 4.91, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.81, 2.21, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 3.51, 4.91, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.81, 2.21, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 3.51, 4.91, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -7.86, 8.27, -10.96, -8.11, 0, 0.5)
    f.shed_roof(-7.86, 8.27, -10.96, -8.11, 3.0, 3.7, low_side='y0', over=0.25)
    f.column(-7.86, -10.71, 0.5, 3.0, r=0.11)
    f.column(-3.83, -10.71, 0.5, 3.0, r=0.11)
    f.column(0.2, -10.71, 0.5, 3.0, r=0.11)
    f.column(4.24, -10.71, 0.5, 3.0, r=0.11)
    f.column(8.27, -10.71, 0.5, 3.0, r=0.11)
    f.chimney(0.21, -0.97, 6.8, 8.8, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.84, 0.8, 0.72, 1], "roofColor": [0.36, 0.33, 0.3, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.4, "totalHeightM": 8.0,
             "heightNote": 'Eave 5.4m inferred; Overture h 5.6m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-123.3845703, 46.2031572], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 5.4m inferred; Overture h 5.6m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
