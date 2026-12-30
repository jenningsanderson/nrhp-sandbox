#!/usr/bin/env python3
"""Rhodes Medical Arts Building — manual bespoke sculpt, pierce County WA.
S7/photo: 17-story reinforced concrete Medical Arts pre-cast stone tile cladding, setback crown. Photo: tall light tower.
Footprint (Overture 2026-12-16.0, GERS 52ffad0e-4edc-47a0-9106-ce15ae8063ed): 26.0x26.0 m in frame az 90,
area 1262 m2, fill 0.57; sculpt origin = footprint vertex-mean
anchor [-122.4417442, 47.2557987]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'52ffad0e-4edc-47a0-9106-ce15ae8063ed','version':1,
  'outline':[[-122.4420186,47.2558633],[-122.4419511,47.2555706],[-122.4414069,47.2557572],[-122.4416002,47.2560037],[-122.4420186,47.2558633]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '78002769'; GERS = '52ffad0e-4edc-47a0-9106-ce15ae8063ed'; NAME = 'Rhodes Medical Arts Building'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -13, 13, -13, 13  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 54.0)
    f.flat_roof(-13, 13, -13, 13, 54.0)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 53.45, 54.0, "trim", 0.14)  # cornice/parapet band
    # openings: front 7 bays x 17 floor(s), sides 7 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 0.95, 2.6, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 4.13, 5.78, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 7.31, 8.96, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 10.48, 12.13, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 13.66, 15.31, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 16.84, 18.49, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 20.01, 21.66, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 23.19, 24.84, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 26.36, 28.02, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 29.54, 31.19, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 32.72, 34.37, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 35.89, 37.55, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 39.07, 40.72, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 42.25, 43.9, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 45.42, 47.08, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 48.6, 50.25, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.1, 51.78, 53.43, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 0.95, 2.6, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 4.13, 5.78, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 7.31, 8.96, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 10.48, 12.13, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 13.66, 15.31, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 16.84, 18.49, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 20.01, 21.66, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 23.19, 24.84, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 26.36, 28.02, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 29.54, 31.19, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 32.72, 34.37, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 35.89, 37.55, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 39.07, 40.72, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 42.25, 43.9, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 45.42, 47.08, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 48.6, 50.25, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.1, 51.78, 53.43, mullions=2)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 0.95, 2.6, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 4.13, 5.78, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 7.31, 8.96, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 10.48, 12.13, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 13.66, 15.31, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 16.84, 18.49, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 20.01, 21.66, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 23.19, 24.84, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 26.36, 28.02, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 29.54, 31.19, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 32.72, 34.37, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 35.89, 37.55, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 39.07, 40.72, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 42.25, 43.9, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 45.42, 47.08, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 48.6, 50.25, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.1, 51.78, 53.43, mullions=2)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 0.95, 2.6, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 4.13, 5.78, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 7.31, 8.96, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 10.48, 12.13, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 13.66, 15.31, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 16.84, 18.49, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 20.01, 21.66, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 23.19, 24.84, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 26.36, 28.02, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 29.54, 31.19, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 32.72, 34.37, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 35.89, 37.55, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 39.07, 40.72, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 42.25, 43.9, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 45.42, 47.08, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 48.6, 50.25, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.1, 51.78, 53.43, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("wall", -9.0, 9.0, -9.0, 9.0, 54.0, 58.5)  # setback crown photo
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 12.0, 12.22, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 24.0, 24.22, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 36.0, 36.22, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 48.0, 48.22, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.8, 0.76, 0.68, 1], "roofColor": [0.45, 0.43, 0.4, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 54.0, "totalHeightM": 54.0,
             "heightNote": 'Parapet 54m crown 58.5m 17 stories S7.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4417442, 47.2557987], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 54m crown 58.5m 17 stories S7.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
