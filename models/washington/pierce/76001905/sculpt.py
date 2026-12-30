#!/usr/bin/env python3
"""Wilkeson School — manual bespoke sculpt, pierce County WA.
Photo: Wilkeson School stone 2-story hip roof cupola grouped windows entry. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 54f0d4c5-afb3-49dd-9003-c98947bf234a): 44.0x22.0 m in frame az 90,
area 2065 m2, fill 0.49; sculpt origin = footprint vertex-mean
anchor [-122.0432837, 47.1015071]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'54f0d4c5-afb3-49dd-9003-c98947bf234a','version':2,
  'outline':[[-122.0431922,47.1013098],[-122.0431227,47.1013063],[-122.0430905,47.1016021],[-122.0427201,47.1015835],[-122.0426993,47.1017748],[-122.0431162,47.1017958],[-122.0431239,47.1017255],[-122.0432707,47.1017329],[-122.0432866,47.1015859],[-122.0435183,47.1015975],[-122.0435239,47.1015454],[-122.0435779,47.1015481],[-122.0435894,47.1014422],[-122.0435355,47.1014395],[-122.0435476,47.1013277],[-122.0434914,47.1013249],[-122.0434995,47.1012506],[-122.0432003,47.1012355],[-122.0431922,47.1013098]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '76001905'; GERS = '54f0d4c5-afb3-49dd-9003-c98947bf234a'; NAME = 'Wilkeson School'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -22, 22, -11, 11  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 8.2)
    f.hip_roof(-22, 22, -11, 11, 8.2, 10.4, inset=9.24, over=0.35)
    # openings: front 9 bays x 2 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.23, 0.32, 0.41, 0.5, 0.59, 0.68, 0.77, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 1.5, 1.23, 3.36, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 1.5, 5.33, 7.46, mullions=2)
    for t in [0.14, 0.243, 0.346, 0.449, 0.551, 0.654, 0.757, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 1.5, 1.23, 3.36, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 1.5, 5.33, 7.46, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 1.5, 1.23, 3.36, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 1.5, 5.33, 7.46, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 1.5, 1.23, 3.36, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 1.5, 5.33, 7.46, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -2.64, 2.64, -15.4, -11.0, 0, 0.6)
    f.shed_roof(-2.64, 2.64, -15.4, -11.0, 3.8, 4.5, low_side='y0', over=0.25)
    f.column(-2.64, -15.15, 0.6, 3.8, r=0.11)
    f.column(2.64, -15.15, 0.6, 3.8, r=0.11)
    f.cylinder(0.0, 0.0, 10.0, 11.5, r=0.85, mat="trim", seg=8)  # cupola
    f.cylinder(0.0, 0.0, 11.5, 12.4, r=1.05, mat="roof", seg=8, r_top=0.08)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.6, 4.82, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('stone')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.66, 0.56, 0.46, 1], "roofColor": [0.42, 0.4, 0.38, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 8.2, "totalHeightM": 10.4,
             "heightNote": 'Eave 8.2m ridge 10.4m; Overture h 6.0m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.0432837, 47.1015071], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 8.2m ridge 10.4m; Overture h 6.0m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
