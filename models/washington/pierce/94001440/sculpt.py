#!/usr/bin/env python3
"""Christ Episcopal Church — manual bespoke sculpt, pierce County WA.
S7: Tudor Revival brick/stucco church half-timbered gables bargeboards rose window north, steep asphalt roof, cross-gable addition, bell tower copper. Photo: steep roof half-timber gable.
Footprint (Overture 2026-12-16.0, GERS 8aeb8d18-f4aa-43ce-b6ea-d2362a791b94): 30.0x12.0 m in frame az 90,
area 617 m2, fill 0.89; sculpt origin = footprint vertex-mean
anchor [-122.2992621, 47.190724]. Front = e edge (see evidence/gaps)."""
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
 {'gersId':'8aeb8d18-f4aa-43ce-b6ea-d2362a791b94','version':2,
  'outline':[[-122.2994305,47.1908596],[-122.2994351,47.1908596],[-122.2994345,47.1908163],[-122.2994307,47.1908163],[-122.2994284,47.1906409],[-122.299436,47.1906409],[-122.2994353,47.1905819],[-122.2994287,47.1905819],[-122.2994285,47.1905657],[-122.2991923,47.1905671],[-122.2991924,47.1905727],[-122.299181,47.1905727],[-122.2991811,47.190579],[-122.2991831,47.190579],[-122.2991832,47.1905866],[-122.2991754,47.1905867],[-122.2991765,47.1906459],[-122.2991824,47.1906474],[-122.2991821,47.1906542],[-122.2991847,47.1906555],[-122.2991841,47.1906706],[-122.2991948,47.1906775],[-122.2992034,47.190683],[-122.2992214,47.1906831],[-122.2992209,47.1907922],[-122.2991838,47.1907921],[-122.2991837,47.1908051],[-122.2991736,47.1908051],[-122.2991736,47.1908138],[-122.2991736,47.1908201],[-122.2991793,47.1908201],[-122.2991791,47.1908696],[-122.2991914,47.1908785],[-122.2992526,47.1908781],[-122.2992526,47.1908805],[-122.2993297,47.1908801],[-122.2993297,47.1908763],[-122.2994307,47.1908757],[-122.2994305,47.1908596]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '94001440'; GERS = '8aeb8d18-f4aa-43ce-b6ea-d2362a791b94'; NAME = 'Christ Episcopal Church'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -15, 15, -6, 6  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 6.2)
    f.gable_roof(-15, 15, -6, 6, 6.2, 11.6, axis='x', over=0.35)
    # openings: front 1 bays x 1 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.5]:
        f.arch([X1,Y0], [X1,Y1], t, 1.1, 1.86, 5.08)
    for t in [0.14, 0.86]:
        f.arch([X0,Y1], [X0,Y0], t, 1.1, 1.86, 5.08)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X0,Y0], [X1,Y0], t, 1.1, 1.86, 5.08)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.arch([X1,Y1], [X0,Y1], t, 1.1, 1.86, 5.08)
    f.door([X1,Y0], [X1,Y1], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # tower/belfry (evidence): bell tower copper roof
    f.walls_rect(-16.8, -12.0, -2.4, 2.4, 10.5)
    f.hip_roof(-16.8, -12.0, -2.4, 2.4, 10.5, 14.5, inset=2.3, over=0.3)
    f.arch([-12.0,-2.4], [-12.0,2.4], 0.5, 0.8, 8.3, 10.1)  # belfry opening
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.48, 0.4, 1], "roofColor": [0.34, 0.32, 0.3, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 6.2, "totalHeightM": 11.6,
             "heightNote": 'Eave 6.2m ridge 11.6m tower 14.5m; Overture h 7.03m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.2992621, 47.190724], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 6.2m ridge 11.6m tower 14.5m; Overture h 7.03m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
