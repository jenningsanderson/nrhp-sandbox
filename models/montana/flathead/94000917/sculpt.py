#!/usr/bin/env python3
"""MANUAL bespoke: Thibodeau Electric Shop (94000917), 1911, Joseph Gibson,
313 2nd Ave W, Kalispell. Read S7 + Photos pp.1,3,5 (captions 2,4,6:
asf NW / SE / NE, Dec 1992).
Evidence: one-story red brick, recessed central entry (not original),
decorative corbeling across cornice, large rear bay filled with T-111 as
have some front display windows, pressed-metal high ceiling, full basement.
Photo p.1 (NW): short west storefront (14.9m footprint edge) between raised
corner piers, dentil/corbel band under stepped parapet, transom band,
display windows flanking recessed entry (north display partly T-111
panelled), projecting blade sign at south corner (blank, no lettering),
long north side wall receding with painted sign (not modelled) and small
high windows; neighbouring low building at left is NOT subject.
Photo p.3 (SE): rear (east) large filled bay with sign board above, small
window, parapet stepping down toward rear, stove pipes. Photo p.5 (NE):
north/rear corner, large rear opening, plain brick side.
Footprint Overture 19.1 (N-S sides) x 14.9m (W front/E rear) fits photos;
no mismatch. ML height 4.12m = flat roof behind parapet; front parapet
5.0m, corner piers 5.25m by photo proportion vs entry door.
Local: u southward along front (-7.45 N .. +7.45 S), v eastward depth
(0 front .. 19.1 rear). Axes derived from footprint corners.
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
 {'gersId':'206412b5-865f-41b4-b168-5c0bc3436b36','version':2,
  'outline':[[-114.3151071,48.1946472],[-114.3153569,48.1946046],[-114.3153068,48.1944743],[-114.3150571,48.1945169],[-114.3151071,48.1946472]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000917", "206412b5-865f-41b4-b168-5c0bc3436b36"

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # pts: [NE, NW, SW, SE]; front = NW->SW edge, depth NW->NE
    NW, SW, NE = pts[1], pts[2], pts[0]
    def unit(a, c):
        dx, dy = c[0]-a[0], c[1]-a[1]; L = math.hypot(dx, dy); return (dx/L, dy/L), L
    EU, W = unit(NW, SW)          # southward along front, ~14.9
    EV, D = unit(NW, NE)          # eastward depth, ~19.1
    def T(u, v): return [NW[0] + (u+W/2)*EU[0] + v*EV[0], NW[1] + (u+W/2)*EU[1] + v*EV[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    U, PAR = W/2, 5.0
    front = S(-U, 0, U, 0); north = S(-U, 0, -U, D)
    rear = S(U, D, -U, D); south = S(U, D, U, 0)
    # main walls: front parapet 5.0, sides step 4.85 -> 4.45, rear 4.45
    # front wall with central entry opening (recess behind)
    B.wall(T(-U,0), T(-1.15,0), PAR, "wall")
    B.wall(T(1.15,0), T(U,0), PAR, "wall")
    B.wall(T(-1.15,0), T(1.15,0), PAR, "wall", 3.95)   # header over recess
    for seg, sgn in [(north, -1), (south, 1)]:
        # stepped side parapet in 3 lengths (photo p.3 stepping down to rear)
        for i, h in enumerate([4.85, 4.65, 4.45]):
            a = T(sgn*U, D*i/3); c = T(sgn*U, D*(i+1)/3)
            B.wall(a, c, h, "wall")
            B.strip(a, c, h-0.18, h, "wall", 0.10)      # coping course
    B.wall(rear[0], rear[1], 4.45, "wall")
    B.strip(rear[0], rear[1], 4.27, 4.45, "wall", 0.10)
    # flat asphalt roof at ML height behind parapet
    g.quad("roof", P(T(-U,0),4.12), P(T(U,0),4.12), P(T(U,D),4.12), P(T(-U,D),4.12),
           u=6, v=6, normal=[0,1,0])
    # concrete foundation strip
    for seg in (front, north, rear, south):
        B.strip(seg[0], seg[1], 0, 0.35, "trim", 0.05)
    # --- front cornice: corbelled dentil band + stepped courses (p.1) ---
    for h0, h1, off in [(4.05,4.28,0.14),(4.55,4.78,0.22),(4.78,PAR,0.13)]:
        B.strip(front[0], front[1], h0, h1, "wall", off)
    B.strip(front[0], front[1], 4.22, 4.30, "trim", 0.17)
    for i in range(26):                                  # dentils/corbel teeth
        B.rect(front[0], front[1], (i+0.5)/26, 0.30, 4.28, 4.55, mat="wall", trim=False, mullions=0)
    # raised corner piers with caps
    for u in (-U+0.45, U-0.45):
        t = (u+U)/W
        B.rect(front[0], front[1], t, 0.9, 0.35, 5.25, mat="wall", trim=False, mullions=0)
        B.rect(front[0], front[1], t, 1.05, 5.05, 5.25, mat="trim", trim=False, mullions=0)
    def at(u): return (u+U)/W
    # storefront: bulkheads, display windows, transom band, recessed entry
    B.strip(T(-U,0), T(-1.15,0), 0.35, 0.75, "wall", 0.09)        # bulkheads
    B.strip(T(1.15,0), T(U,0), 0.35, 0.75, "wall", 0.09)
    B.strip(front[0], front[1], 3.35, 3.95, "accent", 0.06)        # transom band
    for i in range(12):
        B.rect(front[0], front[1], (i+0.5)/12, 0.08, 3.35, 3.95, mat="trim", trim=False, mullions=0)
    # north display: partly T-111 panelled (vertical boards, trim mat) + glass
    B.rect(front[0], front[1], at(-4.6), 3.6, 0.75, 3.35, mat="accent", mullions=4)
    B.rect(front[0], front[1], at(-2.35), 1.1, 0.75, 3.35, mat="accent", mullions=0)
    # south display: full glass
    B.rect(front[0], front[1], at(4.15), 4.7, 0.75, 3.35, mat="accent", mullions=3)
    # recessed central entry: dark recess box + paired doors set back 1.1m
    rec = S(-1.15, 1.1, 1.15, 1.1)
    B.wall(rec[0], rec[1], 3.95, "wall")
    B.rect(rec[0], rec[1], 0.5, 1.7, 0.1, 2.7, mat="accent", trim=False, mullions=1)
    B.rect(rec[0], rec[1], 0.5, 1.7, 2.85, 3.45, mat="accent", trim=False, mullions=2)
    for sgn in (-1, 1):   # recess cheeks with sidelights
        cheek = S(sgn*1.15, 0, sgn*1.15, 1.1)
        B.wall(cheek[0], cheek[1], 3.95, "wall")
    g.quad("roof", P(T(-1.15,0),3.95), P(T(1.15,0),3.95), P(T(1.15,1.1),3.95),
           P(T(-1.15,1.1),3.95), u=1, v=1, normal=[0,1,0])        # recess soffit
    # projecting blade sign at south corner (blank board, no lettering)
    c = T(U-0.7, -0.9); yaw = math.atan2(-EV[1], EV[0])
    g.box("accent", [c[0], 4.1, -c[1]], [1.5, 0.9, 0.12], yaw=yaw)
    c2 = T(U-0.7, -0.25)
    g.box("accent", [c2[0], 4.78, -c2[1]], [0.7, 0.09, 0.09], yaw=yaw)
    # --- north side: small high windows, one larger mid window (p.1/p.5) ---
    for v, w, h0, h1 in [(4.5,1.0,2.5,3.6),(9.5,1.3,1.6,3.4),(14.5,1.0,2.5,3.6),(17.3,0.9,2.4,3.5)]:
        B.rect(north[0], north[1], v/D, w, h0, h1, mullions=1)
    B.door(north[0], north[1], 16.2/D, w=1.0, h0=0.1, h1=2.4, transom=False)
    # --- south side: sparse windows (unseen in photos, inferred plain) ---
    for v in (5.5, 11.0, 16.0):
        B.rect(south[0], south[1], 1-v/D, 1.1, 1.7, 3.4, mullions=1)
    # --- rear: large T-111 filled bay + sign board + small window (p.3) ---
    def atr(u): return (U-u)/W
    B.rect(rear[0], rear[1], atr(1.6), 5.6, 0.35, 3.15, mat="accent", mullions=6)
    B.rect(rear[0], rear[1], atr(1.6), 4.6, 3.35, 4.05, mat="accent", trim=False, mullions=0)
    B.rect(rear[0], rear[1], atr(-4.9), 1.15, 1.5, 2.9, mullions=1)
    B.door(rear[0], rear[1], atr(-6.3), w=1.0, h0=0.1, h1=2.4, transom=False)
    # stove pipes / vents on roof (p.3)
    for u, v in [(-4.5, 13.5), (3.5, 16.5)]:
        p = T(u, v); g.cylinder("accent", [p[0], 4.12, -p[1]], 0.11, 1.15, segments=8)
    p = T(-5.8, 6.0); g.box("wall", [p[0], 4.55, -p[1]], [0.75, 0.85, 0.75],
                             yaw=math.atan2(-EU[1], EU[0]))   # small brick stack
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Thibodeau Electric Shop", GERS, B,
        [0.52,0.27,0.20,1], [0.30,0.29,0.28,1], [0.15,0.19,0.23,1], 4.65, 5.25,
        "Manual bespoke from S7+Photos pp.1,3,5 viewed (asf NW/SE/NE). One-story red brick, "
        "west storefront with recessed central entry, T-111 panelled north display, corbelled "
        "dentil cornice, raised corner piers 5.25m, parapet 5.0m stepping down sides to rear "
        "4.45m, flat roof at Overture ML 4.12m, large T-111 rear bay, blank blade sign. "
        "Footprint 14.9x19.1m Overture fits. No generator, no photo textures.",
        texture="brick")
