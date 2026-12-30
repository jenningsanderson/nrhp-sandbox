#!/usr/bin/env python3
"""Sunset Telephone & Telegraph Building — manual bespoke sculpt, pierce County WA.
Photo: Sunset Telephone 3-story brick hip roof arched ground floor. S7 cached.
Footprint (Overture 2026-12-16.0, GERS ad51ac0e-0954-467b-a13c-24c0a1832368): 36.0x19.9 m in frame az 81.0,
area 711 m2, fill 0.73; sculpt origin = footprint vertex-mean
anchor [-122.4425323, 47.2527514]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'ad51ac0e-0954-467b-a13c-24c0a1832368','version':2,
  'outline':[[-122.4427555,47.2526674],[-122.4427088,47.2526724],[-122.4423236,47.2527133],[-122.4422846,47.2527174],[-122.4423253,47.252894],[-122.4427962,47.252844],[-122.4427555,47.2526674]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '85001809'; GERS = 'ad51ac0e-0954-467b-a13c-24c0a1832368'; NAME = 'Sunset Telephone & Telegraph Building'
AZ = 81.0  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -18.14, 17.88, -6.67, 13.18  # footprint bounds in local frame, m
POLY = [[-18.14, -6.55], [-14.49, -6.52], [14.95, -6.61], [17.88, -6.67], [17.87, 13.18], [-18.07, 13.18]]  # actual footprint ring in local frame (fill 0.73)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 9.6)
    f.hip_roof(-18.14, 17.88, -6.67, 13.18, 9.6, 12.2, inset=8.34, over=0.35)
    # openings: front 9 bays x 3 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.23, 0.32, 0.41, 0.5, 0.59, 0.68, 0.77, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 0.96, 2.62)
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 4.16, 5.82)
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 7.36, 9.02)
    for t in [0.14, 0.243, 0.346, 0.449, 0.551, 0.654, 0.757, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 0.96, 2.62)
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 4.16, 5.82)
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 7.36, 9.02)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 0.96, 2.62)
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 4.16, 5.82)
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 7.36, 9.02)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 0.96, 2.62)
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 4.16, 5.82)
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 7.36, 9.02)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 3.8, 4.02, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 7.0, 7.22, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.66, 0.52, 0.42, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 9.6, "totalHeightM": 12.2,
             "heightNote": 'Eave 9.6m ridge 12.2m; Overture h 9.8m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4425323, 47.2527514], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 9.6m ridge 12.2m; Overture h 9.8m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
