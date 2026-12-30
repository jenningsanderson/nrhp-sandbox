#!/usr/bin/env python3
"""Slavonian Hall — manual bespoke sculpt, pierce County WA.
Photo: Slavonian Hall 2-story wood hall parapet sign band. S7 cached.
Footprint (Overture 2026-12-16.0, GERS de42e136-cdb3-4c0d-9c83-f86e489e9897): 33.0x14.9 m in frame az 179.4,
area 466 m2, fill 0.93; sculpt origin = footprint vertex-mean
anchor [-122.4673982, 47.2744238]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'de42e136-cdb3-4c0d-9c83-f86e489e9897','version':2,
  'outline':[[-122.467308,47.2743754],[-122.4673115,47.2746517],[-122.4675095,47.2746505],[-122.467506,47.2743747],[-122.4674277,47.2743751],[-122.4674274,47.2743532],[-122.4673849,47.2743535],[-122.467385,47.2743642],[-122.467361,47.2743643],[-122.4673612,47.2743751],[-122.467308,47.2743754]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '76001903'; GERS = 'de42e136-cdb3-4c0d-9c83-f86e489e9897'; NAME = 'Slavonian Hall'
AZ = 179.4  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -25.18, 7.81, -8.15, 6.75  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 7.4)
    f.flat_roof(-25.18, 7.81, -8.15, 6.75, 7.4)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 6.85, 7.4, "trim", 0.14)  # cornice/parapet band
    # openings: front 3 bays x 2 floor(s), sides 6 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.5, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.11, 3.03, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.81, 6.73, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.11, 3.03, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.81, 6.73, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.11, 3.03, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.81, 6.73, mullions=2)
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.11, 3.03, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.81, 6.73, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.0, 4.22, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.78, 0.72, 0.62, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 7.4, "totalHeightM": 7.4,
             "heightNote": 'Parapet 7.4m; Overture h 7.2m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.4673982, 47.2744238], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 7.4m; Overture h 7.2m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
