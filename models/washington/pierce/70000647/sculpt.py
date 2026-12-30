#!/usr/bin/env python3
"""Fort Nisqually Granary and Factor's House — manual bespoke sculpt, pierce County WA.
S7 cached, photos not digitized; Factor's House/granary log-era form inferred labelled (gallery porch).
Footprint (Overture 2026-12-16.0, GERS cdd0c6c2-80f4-438a-887d-00c557d63ee8): 24.0x10.0 m in frame az 90,
area 289 m2, fill 0.61; sculpt origin = footprint vertex-mean
anchor [-122.5325745, 47.3035314]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'cdd0c6c2-80f4-438a-887d-00c557d63ee8','version':2,
  'outline':[[-122.5324156,47.3035623],[-122.5326734,47.3036212],[-122.5327334,47.3035005],[-122.5324756,47.3034416],[-122.5324156,47.3035623]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '70000647'; GERS = 'cdd0c6c2-80f4-438a-887d-00c557d63ee8'; NAME = "Fort Nisqually Granary and Factor's House"
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -12, 12, -5, 5  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 4.2)
    f.gable_roof(-12, 12, -5, 5, 4.2, 7.2, axis='x', over=0.35)
    # openings: front 5 bays x 2 floor(s), sides 2 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 0.63, 1.72, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 2.73, 3.82, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 0.63, 1.72, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 2.73, 3.82, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 0.63, 1.72, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 2.73, 3.82, mullions=2)
    for t in [0.14, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 0.63, 1.72, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 2.73, 3.82, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    # porch (evidence): deck slab, columns, shed cap
    f.box("trim", -11.52, 11.52, -7.8, -5.0, 0, 0.4)
    f.shed_roof(-11.52, 11.52, -7.8, -5.0, 3.2, 3.9, low_side='y0', over=0.25)
    f.column(-11.52, -7.55, 0.4, 3.2, r=0.11)
    f.column(-7.68, -7.55, 0.4, 3.2, r=0.11)
    f.column(-3.84, -7.55, 0.4, 3.2, r=0.11)
    f.column(0.0, -7.55, 0.4, 3.2, r=0.11)
    f.column(3.84, -7.55, 0.4, 3.2, r=0.11)
    f.column(7.68, -7.55, 0.4, 3.2, r=0.11)
    f.column(11.52, -7.55, 0.4, 3.2, r=0.11)
    f.chimney(-8.4, 0.0, 6.0, 8.0, w=0.75)
    f.chimney(8.4, 0.0, 6.0, 8.0, w=0.75)
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('clapboard')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.78, 0.72, 0.62, 1], "roofColor": [0.42, 0.38, 0.32, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 4.2, "totalHeightM": 7.2,
             "heightNote": 'Eave 4.2m ridge 7.2m; Overture h 4.1m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.5325745, 47.3035314], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 4.2m ridge 7.2m; Overture h 4.1m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
