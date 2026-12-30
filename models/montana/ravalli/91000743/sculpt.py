#!/usr/bin/env python3
"""MANUAL bespoke: Gavin House (91000743), 1941, Moderne, Stevensville.
Read S7 + Photos p.1 (only photo; pp.2-4 captions/blank).
Evidence: flat-roofed 2-story square frame/stucco, banded multi-light
horizontal casements at cut-away corners (bands of seven wrap SE corner,
larger 4-light+transom below), off-centre east entrance, solid door,
multi-light sidelight, flat awning on single iron pipe w/ exposed rafter
ends, hexagonal multi-light lunette above entrance, rounded concrete
steps, flat-roofed attached garage NE corner facing College St east,
plain parapet face board, 2-story rear (west) porch, smaller shed porch
behind garage on north, exterior chimneys N+S.
Photo p.1 (looking W): dark stucco, white band windows left/SE, entrance
centre w/ awning+lunette, small square windows right, 1-story garage far
right w/ white door, parapet cap light.
Footprint (u=east,v=north, axis -11.6deg): main block u-5.1..3.9
v-7.3..3.3, west porch u-7.7..-5.1, garage u3.9..8.3 v0.3..6.3, north
strip u-1.4..3.9 v3.3..6.3 read as shed-porch/addition (inferred).
Height: ML 4.09m rejected for 2 stories; parapet 6.5m by photo/story.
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
 {'gersId':'719caf1e-8152-4ee0-85ad-91db2b95459d','version':2,
  'outline':[[-114.0911728,46.5099624],[-114.0912519,46.5099741],[-114.0912706,46.5099143],[-114.0912364,46.5099092],[-114.0912473,46.5098745],[-114.0911524,46.5098604],[-114.0911437,46.5098883],[-114.0911264,46.5098858],[-114.091117,46.5099158],[-114.091107,46.5099143],[-114.091104,46.509924],[-114.0910553,46.5099168],[-114.0910385,46.5099707],[-114.0911644,46.5099893],[-114.0911728,46.5099624]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000743", "719caf1e-8152-4ee0-85ad-91db2b95459d"
ANG = math.radians(-11.6); EU = (math.cos(ANG), math.sin(ANG)); EV = (-math.sin(ANG), math.cos(ANG))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
PAR = 6.5
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # main block plan with chamfered SE corner (cut-away band corner)
    plan = [(-5.1,-7.3),(2.6,-7.3),(3.9,-6.0),(3.9,3.3),(-5.1,3.3)]
    for i in range(len(plan)):
        a, bb = plan[i], plan[(i+1)%len(plan)]
        B.wall(T(*a), T(*bb), PAR, "wall")
        B.strip(T(*a), T(*bb), PAR-0.28, PAR, "trim", 0.09)      # plain face board
        B.strip(T(*a), T(*bb), 0, 0.35, "trim", 0.05)            # concrete foundation
    # flat roof slab
    c = T(-0.6, -2.0)
    for i in range(len(plan)):
        a, bb = plan[i], plan[(i+1)%len(plan)]
        g.triangle("roof", P(c, PAR-0.12), P(T(*a), PAR-0.12), P(T(*bb), PAR-0.12), normal=[0,1,0])
    east = S(3.9,-6.0,3.9,3.3); south = S(-5.1,-7.3,2.6,-7.3)
    cham = S(2.6,-7.3,3.9,-6.0); north = S(3.9,3.3,-5.1,3.3); west = S(-5.1,3.3,-5.1,-7.3)
    def band(face, t, w, h0, h1, mull):
        B.rect(face[0], face[1], t, w, h0, h1, mullions=mull)
    # SE band of seven wrapping corner, both floors (larger below w/ transom)
    band(east, 0.16, 2.6, 1.05, 2.75, 3); band(cham, 0.5, 1.5, 1.05, 2.75, 1); band(south, 0.86, 1.9, 1.05, 2.75, 2)
    band(east, 0.16, 2.6, 4.15, 5.55, 3); band(cham, 0.5, 1.5, 4.15, 5.55, 1); band(south, 0.86, 1.9, 4.15, 5.55, 2)
    for face, t, w in [(east,0.16,2.6),(south,0.86,1.9)]:  # transom strip lower band
        B.rect(face[0], face[1], t, w, 2.82, 3.08, mat="accent", trim=False, mullions=3)
    # east: entrance off-centre (v~-0.6), sidelight, small squares north, upper pair
    B.door(east[0], east[1], 0.58, w=1.05, h0=0.25, h1=2.45, transom=False)
    band(east, 0.50, 0.45, 0.6, 2.45, 0)                      # sidelight
    band(east, 0.82, 0.7, 1.7, 2.4, 0); band(east, 0.82, 0.7, 4.6, 5.4, 0)
    band(east, 0.40, 1.1, 4.6, 5.4, 1)
    # hexagonal lunette above entrance (2nd story)
    hexo = [(-0.28,5.02),(0.28,5.02),(0.5,5.38),(0.28,5.78),(-0.28,5.78),(-0.5,5.38)]
    B.poly(east[0], east[1], 0.58, 1.35, [(u, h-0.07) for u,h in hexo], "trim", 0.055)
    B.poly(east[0], east[1], 0.58, 1.18, hexo, "accent", 0.08)
    for du in (-0.22, 0.22):
        B.poly(east[0], east[1], 0.58+du/9.3, 0.06, [(-0.5,5.05),(0.5,5.05),(0.5,5.7),(-0.5,5.7)], "trim", 0.095)
    # flat awning on single iron pipe + exposed rafter ends, rounded steps
    yaw = math.atan2(-EU[1], EU[0])
    ac = T(4.75, -0.6); g.box("roof", [ac[0], 2.78, -ac[1]], [1.7, 0.12, 2.3], yaw=yaw)
    for dv in (-0.95,-0.48,0,0.48,0.95):
        rc = T(5.45, -0.6+dv); g.box("trim", [rc[0], 2.68, -rc[1]], [0.35, 0.09, 0.09], yaw=yaw)
    pc = T(5.35, -0.6); B.column(pc[0], pc[1], 0.25, 2.72, r=0.045, mat="accent")
    for i, (r, h) in enumerate([(1.15,0.10),(0.92,0.20),(0.68,0.30)]):  # rounded steps
        sc = T(4.35+i*0.02, -0.6)
        g.cylinder("trim", [sc[0], 0, -sc[1]], r, h, segments=14)
    # south face: paired casements west, chimney exterior
    band(south, 0.30, 1.8, 1.2, 2.6, 2); band(south, 0.30, 1.8, 4.3, 5.5, 2)
    band(south, 0.58, 0.9, 4.3, 5.5, 1)
    # north face windows (behind shed porch partly)
    band(north, 0.75, 1.6, 4.3, 5.5, 2); band(north, 0.30, 1.2, 4.3, 5.5, 1)
    # west face windows behind porch
    band(west, 0.30, 1.4, 1.2, 2.6, 1); band(west, 0.30, 1.4, 4.3, 5.5, 1)
    B.door(west[0], west[1], 0.62, w=0.95, h0=0.2, h1=2.3, transom=False)
    # 2-story rear porch west: slabs, columns, rails
    for h in (2.95, 5.85):
        pc2 = T(-6.4, 0.0); g.box("roof", [pc2[0], h, -pc2[1]], [2.7, 0.16, 6.8], yaw=yaw)
    for v in (-3.1, -1.05, 1.05, 3.1):
        cc = T(-7.55, v); B.column(cc[0], cc[1], 0, 5.85, r=0.09, mat="trim", square=True)
    for h0 in (0.85, 3.85):
        for seg in [S(-7.55,-3.2,-7.55,3.2), S(-7.55,3.2,-5.1,3.2), S(-5.1,-3.2,-7.55,-3.2)]:
            B.strip(seg[0], seg[1], h0, h0+0.09, "trim", 0.02)
            B.strip(seg[0], seg[1], h0-0.55, h0-0.47, "trim", 0.02)
    # garage NE, 1-story flat, door east
    gar = [ (3.9,0.3),(8.3,0.3),(8.3,6.3),(3.9,6.3) ]
    for i in range(4):
        a, bb = gar[i], gar[(i+1)%4]
        if i == 3: continue  # west side against house/shed
        B.wall(T(*a), T(*bb), 3.05, "wall"); B.strip(T(*a), T(*bb), 2.82, 3.05, "trim", 0.08)
    gc = T(6.1, 3.3); g.box("roof", [gc[0], 3.0, -gc[1]], [4.5, 0.14, 6.1], yaw=yaw)
    ge = S(8.3,0.3,8.3,6.3)
    B.poly(ge[0], ge[1], 0.5, 2.7, [(-0.5,0.05),(0.5,0.05),(0.5,2.45),(-0.5,2.45)], "trim", 0.07)
    for h in (0.65, 1.25, 1.85):
        B.poly(ge[0], ge[1], 0.5, 2.7, [(-0.5,h),(0.5,h),(0.5,h+0.06),(-0.5,h+0.06)], "accent", 0.09)
    band(S(3.9,0.3,8.3,0.3), 0.5, 1.0, 1.5, 2.3, 1)           # garage south window
    # north shed porch strip behind garage
    shed = [(-1.4,3.3),(3.9,3.3),(3.9,6.3),(-1.4,6.3)]
    for i in range(4):
        a, bb = shed[i], shed[(i+1)%4]
        if i in (0, 1): continue
        B.wall(T(*a), T(*bb), 2.75, "wall")
    sc2 = T(1.25, 4.8); g.box("roof", [sc2[0], 2.82, -sc2[1]], [5.5, 0.14, 3.2], yaw=yaw)
    band(S(3.9,6.3,-1.4,6.3), 0.35, 1.4, 1.2, 2.3, 1)
    B.door(S(3.9,6.3,-1.4,6.3)[0], S(3.9,6.3,-1.4,6.3)[1], 0.75, w=0.9, h0=0.15, h1=2.25, transom=False)
    # exterior chimneys S + N (stucco stacks)
    for (u, v) in [(-1.0,-7.55),( -3.5,3.55)]:
        cc = T(u, v); g.box("wall", [cc[0], 3.6, -cc[1]], [0.85, 7.2, 0.6], yaw=yaw)
        g.box("trim", [cc[0], 7.15, -cc[1]], [1.0, 0.18, 0.75], yaw=yaw)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Gavin House", GERS, B,
      [0.52,0.47,0.42,1],[0.30,0.29,0.28,1],[0.15,0.19,0.23,1], PAR, 7.24,
      "Manual bespoke from S7+Photos p.1 viewed. Moderne stucco, flat parapet 6.5m (ML 4.09m rejected for 2 stories, flagged), banded casements wrapping chamfered SE corner, hexagonal lunette, pipe-supported awning, rounded steps, NE garage, west 2-story porch, north shed porch, N+S chimneys. No generator, no photo textures.",
      texture="stucco")
