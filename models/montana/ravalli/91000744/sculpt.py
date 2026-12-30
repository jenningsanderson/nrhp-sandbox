#!/usr/bin/env python3
"""MANUAL bespoke: Gleason Building (91000744), Stevensville.
Read S7+continuation + Photos p.1 zoomed (2pp; p.2 caption, view west
elevation). Evidence: two-story rectangular 50x100ft decorative cast
concrete block, sloping roof behind built-up parapet, unpainted raw
concrete, ashlar-faced blocks scored as five varied blocks, principal
elevations west (Main St) + north (Second St), two west storefronts
recessed central entrances/full glazing/wood kick panels, centre west
stair door, steel I-beams over infilled transoms, upper 6-over-1 wood
double-hung symmetrically arranged, concrete lintels/sills, decorative
cast concrete cornice + block parapet, north cornice level, eight
almost evenly spaced upper north windows, north freight double door +
transom toward alley, four small high covered north 1st-floor windows,
east five upper windows, coal chute/two delivery doors/large service
door north end east, south small brick chimney near SE corner, south
upper doorway (former fire escape) western half, NW corner display
enclosed with one small window (photo: light-trim wrap, signs
LONESOME DOVE/DONNA'S PLACE in covered transom/sign band, 4 upper west
windows -- 'two-bay' = storefronts).
Footprint OSM w1304308036 15.6x30.6m matches 50x100ft; provisional/low
join in manifest but dimensions+corner corroborate. No Overture height.
Local frame u across west front (N+), v depth east. No generator, no
photo textures, sign band unlettered.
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
 {'gersId':'61683b5f-f52b-4d80-9326-d61551daa5a6','version':1,
  'outline':[[-114.0929585,46.5111816],[-114.0929961,46.511043],[-114.0927298,46.5110088],[-114.0926036,46.5109926],[-114.092566,46.5111312],[-114.0929585,46.5111816]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000744", "61683b5f-f52b-4d80-9326-d61551daa5a6"
PARAPET = 7.9
W2, LEN = 7.8, 30.6
CW = (-15.04, 2.79)            # west front centre (pts0-pts1)
AW = (-0.185, 0.983)           # across front, north
LN = (0.985, 0.174)            # depth, east

def L(u, v):
    return [CW[0] + AW[0]*u + LN[0]*v, CW[1] + AW[1]*u + LN[1]*v]

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    sides = [((-W2, 0), (W2, 0)), ((W2, 0), (W2, LEN)),
             ((W2, LEN), (-W2, LEN)), ((-W2, LEN), (-W2, 0))]
    for (u0, v0), (u1, v1) in sides:
        a, bb = L(u0, v0), L(u1, v1)
        B.wall(a, bb, PARAPET, "wall", 0, 0)
        B.strip(a, bb, 6.72, 7.02, "trim", 0.14)      # decorative cornice
        B.strip(a, bb, PARAPET-0.22, PARAPET, "trim", 0.10)  # parapet cap
        B.strip(a, bb, 7.02, 7.16, "trim", 0.12)
        B.strip(a, bb, 3.95, 4.12, "trim", 0.08)      # floor band / I-beam line
    # sloping roof behind parapet (down to east, north cornice level)
    B.roof_quad("roof", (L(-W2+0.3, 0.3), 7.2), (L(W2-0.3, 0.3), 7.2),
                (L(W2-0.3, LEN-0.3), 6.7), (L(-W2+0.3, LEN-0.3), 6.7))
    west = (L(-W2, 0), L(-W2, LEN))  # placeholder replaced below
    west = (L(-W2, 0), L(W2, 0))
    def wu(u): return (u + W2) / (2 * W2)
    # ---- west storefronts: sign band, glazing, recessed entries ----
    for uc in (-3.9, 3.9):  # two sign panels (unlettered)
        B.rect(west[0], west[1], wu(uc), 6.9, 3.18, 4.02, mat="trim", trim=False, mullions=0)
        B.rect(west[0], west[1], wu(uc), 6.9, 3.18, 3.30, mat="accent", trim=False, mullions=0)
        B.rect(west[0], west[1], wu(uc), 6.9, 3.90, 4.02, mat="accent", trim=False, mullions=0)
    for uc in (-3.9, 3.9):  # two storefronts
        B.rect(west[0], west[1], wu(uc), 6.9, 0.55, 3.12, mullions=4)
        B.rect(west[0], west[1], wu(uc), 6.9, 0.08, 0.52, mat="roof", trim=False, mullions=0)
        B.door(west[0], west[1], wu(uc), w=1.25, h0=0.08, h1=2.75, double=True, transom=False)
    B.door(west[0], west[1], 0.5, w=0.95, h0=0.08, h1=2.6, transom=False)  # stair door
    for u in (-7.35, 0, 7.35):  # storefront piers
        B.rect(west[0], west[1], wu(u), 0.85, 0, 3.95, mat="trim", trim=False, mullions=0)
    # upper west: 4 windows (photo), 6-over-1
    for u in (-5.4, -1.9, 1.9, 5.4):
        B.rect(west[0], west[1], wu(u), 1.05, 4.85, 6.55, mullions=2)
    # ---- north elevation: 8 upper, 4 small high covered, freight door ----
    north = (L(W2, 0), L(W2, LEN))
    for i in range(8):
        v = 3.4 + i * 3.55
        B.rect(north[0], north[1], v/LEN, 1.05, 4.85, 6.55, mullions=2)
    for v in (8.5, 14.5, 20.5, 26.0):
        B.rect(north[0], north[1], v/LEN, 0.95, 2.35, 3.25, mat="roof", mullions=0)
    B.door(north[0], north[1], 28.3/LEN, w=1.9, h0=0.1, h1=2.9, double=True, transom=True)
    # NW corner enclosed display wrap (light trim, small window)
    B.rect(north[0], north[1], 1.15/LEN, 2.1, 0.5, 3.12, mat="trim", trim=False, mullions=0)
    B.rect(north[0], north[1], 1.15/LEN, 0.85, 1.35, 2.45, mullions=0)
    bp = L(W2+0.15, 0.55)
    g.box("accent", [bp[0], 5.6, -bp[1]], [0.18, 3.4, 0.95],
          yaw=math.atan2(-LN[1], LN[0]))
    # ---- east: 5 upper, service doors + coal chute north end ----
    east = (L(W2, LEN), L(-W2, LEN))
    for i in range(5):
        u = 5.2 - i * 2.6
        B.rect(east[0], east[1], (W2-u)/(2*W2), 1.05, 4.85, 6.55, mullions=2)
    B.door(east[0], east[1], 0.12, w=1.7, h0=0.1, h1=2.7, double=True, transom=False)
    B.door(east[0], east[1], 0.30, w=0.95, h0=0.1, h1=2.4, transom=False)
    B.rect(east[0], east[1], 0.42, 0.7, 0.25, 1.05, mat="roof", mullions=0)  # coal chute
    # ---- south: upper fire-escape door west half, sparse windows ----
    south = (L(-W2, LEN), L(-W2, 0))
    B.door(south[0], south[1], 24.5/LEN, w=0.95, h0=4.15, h1=6.35, transom=False)
    for v in (6.0, 12.0, 18.0):
        B.rect(south[0], south[1], v/LEN, 1.05, 4.85, 6.55, mullions=2)
    B.door(south[0], south[1], 15.0/LEN, w=1.0, h0=0.1, h1=2.5, transom=False)
    # small brick chimney near SE corner (south face, east end)
    p = L(-W2+0.55, LEN-1.4)
    g.box("accent", [p[0], 7.6, -p[1]], [0.72, 2.4, 0.72])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Gleason Building", GERS, B,
        [0.62, 0.60, 0.56, 1], [0.30, 0.29, 0.28, 1], [0.16, 0.19, 0.22, 1],
        PARAPET, 8.8,
        "Manual bespoke from S7+Photo p.1: 2-story cast concrete block "
        "50x100ft, parapet 7.9m/cornice, sloping roof behind, west two "
        "storefronts recessed entries sign band (unlettered) 4 upper "
        "windows, north 8 upper/4 covered/freight door/NW display wrap, "
        "east 5 upper/service doors, south chimney 8.8m. Height inferred "
        "photo proportions (no Overture height). No generator, no photo "
        "textures.",
        texture="ashlar")
