#!/usr/bin/env python3
"""Curlew Bridge — manual bespoke sculpt, ferry County WA.
Photo: steel through-truss bridge over Kettle River, deck, verticals/top chords. S7 text sparse.
Footprint (Overture 2026-12-16.0, GERS 049d2916-e0a6-4b4d-93df-8a83626a8815): 32.0x5.2 m in frame az 90,
area 162 m2, fill 0.94; sculpt origin = footprint vertex-mean
anchor [-118.6003218, 48.8848505]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'049d2916-e0a6-4b4d-93df-8a83626a8815','version':4,
  'outline':[[-118.6002319,48.884795],[-118.6002375,48.8849096],[-118.6004116,48.8849059],[-118.6004061,48.8847914],[-118.6002319,48.884795]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '82004210'; GERS = '049d2916-e0a6-4b4d-93df-8a83626a8815'; NAME = 'Curlew Bridge'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -16, 16, -2.6, 2.6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 1.0)
    f.flat_roof(-16, 16, -2.6, 2.6, 1.0)
    # openings: front 1 bays x 1 floor(s), sides 1 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.5]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.3, 0.75, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.3, 0.75, mullions=2)
    for t in [0.5]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.3, 0.75, mullions=2)
    for t in [0.5]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.3, 0.75, mullions=2)
    f.box("trim", X0, X1, Y0, Y1, 3.4, 4.1)  # deck
    for sx in (-15,-9,-3,3,9,15):
        f.box("accent", sx-0.18, sx+0.18, Y0-0.1, Y0+0.25, 4.1, 7.8)
        f.box("accent", sx-0.18, sx+0.18, Y1-0.25, Y1+0.1, 4.1, 7.8)
    f.box("accent", X0, X1, Y0-0.1, Y0+0.25, 7.5, 7.9)  # top chords
    f.box("accent", X0, X1, Y1-0.25, Y1+0.1, 7.5, 7.9)
    for px in (-12,12):
        f.box("wall", px-0.8, px+0.8, Y0+0.3, Y1-0.3, 0, 3.4)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stucco')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.35, 0.36, 0.34, 1], "roofColor": [0.3, 0.3, 0.3, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 1.0, "totalHeightM": 8.0,
             "heightNote": 'Truss top 7.9m photo.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-118.6003218, 48.8848505], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Truss top 7.9m photo.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
