#!/usr/bin/env python3
"""Y.M.C.A. Building — manual bespoke sculpt, pierce County WA.
Photo: YMCA 5-story brick arched windows stone base. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 37e6c7e6-f5af-41ef-aca1-418193675549): 22.5x26.5 m in frame az 170.2,
area 540 m2, fill 0.74; sculpt origin = footprint vertex-mean
anchor [-122.4427714, 47.2567614]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'37e6c7e6-f5af-41ef-aca1-418193675549','version':2,
  'outline':[[-122.4427976,47.2566638],[-122.442527,47.2566948],[-122.4425767,47.2568947],[-122.4428468,47.2568638],[-122.4428326,47.2568067],[-122.4429078,47.2567981],[-122.4428785,47.2566805],[-122.4428039,47.256689],[-122.4427976,47.2566638]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '83003353'; GERS = '37e6c7e6-f5af-41ef-aca1-418193675549'; NAME = 'Y.M.C.A. Building'
AZ = 170.2  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -12.1, 10.43, -9.49, 16.98  # footprint bounds in local frame, m
POLY = [[10.3, -3.8], [10.43, 16.98], [-12.0, 16.98], [-12.1, -3.7], [-5.71, -3.69], [-5.79, -9.46], [7.4, -9.49], [7.46, -3.82]]  # actual footprint ring in local frame (fill 0.74)

def build():
    f = Frame(GERS, AZ)
    for i in range(len(POLY)):  # walls on actual footprint ring
        f.wall(POLY[i], POLY[(i+1) % len(POLY)], 17.6)
    f.flat_roof(-12.1, 10.43, -9.49, 16.98, 17.6)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 17.05, 17.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 6 bays x 5 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 1.06, 2.89)
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 4.58, 6.41)
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 8.1, 9.93)
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 11.62, 13.45)
        f.arch([X0,Y0], [X1,Y0], t, 0.95, 15.14, 16.97)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 1.06, 2.89)
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 4.58, 6.41)
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 8.1, 9.93)
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 11.62, 13.45)
        f.arch([X1,Y1], [X0,Y1], t, 0.95, 15.14, 16.97)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 1.06, 2.89)
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 4.58, 6.41)
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 8.1, 9.93)
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 11.62, 13.45)
        f.arch([X1,Y0], [X1,Y1], t, 0.95, 15.14, 16.97)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 1.06, 2.89)
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 4.58, 6.41)
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 8.1, 9.93)
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 11.62, 13.45)
        f.arch([X0,Y1], [X0,Y0], t, 0.95, 15.14, 16.97)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.2, 4.42, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 8.0, 8.22, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 11.6, 11.82, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 15.0, 15.22, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.6, 0.44, 0.36, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 17.6, "totalHeightM": 17.6,
             "heightNote": 'Parapet 17.6m; Overture h 7.8m rejected.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4427714, 47.2567614], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 17.6m; Overture h 7.8m rejected.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
