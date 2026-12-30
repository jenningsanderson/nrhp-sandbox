#!/usr/bin/env python3
"""US Post Office--Clarkston Main — manual bespoke sculpt, asotin County WA.
S7: one-story buff brick, raised basement, five-bay front, eagle grille entry, limestone frieze/cornice, tile hip front/flat rear, square copper cupola, tall windows. Photo viewed.
Footprint (Overture 2026-12-16.0, GERS 65db8442-c717-480b-a478-0cdf67ef2fa6): 18.2x18.0 m in frame az 0.0,
area 326 m2, fill 1.0; sculpt origin = footprint vertex-mean
anchor [-117.0452803, 46.4111104]. Front = w edge (see evidence/gaps)."""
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
 {'gersId':'65db8442-c717-480b-a478-0cdf67ef2fa6','version':2,
  'outline':[[-117.0451637,46.4111927],[-117.0453973,46.4111925],[-117.045397,46.4110281],[-117.0451634,46.4110284],[-117.0451637,46.4111927]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '91000642'; GERS = '65db8442-c717-480b-a478-0cdf67ef2fa6'; NAME = 'US Post Office--Clarkston Main'
AZ = 0.0  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -9.1, 9.1, -9.0, 9.0  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 5.4)
    f.walls_rect(X0, X1, Y0, Y1, 1.1, mat="accent")  # raised foundation/base (evidence)
    f.hip_roof(-9.1, 9.1, -9.0, 9.0, 5.4, 7.0, inset=7.56, over=0.35)
    # openings: front 5 bays x 1 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.5, 1.62, 4.43, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.5, 1.62, 4.43, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.5, 1.62, 4.43, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.5, 1.62, 4.43, mullions=2)
    f.door([X0,Y1], [X0,Y0], 0.5, w=1.15, h0=1.1, h1=3.6, double=True, transom=True)
    f.steps([X0,Y1], [X0,Y0], 0.5, w=2.0, top=1.1, n=3)
    f.cylinder(0.0, 0.0, 6.6, 8.04, r=0.85, mat="trim", seg=8)  # cupola
    f.cylinder(0.0, 0.0, 8.04, 8.9, r=1.05, mat="roof", seg=8, r_top=0.08)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.9, 5.12, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.78, 0.7, 0.55, 1], "roofColor": [0.45, 0.32, 0.24, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 5.4, "totalHeightM": 7.0,
             "heightNote": 'Eave 5.4m ridge 7.0m cupola ~8.9m; Overture h 5.12m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-117.0452803, 46.4111104], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 5.4m ridge 7.0m cupola ~8.9m; Overture h 5.12m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
