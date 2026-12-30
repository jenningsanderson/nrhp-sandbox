#!/usr/bin/env python3
"""Old Main — manual bespoke sculpt, pierce County WA.
Photo: Old Main large brick collegiate block steep roof dormers chimneys. S7 cached.
Footprint (Overture 2026-12-16.0, GERS 57484488-ee76-456e-a5ee-3590ab1f64a4): 56.0x20.0 m in frame az 90,
area 1442 m2, fill 0.71; sculpt origin = footprint vertex-mean
anchor [-122.440467, 47.1459748]. Front = s edge (see evidence/gaps)."""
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
 {'gersId':'57484488-ee76-456e-a5ee-3590ab1f64a4','version':2,
  'outline':[[-122.4405859,47.1458939],[-122.4405875,47.14583],[-122.4406512,47.14583],[-122.4406529,47.1457452],[-122.4405604,47.1457448],[-122.4405507,47.1457402],[-122.440323,47.145737],[-122.4403123,47.1457288],[-122.4402821,47.1457425],[-122.4402989,47.1457603],[-122.4402962,47.145818],[-122.4403103,47.1458262],[-122.4403619,47.1458268],[-122.4403619,47.1458364],[-122.4403693,47.1458364],[-122.4403666,47.1458884],[-122.4403331,47.1458882],[-122.4403304,47.1459283],[-122.4403371,47.1459285],[-122.4403357,47.1459577],[-122.4403297,47.1459575],[-122.4403282,47.1460107],[-122.440325,47.1461251],[-122.4403595,47.1461256],[-122.4403579,47.1461865],[-122.4402885,47.1461862],[-122.4402878,47.1462223],[-122.4402861,47.1462772],[-122.4403773,47.1462786],[-122.4406422,47.1462797],[-122.4406445,47.1461915],[-122.4405771,47.1461903],[-122.4405795,47.1461265],[-122.440615,47.146126],[-122.440615,47.1461164],[-122.4407233,47.1461169],[-122.440725,47.1460373],[-122.4407039,47.1460373],[-122.4407045,47.1460091],[-122.4407052,47.1459787],[-122.4406147,47.1459789],[-122.4406174,47.1458946],[-122.4405859,47.1458939]]},
]
footprints.use(FOOTPRINTS)
import manual_lib as ml
from _king_trancheA_helpers import Frame
REF = '84003570'; GERS = '57484488-ee76-456e-a5ee-3590ab1f64a4'; NAME = 'Old Main'
AZ = 90  # frame u azimuth (longest footprint edge / principal facade)
X0, X1, Y0, Y1 = -28, 28, -10, 10  # footprint bounds in local frame, m

def build():
    f = Frame(GERS, AZ)
    f.walls_rect(X0, X1, Y0, Y1, 13.8)
    f.gable_roof(-28, 28, -10, 10, 13.8, 17.2, axis='x', over=0.35)
    # openings: front 11 bays x 4 floor(s), sides 4 bays (evidence bay rhythm; rear plain/inferred)
    for t in [0.14, 0.212, 0.284, 0.356, 0.428, 0.5, 0.572, 0.644, 0.716, 0.788, 0.86]:
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 1.03, 2.83, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 4.49, 6.28, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 7.94, 9.73, mullions=2)
        f.rect([X0,Y0], [X1,Y0], t, 0.95, 11.39, 13.18, mullions=2)
    for t in [0.14, 0.22, 0.3, 0.38, 0.46, 0.54, 0.62, 0.7, 0.78, 0.86]:
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 1.03, 2.83, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 4.49, 6.28, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 7.94, 9.73, mullions=2)
        f.rect([X1,Y1], [X0,Y1], t, 0.95, 11.39, 13.18, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 1.03, 2.83, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 4.49, 6.28, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 7.94, 9.73, mullions=2)
        f.rect([X1,Y0], [X1,Y1], t, 0.95, 11.39, 13.18, mullions=2)
    for t in [0.14, 0.38, 0.62, 0.86]:
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 1.03, 2.83, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 4.49, 6.28, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 7.94, 9.73, mullions=2)
        f.rect([X0,Y1], [X0,Y0], t, 0.95, 11.39, 13.18, mullions=2)
    f.door([X0,Y0], [X1,Y0], 0.5, w=1.15, h0=0.05, h1=2.35, double=False, transom=True)
    f.chimney(-14.0, 0.0, 16.0, 18.0, w=0.75)
    f.chimney(14.0, 0.0, 16.0, 18.0, w=0.75)
    f.box("wall", -17.35, -16.25, -7.0, -5.8, 13.6, 14.95)  # dormer
    f.gable_roof(-17.35, -16.25, -7.0, -5.8, 14.95, 15.55, axis="y", over=0.15)
    f.rect([-17.35,-7.0], [-16.25,-7.0], 0.5, 0.65, 13.95, 14.8, mullions=1)
    f.box("wall", -0.55, 0.55, -7.0, -5.8, 13.6, 14.95)  # dormer
    f.gable_roof(-0.55, 0.55, -7.0, -5.8, 14.95, 15.55, axis="y", over=0.15)
    f.rect([-0.55,-7.0], [0.55,-7.0], 0.5, 0.65, 13.95, 14.8, mullions=1)
    f.box("wall", 16.25, 17.35, -7.0, -5.8, 13.6, 14.95)  # dormer
    f.gable_roof(16.25, 17.35, -7.0, -5.8, 14.95, 15.55, axis="y", over=0.15)
    f.rect([16.25,-7.0], [17.35,-7.0], 0.5, 0.65, 13.95, 14.8, mullions=1)
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 4.2, 4.42, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 7.8, 8.02, "trim", 0.07)  # string course
    for a,b in (([X0,Y0],[X1,Y0]),([X1,Y0],[X1,Y1]),([X1,Y1],[X0,Y1]),([X0,Y1],[X0,Y0])):
        f.strip(a, b, 11.4, 11.62, "trim", 0.07)  # string course
    return f

def main():
    f = build()
    bm.facade_texture = ml.plain_texture('brick')
    here = Path(__file__).resolve().parent; bm.OUT = here
    model = {"slug": REF, "name": NAME, "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Photos PDF", "photoPage": "",
             "photoPdfPage": 1, "wallColor": [0.6, 0.46, 0.38, 1], "roofColor": [0.38, 0.36, 0.34, 1],
             "accentColor": [0.16, 0.2, 0.24, 1], "eaveHeightM": 13.8, "totalHeightM": 17.2,
             "heightNote": 'Eave 13.8m ridge 17.2m; Overture h 13.0m.'}
    result = bm.write_gltf(model, f.B.g, b"")
    src = here / f"{REF}.gltf"; data = json.loads(src.read_text())
    data["asset"]["generator"] = "Manual bespoke NRHP sculpt; no photo textures"
    data["extras"] = {"nrhpRef": REF, "overtureBuildingId": GERS,
        "anchorLonLat": [-122.440467, 47.1459748], "anchorMethod": "footprint vertex-mean (WA cache 2026-12-16.0)",
        "heightNote": 'Eave 13.8m ridge 17.2m; Overture h 13.0m.',
        "inference": "Manual model from nomination Section 7 + photos; unseen elevations inferred plain, labelled in README/index."}
    (here / "candidate.gltf").write_text(json.dumps(data, separators=(",", ":")))
    src.unlink(); print(REF, "candidate.gltf", result["triangles"], "tris")

if __name__ == "__main__":
    main()
