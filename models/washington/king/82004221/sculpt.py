#!/usr/bin/env python3
"""MANUAL bespoke: Auburn Public Library (82004221), Auburn 1914 Carnegie. S7 read + photo
viewed (from south). Rectangular 2st brick 35x50ft, cast concrete foundation, hip roof
bellcast flare at projecting eaves, composition tile; 4.5x10ft extension center of west
facade projecting above eaves, gable roof w/ pressed-metal parapet, 12ft cast-stone
entrance arch, double panel doors; long casements front, smaller sides/back, small
8-triangular-pane fixed window above each. MATCHED FOOTPRINT 960m2/54x25m is merged/
oversize vs 163m2 library: delineated S7-dimension lobe at W end of polygon, HELD
footprint-fit <2.5, needs split/rematch.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import json, math, struct, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual'))); sys.path.insert(0, str((_REPO / 'pipeline')))
from manual_lib import Builder, plain_texture, P
import footprints
FOOTPRINTS=[
 {'gersId':'e19b22ed-b800-494b-9776-9d241bac3bb0','version':1,
  'outline':[[-122.2283963,47.3093564],[-122.2283937,47.309215],[-122.2277734,47.3092212],[-122.2276779,47.3093981],[-122.2278569,47.3094438],[-122.2279043,47.3093548],[-122.2280696,47.3093532],[-122.2280696,47.3093981],[-122.2281194,47.3093976],[-122.2283538,47.3093953],[-122.2283538,47.3093569],[-122.2283963,47.3093564]]},
]
footprints.use(FOOTPRINTS)
import build_nrhp_models as bm
ROOT = _REPO
REF, GERS = "82004221", "e19b22ed-b800-494b-9776-9d241bac3bb0"
def wa_footprint(gers):
    return footprints.metres(gers), footprints.get(gers)
def finish(B, wall, roof, accent, eave, total, note, tex):
    bm.facade_texture = plain_texture(tex); bm.OUT = ROOT/"models/washington/king/models-by-gers"
    bm.OUT.mkdir(parents=True, exist_ok=True)
    model = {"slug": GERS, "name": "Auburn Public Library", "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Text PDF photos", "photoPage": "",
             "photoPdfPage": 1, "wallColor": wall, "roofColor": roof, "accentColor": accent,
             "eaveHeightM": eave, "totalHeightM": total, "heightNote": note}
    print(bm.write_gltf(model, B.g, b""))
EAVE, RIDGE = 6.4, 10.1  # JUDGE r1: steeper hip
# delineated lobe (S7 dims) inside merged footprint polygon, W end
X0, X1, Y0, Y1 = -23.0, -7.8, -10.0, 0.7
def build():
    pts, b = wa_footprint(GERS); B = Builder(pts)
    B.box("trim", X0-0.1, X1+0.1, Y0-0.1, Y1+0.1, 0, 0.7)      # cast concrete foundation
    B.box("wall", X0, X1, Y0, Y1, 0.7, EAVE)                   # brick 2st
    B.hip(X0, X1, Y0, Y1, EAVE, RIDGE, 3.2, over=0.55)
    B.box("trim", X0-0.35, X1+0.35, Y0-0.35, Y1+0.35, EAVE-0.28, EAVE)  # projecting eave band         # bellcast hip (flare approx by overhang)
    # west entrance extension, projects above eaves, gable + pressed-metal parapet
    cy = (Y0+Y1)/2
    B.box("wall", X0-1.4, X0+0.2, cy-1.55, cy+1.55, 0, EAVE+1.7)
    B.gable(X0-1.4, X0+0.2, cy-1.55, cy+1.55, EAVE+1.7, EAVE+2.9, axis="x", over=0.15, gable_mat="trim")
    west = ([X0-1.4, cy+1.55], [X0-1.4, cy-1.55])
    B.arch(west[0], west[1], 0.5, 2.3, 0.35, 3.95, keystone=True)  # 12ft cast-stone arch
    B.door(west[0], west[1], 0.5, w=1.7, h0=0.35, h1=2.9, double=True, transom=False)
    B.steps(west[0], west[1], 0.5, w=2.6, top=0.35, n=2)
    B.disc(west[0], west[1], 0.5, 0.8, EAVE+0.9, "accent", 0.09, ring=True)
    south = ([X0,Y0],[X1,Y0]); north = ([X1,Y1],[X0,Y1])
    east = ([X1,Y0],[X1,Y1]); westm = ([X0,Y1],[X0,Y0])
    for t in (0.18, 0.42, 0.66, 0.88):  # long casements front (S) + transom lights
        B.rect(south[0], south[1], t, 1.5, 1.5, 4.6, mullions=2)
        B.rect(south[0], south[1], t, 1.5, 4.85, 5.65, mullions=3)
        B.rect(north[0], north[1], t, 1.15, 1.7, 4.3, mullions=1)
        B.rect(north[0], north[1], t, 1.15, 4.55, 5.3, mullions=3)
    for seg in (east, westm):
        for t in (0.28, 0.72):
            if seg is westm and abs(t-0.5) < 0.3: pass
            B.rect(seg[0], seg[1], t, 1.1, 1.7, 4.3, mullions=1)
            B.rect(seg[0], seg[1], t, 1.1, 4.55, 5.3, mullions=3)
    return B
if __name__ == "__main__":
    finish(build(), [0.52,0.30,0.24,1], [0.38,0.34,0.30,1], [0.24,0.32,0.38,1], EAVE, EAVE+2.9,
           "Manual bespoke S7+photo. HELD: matched footprint 960m2 merged vs 35x50ft/163m2 library; delineated lobe modelled at W end, footprint-fit <2.5, needs split/rematch. Bellcast hip, W entrance extension+arch. No generator/textures.",
           tex="brick")
