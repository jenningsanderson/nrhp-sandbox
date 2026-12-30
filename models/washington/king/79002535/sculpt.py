#!/usr/bin/env python3
"""MANUAL bespoke: Ballard Carnegie Library (79002535), Seattle 1904. S7 read + photo
viewed (S main facade). 2.5st compressed cruciform plan, semicircular apse rear (N),
protruding enclosed pedimented portico, 4 colossal Corinthian pilasters, modillioned
entablature/cornice, floral sheet-metal frieze w/ raised letters, stair balcony on 2
white marble Ionic columns, stone voussoired round arch behind, small round-arch
windows + elliptical spider-web leaded windows, reddish-brown gauged brick, rusticated
stone foundation, metal-tile/asphalt roof. Footprint 350m2 cruciform+apse matches S7.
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
 {'gersId':'05b4b333-f193-4ca3-a354-4a4978b78ddc','version':3,
  'outline':[[-122.3835326,47.6690062],[-122.3835371,47.6689936],[-122.3835824,47.6689931],[-122.3835851,47.6688815],[-122.3835121,47.6688815],[-122.3835108,47.6688615],[-122.3834253,47.6688603],[-122.3833681,47.6688621],[-122.3833674,47.6688835],[-122.3833002,47.6688854],[-122.3832985,47.6689916],[-122.3833406,47.6689929],[-122.3833445,47.6690036],[-122.3833531,47.6690148],[-122.3833679,47.6690266],[-122.3833923,47.6690383],[-122.3834228,47.6690461],[-122.3834544,47.6690461],[-122.3834779,47.6690414],[-122.3834954,47.6690351],[-122.3835128,47.6690262],[-122.3835237,47.6690154],[-122.3835326,47.6690062]]},
]
footprints.use(FOOTPRINTS)
import build_nrhp_models as bm
ROOT = _REPO
REF, GERS = "79002535", "05b4b333-f193-4ca3-a354-4a4978b78ddc"
def wa_footprint(gers):
    return footprints.metres(gers), footprints.get(gers)
def finish(B, wall, roof, accent, eave, total, note, tex):
    bm.facade_texture = plain_texture(tex); bm.OUT = ROOT/"models/washington/king/models-by-gers"
    bm.OUT.mkdir(parents=True, exist_ok=True)
    model = {"slug": GERS, "name": "Ballard Carnegie Library", "nrhpRef": REF, "buildingId": GERS,
             "photoTitle": "", "photoCredit": "NRHP nomination Text PDF photos", "photoPage": "",
             "photoPdfPage": 1, "wallColor": wall, "roofColor": roof, "accentColor": accent,
             "eaveHeightM": eave, "totalHeightM": total, "heightNote": note}
    print(bm.write_gltf(model, B.g, b""))
EAVE, RIDGE = 8.6, 11.3
def build():
    pts, b = wa_footprint(GERS); B = Builder(pts)
    for i in range(len(pts)):
        a, bb = pts[i], pts[(i+1) % len(pts)]
        B.wall(a, bb, 1.1, "trim", 0, 0.06)           # rusticated stone foundation
        B.wall(a, bb, EAVE, "wall", 1.1, 0)           # gauged brick
        B.strip(a, bb, EAVE-0.5, EAVE, "trim", 0.16)  # modillioned cornice band
    B.hip(-10.7, 10.7, -10.0, 2.4, EAVE, RIDGE, 4.6, over=0.5)
    # apse roof: fan from arc pts to high center point
    arc = [p for p in pts if p[1] > 2.2]
    apex = [0.2, RIDGE-0.4, -2.6]
    for i in range(len(arc)-1):
        B.g.triangle("roof", P(arc[i], EAVE), P(arc[i+1], EAVE), apex)
    # pedimented portico (S)
    B.box("trim", -5.7, 6.0, -12.75, -9.55, 8.05, 9.0)       # entablature/frieze band
    B.gable(-5.7, 6.0, -12.75, -9.55, 9.0, 11.25, axis="y", over=0.12, gable_mat="wall")
    front = ([-5.7,-12.75],[6.0,-12.75])
    B.disc(front[0], front[1], 0.5, 1.5, 10.05, "accent", 0.10, ring=True)  # oval pediment window
    for x in (-4.9, -1.9, 2.0, 5.1):                          # colossal pilasters
        B.column(x, -12.72, 1.1, 8.05, r=0.34, square=True)
    back = ([-5.2,-12.42],[5.5,-12.42])  # JUDGE r1: arch/door on portico front plane, was hidden inside solid
    B.arch(back[0], back[1], 0.5, 3.4, 3.4, 7.9, keystone=True)  # great round arch
    B.door(back[0], back[1], 0.5, w=1.8, h0=1.1, h1=3.3, double=True, transom=False)
    B.box("trim", -2.2, 2.5, -13.05, -12.42, 3.15, 3.45)        # stair balcony slab
    for x in (-1.7, 2.0):
        B.column(x, -12.95, 1.1, 3.15, r=0.17)                # marble Ionic columns
    B.steps(back[0], back[1], 0.5, w=3.4, top=1.1, n=4)
    for t in (0.16, 0.84):                                    # small round-arch + spider-web
        B.arch(back[0], back[1], t, 1.15, 2.2, 4.6)
        B.disc(back[0], back[1], t, 1.05, 5.9, "accent", 0.09, ring=True)
    # side wings: S windows (diamond panes), E/W tall windows
    for seg in [([-10.8,-10.0],[-5.3,-10.0]), ([5.5,-9.8],[10.6,-9.6])]:
        for t in (0.3, 0.72):
            B.rect(seg[0], seg[1], t, 1.35, 2.0, 4.7, mullions=1)
            B.rect(seg[0], seg[1], t, 1.35, 5.6, 7.9, mullions=1)
    for seg in [([10.7,2.2],[10.6,-9.6]), ([-10.6,2.3],[-10.8,-10.0])]:
        for t in (0.25, 0.55, 0.85):
            B.arch(seg[0], seg[1], t, 1.3, 2.0, 5.2)
            B.rect(seg[0], seg[1], t, 1.2, 5.9, 7.9, mullions=1)
    # apse tall arched windows
    for i in range(1, len(arc)-2, 2):
        B.arch(arc[i], arc[i+1], 0.5, 1.15, 2.0, 5.6)
    return B
if __name__ == "__main__":
    finish(build(), [0.50,0.31,0.25,1], [0.34,0.32,0.30,1], [0.26,0.34,0.40,1], EAVE, RIDGE,
           "Manual bespoke S7+photo. Cruciform+apse footprint, pedimented portico/pilasters/balcony/great arch/spider-web ovals, gauged brick, stone foundation. Eave 8.6 ridge 11.3 (Overture h). No generator/textures.",
           tex="brick")
