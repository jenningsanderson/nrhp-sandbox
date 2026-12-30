#!/usr/bin/env python3
"""Columbia Basin Project Irrigation Division Headquarters Office — manual bespoke sculpt, grant County WA.
S7 text-only: Modern Stripped Classical brick/concrete, raised concrete foundation, racked brick veneer horizontal bands Flemish/common, projecting header wraps. Photos not digitized.
Footprint (Overture 2026-12-16.0, GERS b1e52263-e0e7-4aad-9cb0-0116d3b70ac7): 44.0x22.0 m in frame az 90,
area 1059 m2, fill 0.46; sculpt origin = footprint vertex-mean
anchor [-119.5523719, 47.3213097]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'b1e52263-e0e7-4aad-9cb0-0116d3b70ac7','version':2,
  'outline':[[-119.5527181,47.3212156],[-119.5523556,47.3210945],[-119.5522703,47.3212118],[-119.5524599,47.3212751],[-119.5523847,47.3213785],[-119.5521992,47.3213165],[-119.5521145,47.3214328],[-119.552473,47.3215526],[-119.5527181,47.3212156]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '100004099'; GERS = 'b1e52263-e0e7-4aad-9cb0-0116d3b70ac7'; NAME = 'Columbia Basin Project Irrigation Division Headquarters Office'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -22, 22, -11, 11  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 11.4)
    f.walls_rect(X0, X1, Y0, Y1, 1.6, mat="accent")  # raised foundation/base (evidence)
    f.flat_roof(-22, 22, -11, 11, 11.4)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 10.85, 11.4, "trim", 0.14)  # cornice/parapet band
    # openings: front 11 bays x 3 floor(s), sides 5 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.212, 0.284, 0.356, 0.428, 0.5, 0.572, 0.644, 0.716, 0.788, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.94, 6.92, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 8.74, 10.72, mullions=2)
    for t in [0.14, 0.22, 0.3, 0.38, 0.46, 0.54, 0.62, 0.7, 0.78, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.94, 6.92, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 8.74, 10.72, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.94, 6.92, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 8.74, 10.72, mullions=2)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.14, 3.12, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.94, 6.92, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 8.74, 10.72, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.4, 4.62, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 8.0, 8.22, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.62, 0.44, 0.34, 1], "roofColor": [0.4, 0.38, 0.36, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 11.4, "totalHeightM": 11.4,
             "heightNote": 'Parapet 11.4m; Overture h 10.90m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-119.5523719, 47.3213097], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Parapet 11.4m; Overture h 10.90m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
