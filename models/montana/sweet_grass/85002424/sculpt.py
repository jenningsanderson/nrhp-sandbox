#!/usr/bin/env python3
"""MANUAL bespoke: Grand Hotel (85002424), Big Timber, 1890.
Read S7 + Photos pp.1,3,5,7 (captions/drawings pp.2,4,6,8).
Evidence: two-story masonry, rectangular, corner 2nd Ave/McLeod; uncoursed
sandstone foundation walls to second-floor level along 2nd Ave, part rear,
north wall; brick primary facade + entire second story + rear additions;
symmetrical facade, 1/1 sash 2nd floor, flat stone lintels/sills; original
entrance in clipped corner at 45deg, stair entrance centre McLeod facade,
later right-half doorway flanked by plate glass, corner entrance closed;
recessed brick panels between floors and above each 2nd-story window;
parapet corbeling at cornice; painted 'Grand Hotel' sign north wall;
two cast-iron columns added north half McLeod facade, open storefront.
Photo p.1 (caption p.2 'South elevation', camera S of clipped S corner):
6 upper bays McLeod (SW) facade left, clipped corner boarded opening,
vertical HOTEL signs flanking, stone ground + 4 sparse upper windows on
2nd Ave (SE) long side right, large boarded opening near corner, 2 narrow
ground windows far end. p.3 north (NW) long wall: ~11 upper, stone ground
W portion, brick ground E portion. p.5 NE end: 3 upper, door+window.
p.7: painted sign, fire escape rear.
FOOTPRINT: Overture/OSM rectangle 26.19x17.0m, long axis NE-SW; no clipped
corner in polygon - chamfer cut 2.4m at S corner per text/photo (flagged).
Heights: parapet 7.6m by photo proportion (tall storefront floor ~3.7m +
upper ~3.1m + parapet); Overture ML 6.59m rejected as low, flagged.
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
 {'gersId':'e44a81ae-e570-4475-aa8e-80bc5a445286','version':2,
  'outline':[[-109.9542727,45.8345566],[-109.9545305,45.8344036],[-109.9543878,45.8342869],[-109.95413,45.8344399],[-109.9542727,45.8345566]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "85002424", "e44a81ae-e570-4475-aa8e-80bc5a445286"
PARAPET = 7.6

def lerp(a, b, t): return [a[0] + (b[0]-a[0])*t, a[1] + (b[1]-a[1])*t]

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    N, W, S, E = pts[0], pts[1], pts[2], pts[3]
    # clipped S corner: cut along SW front (S-W) and SE side (S-E)
    cf = lerp(S, W, 2.4/17.0); cs = lerp(S, E, 2.4/26.19)
    front = (W, cf)          # McLeod SW facade, 6 bays (N half at W end)
    chamfer = (cf, cs)
    side = (cs, E)           # 2nd Ave SE long side, stone ground
    west = (E, N)            # NE end, 3 upper (p.5)
    rear = (W, N)            # NW north wall, 11 upper
    faces = [front, chamfer, side, west, rear]
    for a, bb in faces:
        B.wall(a, bb, PARAPET, "wall", 0, 0)
        # corbelled parapet: stepped strips + dentil row
        B.strip(a, bb, PARAPET-0.85, PARAPET-0.55, "wall", 0.14)
        B.strip(a, bb, PARAPET-0.55, PARAPET-0.28, "wall", 0.24)
        B.strip(a, bb, PARAPET-0.28, PARAPET, "wall", 0.16)
        n, L = B.outward(a, bb); cnt = max(3, int(L/0.55))
        for i in range(cnt):
            B.rect(a, bb, (i+0.5)/cnt, 0.26, PARAPET-0.55, PARAPET-0.30,
                   mat="wall", trim=False, mullions=0)
    # flat roof slab behind parapet (polygon incl chamfer)
    poly = [W, cf, cs, E, N]
    for i in range(1, len(poly)-1):
        g.triangle("roof", P(poly[0], PARAPET-0.35), P(poly[i], PARAPET-0.35),
                   P(poly[i+1], PARAPET-0.35), normal=[0, 1, 0])
    # stone ground floor: SE side full, rear W 55%, west end base
    B.wall(side[0], side[1], 3.7, "trim", 0, 0.03)
    B.wall(lerp(rear[0], rear[1], 0.0), lerp(rear[0], rear[1], 0.55), 3.7, "trim", 0, 0.03)
    B.strip(west[0], west[1], 0, 0.6, "trim", 0.06)
    B.strip(front[0], front[1], 0, 0.5, "trim", 0.06)
    # --- McLeod front: 6 upper sash, recessed panels above + between floors
    f = front
    for i in range(6):
        t = (i+0.5)/6
        B.rect(f[0], f[1], t, 1.0, 4.35, 6.35, mullions=0)          # 1/1 sash
        B.rect(f[0], f[1], t, 1.3, 6.5, 6.95, mat="accent", trim=False, mullions=0)  # recessed panel above (dark inset read)
        B.rect(f[0], f[1], t, 1.5, 3.55, 4.05, mat="accent", trim=False, mullions=0) # panel between floors
    # ground front: N half open storefront w/ 2 cast-iron columns; S half plate glass + central door
    B.rect(f[0], f[1], 0.14, 3.4, 0.5, 3.3, mullions=2)              # open storefront glazing
    B.door(f[0], f[1], 0.33, w=1.1, h0=0.1, h1=2.6, transom=True)
    B.rect(f[0], f[1], 0.44, 1.6, 0.5, 3.1, mullions=1)
    for t in (0.06, 0.24):                                           # cast-iron columns
        p = lerp(f[0], f[1], t); n, L = B.outward(f[0], f[1])
        B.column(p[0]+n[0]*0.35, p[1]+n[1]*0.35, 0, 3.45, r=0.09, mat="accent")
    B.strip(f[0], f[1], 3.3, 3.55, "trim", 0.18)                     # storefront fascia band
    B.rect(f[0], f[1], 0.63, 2.6, 0.6, 3.15, mullions=1)             # plate glass
    B.door(f[0], f[1], 0.80, w=1.15, h0=0.1, h1=2.7, transom=True)   # later central doorway
    B.rect(f[0], f[1], 0.94, 1.5, 0.6, 3.15, mullions=0)
    # clipped corner: closed/boarded entrance + window above, HOTEL sign panels flanking
    B.rect(chamfer[0], chamfer[1], 0.5, 1.5, 0.4, 3.2, mat="trim", mullions=1)
    B.rect(chamfer[0], chamfer[1], 0.5, 1.0, 4.35, 6.35, mullions=0)
    B.rect(f[0], f[1], 0.985, 0.55, 3.9, 6.6, mat="accent", trim=False, mullions=0)  # vertical HOTEL sign
    B.rect(side[0], side[1], 0.02, 0.55, 3.9, 6.6, mat="accent", trim=False, mullions=0)
    # --- 2nd Ave side: 4 sparse upper, boarded opening near corner, 2 narrow ground far
    s = side
    for t in (0.10, 0.42, 0.68, 0.90):
        B.rect(s[0], s[1], t, 1.0, 4.5, 6.35, mullions=0)
    B.rect(s[0], s[1], 0.16, 3.6, 0.7, 3.2, mat="trim", mullions=1)  # boarded storefront
    for t in (0.72, 0.86):
        B.rect(s[0], s[1], t, 0.85, 1.1, 3.0, mullions=0)
    B.door(s[0], s[1], 0.97, w=0.95, h0=0.1, h1=2.5, transom=False)
    # --- north rear: 11 upper, mixed ground, painted sign panel near W corner, fire escape
    r = rear
    for i in range(11):
        B.rect(r[0], r[1], (i+0.5)/11, 0.95, 4.5, 6.35, mullions=0)
    for t in (0.08, 0.18, 0.28, 0.38):
        B.rect(r[0], r[1], t, 0.8, 1.2, 2.9, mullions=0)
    B.door(r[0], r[1], 0.47, w=1.0, h0=0.1, h1=2.5, transom=False)
    for t in (0.62, 0.76, 0.90):
        B.rect(r[0], r[1], t, 1.0, 1.0, 3.0, mullions=0)
    B.door(r[0], r[1], 0.69, w=1.0, h0=0.1, h1=2.5, transom=False)
    B.rect(r[0], r[1], 0.06, 2.6, 5.6, 7.0, mat="accent", trim=False, mullions=0)  # painted Grand Hotel sign
    # simple rear fire-escape balcony + stair (p.7), accent iron
    n, L = B.outward(r[0], r[1]); yaw = math.atan2(-(r[1][1]-r[0][1])/L, (r[1][0]-r[0][0])/L)
    c = lerp(r[0], r[1], 0.82)
    g.box("accent", [c[0]+n[0]*0.55, 3.85, -(c[1]+n[1]*0.55)], [3.2, 0.1, 1.0], yaw=yaw)
    for i in range(7):
        cc = lerp(r[0], r[1], 0.82 + (i-3)*0.016)
        g.box("accent", [cc[0]+n[0]*0.55, 3.6-i*0.5, -(cc[1]+n[1]*0.55)], [0.5, 0.08, 0.9], yaw=yaw)
    # --- west end: 3 upper, window+door+barred small ground (p.5)
    w = west
    for t in (0.22, 0.5, 0.78):
        B.rect(w[0], w[1], t, 1.0, 4.5, 6.35, mullions=0)
    B.rect(w[0], w[1], 0.22, 1.0, 1.0, 3.0, mullions=0)
    B.door(w[0], w[1], 0.45, w=1.0, h0=0.1, h1=2.5, transom=False)
    B.rect(w[0], w[1], 0.65, 0.9, 1.9, 2.7, mullions=2)
    B.rect(w[0], w[1], 0.85, 0.95, 0.9, 2.9, mullions=0)
    # chimney (p.3 rear roof)
    c = lerp(W, N, 0.35); c = lerp(c, S, 0.18)
    g.box("wall", [c[0], PARAPET+0.3, -c[1]], [0.8, 1.6, 0.8])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Grand Hotel", GERS, B,
        [0.52, 0.34, 0.26, 1], [0.36, 0.34, 0.32, 1], [0.20, 0.22, 0.26, 1],
        PARAPET, PARAPET + 1.1,
        "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. Brick 2-story, clipped S corner (cut into OSM rectangle, flagged), stone ground SE/rear, 6-bay McLeod facade recessed panels + corbelled parapet, cast-iron storefront columns, HOTEL sign panels, flat roof. Parapet 7.6m photo proportion; Overture ML 6.59m rejected (flagged). No generator, no photo textures.",
        texture="brick")
