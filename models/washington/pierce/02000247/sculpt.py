#!/usr/bin/env python3
"""Albers Brothers Mill — manual bespoke sculpt, pierce County WA.
S7: rectangular brick mill 60x90ft, 12ft square silo east, loading dock 3 sides, stacked loading doors, upper 3-over-3 sash low arched sandstone sills. Photo: tall brick mill painted sign.
Footprint (Overture 2026-12-16.0, GERS b6389bdf-564c-4733-a497-a4aee021da13): 27.4x18.2 m in frame az 90,
area 1177 m2, fill 0.77; sculpt origin = footprint vertex-mean
anchor [-122.4337039, 47.2451027]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'b6389bdf-564c-4733-a497-a4aee021da13','version':3,
  'outline':[[-122.4337124,47.2452379],[-122.4339661,47.2452125],[-122.4339086,47.2449478],[-122.4338279,47.2449559],[-122.4338117,47.2448815],[-122.4334554,47.2449171],[-122.4335192,47.2452112],[-122.4335616,47.245207],[-122.4335677,47.2452351],[-122.4337088,47.245221],[-122.4337124,47.2452379]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '02000247'; GERS = 'b6389bdf-564c-4733-a497-a4aee021da13'; NAME = 'Albers Brothers Mill'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -13.7, 13.7, -9.1, 9.1  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 19.5)
    f.flat_roof(-13.7, 13.7, -9.1, 9.1, 19.5)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 18.95, 19.5, "trim", 0.14)  # cornice/parapet band
    # openings: front 6 bays x 5 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 1.1, 1.17, 3.2)
        f.arch([X0,Y0], [X1,Y0], t, 1.1, 5.07, 7.1)
        f.arch([X0,Y0], [X1,Y0], t, 1.1, 8.97, 11.0)
        f.arch([X0,Y0], [X1,Y0], t, 1.1, 12.87, 14.9)
        f.arch([X0,Y0], [X1,Y0], t, 1.1, 16.77, 18.8)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 1.1, 1.17, 3.2)
        f.arch([X1,Y1], [X0,Y1], t, 1.1, 5.07, 7.1)
        f.arch([X1,Y1], [X0,Y1], t, 1.1, 8.97, 11.0)
        f.arch([X1,Y1], [X0,Y1], t, 1.1, 12.87, 14.9)
        f.arch([X1,Y1], [X0,Y1], t, 1.1, 16.77, 18.8)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 1.1, 1.17, 3.2)
        f.arch([X1,Y0], [X1,Y1], t, 1.1, 5.07, 7.1)
        f.arch([X1,Y0], [X1,Y1], t, 1.1, 8.97, 11.0)
        f.arch([X1,Y0], [X1,Y1], t, 1.1, 12.87, 14.9)
        f.arch([X1,Y0], [X1,Y1], t, 1.1, 16.77, 18.8)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 1.1, 1.17, 3.2)
        f.arch([X0,Y1], [X0,Y0], t, 1.1, 5.07, 7.1)
        f.arch([X0,Y1], [X0,Y0], t, 1.1, 8.97, 11.0)
        f.arch([X0,Y1], [X0,Y0], t, 1.1, 12.87, 14.9)
        f.arch([X0,Y1], [X0,Y0], t, 1.1, 16.77, 18.8)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.box("wall", 10.5, 14.1, -8.0, -4.4, 0, 16.0)  # 12ft square brick silo east
    f.box("trim", X0-1.2, X1+1.2, Y0-1.2, Y1+1.2, 0, 1.1)  # loading dock
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.2, 4.42, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 8.2, 8.42, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 12.2, 12.42, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 16.2, 16.42, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.4, 0.32, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 19.5, "totalHeightM": 19.5,
             "heightNote": 'Parapet 19.5m 5 stories; Overture h 21.8m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4337039, 47.2451027], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 19.5m 5 stories; Overture h 21.8m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
