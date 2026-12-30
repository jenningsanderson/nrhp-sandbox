#!/usr/bin/env python3
"""MANUAL bespoke: Carpenter Paper Company (100012486), 2019 Montana Ave, Billings.
NPS Text/Photos PDFs are the not-digitized placeholder (1965-byte PNG, checked
2026-12-17); sculpted from Montana SHPO/Historic Montana nomination-derived text
+ two exterior photos viewed (front elevation; SW oblique as The Paper Mill).
Evidence: 1917 Western Newspaper Union reinforced-concrete/brick warehouse,
Curtis Oehme, Western Commercial style, multicolored brick, recessed brick
panels, diamond-shaped inlays on vertical pilasters; 1922 east-side addition;
1951 Cushing & Terrell warehouse addition. Photos: 2-story + raised basement
central brick block, stepped parapet, pilasters with diamond inlays, paired
tall windows (some bricked), small basement windows, canopied door at right of
center block; flanking 1-story brick wings (west: glazed storefront + white
overhead door; east: plain with white overhead door, red roof edge); long SW
side with pilaster bays, concrete band/base, small high windows.
Footprint 41.3m SE facade x ~38m deep fits (16,760 sq ft floor); principal
facade = SE edge on Montana Ave, u SW->NE, v inward NW. Heights: center
parapet 8.6m/step 9.0m, wings 5.0m by photo (Overture ML 6.67m is a blend).
Rear/NE fenestration inferred warehouse-regular.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'530074ee-1f7a-4927-a7e5-53bbe470e9fd','version':2,
  'outline':[[-108.4959553,45.7857052],[-108.4962424,45.7860012],[-108.4962591,45.7859933],[-108.4963703,45.7859409],[-108.4966834,45.7857956],[-108.4965534,45.7856601],[-108.4964084,45.7855092],[-108.4963972,45.7854968],[-108.4959553,45.7857052]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100012486", "530074ee-1f7a-4927-a7e5-53bbe470e9fd"
EU = (0.830, 0.557); EV = (-0.557, 0.830); ORIGIN = (11.15, -16.4)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U0, U1, V1 = -20.65, 20.65, 38.0

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def block(u0, u1, v0, v1, h, mat="wall"):
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], h, mat, 0, 0)
        # flat roof slab
        B.roof_quad("roof", (T(u0, v0), h-0.12), (T(u1, v0), h-0.12), (T(u1, v1), h-0.12), (T(u0, v1), h-0.12))
    block(U0, -8.5, 0, V1, 5.0)          # west wing
    block(8.5, U1, 0, V1, 5.0)           # east wing
    block(-8.5, 8.5, 0, V1, 8.6)         # central 2-story block
    front = S(U0, 0, U1, 0)
    def at(u): return (u - U0) / (U1 - U0)
    # stepped parapet on center front + cornice strips
    for (u0, u1, h) in [(-8.5, -3.0, 8.85), (-3.0, 3.0, 9.05), (3.0, 8.5, 8.85)]:
        seg = S(u0, -0.15, u1, -0.15); B.wall(seg[0], seg[1], h, "wall", 8.55, 0)
    seg = S(-8.5, 0, 8.5, 0); B.strip(seg[0], seg[1], 8.25, 8.5, "wall", 0.18)
    B.strip(seg[0], seg[1], 4.85, 5.1, "wall", 0.12)   # floor band
    for (u0, u1) in [(U0, -8.5), (8.5, U1)]:
        s2 = S(u0, 0, u1, 0); B.strip(s2[0], s2[1], 4.8, 5.02, "wall", 0.15)
    # concrete base front
    B.strip(front[0], front[1], 0, 0.5, "trim", 0.06)
    # pilasters with diamond inlays on center front
    for u in (-8.1, -2.85, 2.85, 8.1):
        B.rect(front[0], front[1], at(u), 0.85, 0.5, 8.25, mat="wall", trim=False, mullions=0)
        for h in (7.85, 4.55):
            B.poly(front[0], front[1], at(u), 0.42, [(0, h-0.3), (0.5, h), (0, h+0.3), (-0.5, h)], "trim", 0.12)
    # center windows: 3 bays, paired tall; some bricked (wall mat) per photo
    for u in (-5.5, 0.0, 5.5):
        for du in (-0.85, 0.85):
            bricked = (u == 0.0 and du > 0) or (u == 5.5 and du < 0)
            B.rect(front[0], front[1], at(u+du), 1.05, 5.55, 7.65, mat="wall" if bricked else "accent", mullions=0)
            if not (u == 5.5 and du > 0):  # door bay ground right
                B.rect(front[0], front[1], at(u+du), 1.05, 1.55, 4.45, mullions=0)
            B.rect(front[0], front[1], at(u+du), 0.8, 0.55, 1.05, mullions=0)
    # recessed panels between upper windows (trim outline effect via wall rect)
    for u in (-5.5, 0.0, 5.5):
        B.rect(front[0], front[1], at(u), 0.5, 5.55, 7.65, mat="wall", trim=False, mullions=0)
    # canopied door right of center
    B.door(front[0], front[1], at(6.9), w=1.25, h0=0.15, h1=2.9, transom=False)
    B.roof_quad("trim", (T(5.9, -0.95), 3.25), (T(7.9, -0.95), 3.25), (T(7.9, 0.1), 3.45), (T(5.9, 0.1), 3.45))
    B.steps(front[0], front[1], at(6.9), w=1.8, top=0.3, n=2)
    # west wing front: glazed storefront + white overhead door
    B.rect(front[0], front[1], at(-17.6), 5.2, 0.35, 3.6, mullions=3)
    B.rect(front[0], front[1], at(-17.6), 5.6, 3.7, 4.55, mat="trim", trim=False, mullions=0)
    B.rect(front[0], front[1], at(-11.8), 3.6, 0.15, 3.9, mat="trim", trim=False, mullions=0)
    for du in (-1.2, -0.4, 0.4, 1.2):
        B.rect(front[0], front[1], at(-11.8+du), 0.65, 2.55, 3.05, mullions=0)
    # east wing front: white overhead door, plain brick, red roof edge strip
    B.rect(front[0], front[1], at(16.8), 3.4, 0.9, 3.9, mat="trim", trim=False, mullions=0)
    for du in (-0.85, 0.0, 0.85):
        B.rect(front[0], front[1], at(16.8+du), 0.65, 2.7, 3.2, mullions=0)
    seg = S(8.5, 0, U1, 0); B.strip(seg[0], seg[1], 5.02, 5.18, "accent", 0.1)
    # SW side (photo): pilaster bays, concrete band + base, small high windows
    sw = S(U0, V1, U0, 0)
    def atv(v): return 1 - v / V1
    B.strip(sw[0], sw[1], 0, 1.15, "trim", 0.06)
    B.strip(sw[0], sw[1], 3.55, 3.9, "trim", 0.08)
    for i in range(7):
        v = 2.7 + i * 5.4
        B.rect(sw[0], sw[1], atv(v), 0.7, 1.15, 5.0, mat="wall", trim=False, mullions=0)
        if i < 6:
            B.rect(sw[0], sw[1], atv(v+2.7), 1.5, 3.95, 4.7, mullions=0)
    B.door(sw[0], sw[1], atv(35.5), w=1.1, h0=0.15, h1=2.5, transom=False)
    # center-block side walls above wing roofs: upper windows (photo terrace level)
    for seg, flip in [(S(-8.5, 0, -8.5, V1), False), (S(8.5, V1, 8.5, 0), True)]:
        for v in (6, 14, 22, 30):
            B.rect(seg[0], seg[1], (1-v/V1) if flip else v/V1, 1.4, 5.6, 7.5, mullions=0)
    # NE side + rear: warehouse-regular (inferred), rear overhead doors
    ne = S(U1, 0, U1, V1)
    B.strip(ne[0], ne[1], 0, 1.0, "trim", 0.06)
    for i in range(6):
        v = 5.0 + i * 6.0
        B.rect(ne[0], ne[1], v/V1, 1.5, 3.9, 4.65, mullions=0)
        B.rect(ne[0], ne[1], v/V1, 1.3, 1.4, 3.2, mullions=0)
    rear = S(U1, V1, U0, V1)
    for u in (-14, -4, 6, 15):
        B.rect(rear[0], rear[1], (U1-u)/(U1-U0), 3.8, 0.15, 3.9, mat="trim", trim=False, mullions=0)
    for u in (-9, 1, 11):
        B.rect(rear[0], rear[1], (U1-u)/(U1-U0), 1.4, 5.6, 7.4, mullions=0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Carpenter Paper Company", GERS, B,
      [0.58, 0.30, 0.22, 1], [0.38, 0.36, 0.34, 1], [0.15, 0.19, 0.23, 1], 8.6, 9.05,
      "Manual bespoke. NPS PDFs not-digitized placeholder; SHPO/Historic Montana text + front/SW-oblique photos viewed. 1917 Western Commercial brick warehouse, stepped parapet, pilasters with diamond inlays, paired tall windows, 1-story wings with overhead doors. Footprint 41.3x38m fits; center parapet 8.6/step 9.05m, wings 5.0m by photo (Overture ML 6.67 blend). No generator, no photo textures.",
      texture="brick")
