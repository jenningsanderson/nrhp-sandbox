#!/usr/bin/env python3
"""Rhodesleigh — manual bespoke sculpt, pierce County WA.
Photo: Rhodesleigh brick Jacobethan manor steep roof dormers arched entry (cf Haddaway). S7 cached.
Footprint (Overture 2026-12-16.0, GERS b8564c48-7b6f-4c82-adb4-02bf292933fa): 36.0x18.0 m in frame az 90,
area 482 m2, fill 0.46; sculpt origin = footprint vertex-mean
anchor [-122.5345859, 47.1591726]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'b8564c48-7b6f-4c82-adb4-02bf292933fa','version':2,
  'outline':[[-122.5348977,47.1591681],[-122.5348345,47.1590556],[-122.5346659,47.1590996],[-122.5346498,47.1590708],[-122.5345981,47.1590843],[-122.5346047,47.159096],[-122.5343915,47.1591517],[-122.5343855,47.1591409],[-122.5343047,47.159162],[-122.5343584,47.1592576],[-122.5343707,47.1592544],[-122.5343776,47.1592668],[-122.5344593,47.1592455],[-122.5344517,47.1592319],[-122.5345705,47.1592009],[-122.5345783,47.1592149],[-122.5346652,47.1591922],[-122.5346598,47.1591826],[-122.5347004,47.159172],[-122.5347139,47.1591961],[-122.5348212,47.159168],[-122.534831,47.1591855],[-122.5348977,47.1591681]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '83003352'; GERS = 'b8564c48-7b6f-4c82-adb4-02bf292933fa'; NAME = 'Rhodesleigh'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -18, 18, -9, 9  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 9.4)
    f.gable_roof(-18, 18, -9, 9, 9.4, 13.6, axis='x', over=0.35)
    # openings: front 7 bays x 3 floor(s), sides 3 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.26, 0.38, 0.5, 0.62, 0.74, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.94, 2.57, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.07, 5.7, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 7.21, 8.84, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.94, 2.57, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.07, 5.7, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 7.21, 8.84, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.94, 2.57, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.07, 5.7, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 7.21, 8.84, mullions=2)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.94, 2.57, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.07, 5.7, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 7.21, 8.84, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.chimney(-15.12, 0.0, 12.4, 14.6, w=0.75)
    f.chimney(15.12, 0.0, 12.4, 14.6, w=0.75)
    f.box("wall", -11.35, -10.25, -6.36, -5.16, 9.2, 10.55)  # dormer
    f.gable_roof(-11.35, -10.25, -6.36, -5.16, 10.55, 11.15, axis="y", over=0.15)
    f.rect([-11.35,-6.36], [-10.25,-6.36], 0.5, 0.65, 9.55, 10.4, mullions=1)
    f.box("wall", -0.55, 0.55, -6.36, -5.16, 9.2, 10.55)  # dormer
    f.gable_roof(-0.55, 0.55, -6.36, -5.16, 10.55, 11.15, axis="y", over=0.15)
    f.rect([-0.55,-6.36], [0.55,-6.36], 0.5, 0.65, 9.55, 10.4, mullions=1)
    f.box("wall", 10.25, 11.35, -6.36, -5.16, 9.2, 10.55)  # dormer
    f.gable_roof(10.25, 11.35, -6.36, -5.16, 10.55, 11.15, axis="y", over=0.15)
    f.rect([10.25,-6.36], [11.35,-6.36], 0.5, 0.65, 9.55, 10.4, mullions=1)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.58, 0.42, 0.34, 1], "roofColor": [0.42, 0.36, 0.3, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 9.4, "totalHeightM": 13.6,
             "heightNote": 'Eave 9.4m ridge 13.6m; Overture h 5.8m rejected.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.5345859, 47.1591726], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 9.4m ridge 13.6m; Overture h 5.8m rejected.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
