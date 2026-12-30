#!/usr/bin/env python3
"""US Post Office--Tacoma Downtown Station--Federal Building — manual bespoke sculpt, pierce County WA.
Photo: Federal Building rusticated stone 3 stories arched ground floor cornice balustrade. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 1c7369d9-1951-4944-a0b3-6ef04eea1dff): 68.0x30.0 m in frame az 90,
area 1939 m2, fill 0.65; sculpt origin = footprint vertex-mean
anchor [-122.4375333, 47.2530145]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'1c7369d9-1951-4944-a0b3-6ef04eea1dff','version':2,
  'outline':[[-122.4374555,47.2533979],[-122.4377647,47.2533663],[-122.4376111,47.2526311],[-122.4373019,47.2526627],[-122.4374555,47.2533979]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '91000657'; GERS = '1c7369d9-1951-4944-a0b3-6ef04eea1dff'; NAME = 'US Post Office--Tacoma Downtown Station--Federal Building'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -34, 34, -15, 15  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 15.6)
    f.walls_rect(X0, X1, Y0, Y1, 3.4, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-34, 34, -15, 15, 15.6)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 15.05, 15.6, "trim", 0.14)  # cornice/parapet band
    # openings: front 9 bays x 3 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.23, 0.32, 0.41, 0.5, 0.59, 0.68, 0.77, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 1.5, 1.56, 4.26)
        f.arch([X0,Y0], [X1,Y0], t, 1.5, 6.76, 9.46)
        f.arch([X0,Y0], [X1,Y0], t, 1.5, 11.96, 14.66)
    for t in [0.14, 0.243, 0.346, 0.449, 0.551, 0.654, 0.757, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 1.5, 1.56, 4.26)
        f.arch([X1,Y1], [X0,Y1], t, 1.5, 6.76, 9.46)
        f.arch([X1,Y1], [X0,Y1], t, 1.5, 11.96, 14.66)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X1,Y0], [X1,Y1], t, 1.5, 1.56, 4.26)
        f.arch([X1,Y0], [X1,Y1], t, 1.5, 6.76, 9.46)
        f.arch([X1,Y0], [X1,Y1], t, 1.5, 11.96, 14.66)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 1.5, 1.56, 4.26)
        f.arch([X0,Y1], [X0,Y0], t, 1.5, 6.76, 9.46)
        f.arch([X0,Y1], [X0,Y0], t, 1.5, 11.96, 14.66)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 7.4, 7.62, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 11.8, 12.02, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('ashlar')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.76, 0.68, 0.56, 1], "roofColor": [0.45, 0.43, 0.4, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 15.6, "totalHeightM": 15.6,
             "heightNote": 'Parapet 15.6m; Overture h 15.2m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4375333, 47.2530145], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 15.6m; Overture h 15.2m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
