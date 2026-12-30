#!/usr/bin/env python3
"""MANUAL bespoke: Regis Grocery (100010934), Red Lodge, built 1942.
NPS Text+Photos PDFs both 1,965-byte 'Unknown Asset' placeholders (listed
2024, not digitized). Evidence: Historic Montana text - 'Streamlined
Moderne', 'smooth stucco walls, sleek curved parapet, and original metal-
framed ribbon windows', neon REGIS GROCERY sign added 1950 above entrance;
corner photos viewed: pale-yellow stucco, curved SW corner with raised
curved parapet + dark sign panel (lettering omitted, blank panel), thin
canopy slab wrapping corner above ribbon windows, double entrance doors
at the curved corner, ribbon windows on west and south faces, vertical
CAFE sign on west face, plain east/south-east wall beyond ribbon.
FOOTPRINT: OSM rectangle 21.26x9.62m, long axis E-W; west short face to
Word Ave, south long face to side street, entrance at SW corner. Square
OSM corner vs actual curved corner: model curves corner (r=3.6m) inside
footprint, minor mismatch. Heights by photo: parapet 4.4m, curved sign
parapet 5.5m; manifest area-default 5.0/7.57m rejected (total too high).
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
 {'gersId':'ecc1b296-0e14-43bd-87f2-4ab618212902','version':1,
  'outline':[[-109.250072,45.181765],[-109.249801,45.181765],[-109.249801,45.181852],[-109.250072,45.181852],[-109.250072,45.181765]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100010934", "ecc1b296-0e14-43bd-87f2-4ab618212902"
PARAPET, TOTAL = 4.4, 5.5
X0, X1, Y0, Y1 = -10.63, 10.63, -4.81, 4.81
R = 3.6; CC = (X0+R, Y0+R)  # curved SW corner centre

def arc_pts(r, n=7):
    return [[CC[0]+r*math.cos(math.radians(180+90*i/n)),
             CC[1]+r*math.sin(math.radians(180+90*i/n))] for i in range(n+1)]

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    arc = arc_pts(R)
    plan = arc + [[X1,Y0],[X1,Y1],[X0,Y1]]  # CCW-ish plan polygon
    for i in range(len(plan)):
        a, bb = plan[i], plan[(i+1)%len(plan)]
        B.wall(a, bb, PARAPET, "wall")
        B.strip(a, bb, PARAPET-0.22, PARAPET, "trim", 0.07)   # parapet coping
        B.strip(a, bb, 0, 0.30, "trim", 0.05)                 # base
    # flat roof behind parapet (fan)
    cen = [0.5, 0.5]
    for i in range(len(plan)):
        g.triangle("roof", P(cen,PARAPET-0.25), P(plan[i],PARAPET-0.25),
                   P(plan[(i+1)%len(plan)],PARAPET-0.25), )
    # raised curved parapet + dark sign panel at SW corner
    for i in range(len(arc)-1):
        B.wall(arc[i], arc[i+1], TOTAL, "wall", PARAPET-0.1, 0)
        B.strip(arc[i], arc[i+1], 3.95, 5.15, "accent", 0.09)  # blank sign panel
        B.strip(arc[i], arc[i+1], TOTAL-0.18, TOTAL, "trim", 0.06)
    # canopy slab wrapping west + curved corner + south ribbon
    def canopy(a, bb):
        n, _ = B.outward(a, bb)
        a2 = [a[0]+n[0]*0.95, a[1]+n[1]*0.95]; b2 = [bb[0]+n[0]*0.95, bb[1]+n[1]*0.95]
        g.quad("trim", P(a,3.10), P(bb,3.10), P(b2,3.10), P(a2,3.10), normal=[0,1,0])
        B.strip(a2, b2, 2.90, 3.10, "accent", 0.0)
    canopy([X0, Y1-0.4], [X0, Y0+R])
    for i in range(len(arc)-1): canopy(arc[i], arc[i+1])
    canopy([X0+R, Y0], [3.2, Y0])
    # entrance double doors on diagonal arc segment
    mid = arc[3:5]
    B.door(mid[0], mid[1], 0.5, w=1.55, h0=0.06, h1=2.55, double=True, transom=False)
    B.steps(mid[0], mid[1], 0.5, w=2.2, top=0.18, n=1)
    # ribbon windows: west face and south face (photos)
    west = ([X0,Y0+R],[X0,Y1])
    B.rect(west[0], west[1], 0.52, 4.4, 1.0, 2.72, mullions=4)
    south = ([X0+R,Y0],[X1,Y0])
    B.rect(south[0], south[1], 0.30, 8.6, 1.0, 2.72, mullions=6)
    for x in (6.2, 8.8):  # small windows on plain SE wall
        B.rect(south[0], south[1], (x-(X0+R))/(X1-(X0+R)), 1.1, 1.5, 2.7, mullions=0)
    for hh in (3.42, 3.68):  # Streamline speed lines
        B.strip(south[0], [3.2,Y0], hh, hh+0.09, "trim", 0.06)
        B.strip(west[0], west[1], hh, hh+0.09, "trim", 0.06)
    # vertical CAFE sign strip on west face near corner (blank)
    B.rect(west[0], west[1], 0.10, 0.55, 1.1, 4.15, mat="accent", trim=False, mullions=0)
    # east + north elevations (inferred plain stucco, few openings)
    east = ([X1,Y0],[X1,Y1])
    for t in (0.35, 0.7):
        B.rect(east[0], east[1], t, 1.1, 1.5, 2.7, mullions=0)
    north = ([X1,Y1],[X0,Y1])
    for t in (0.25, 0.55):
        B.rect(north[0], north[1], t, 1.2, 1.5, 2.7, mullions=0)
    B.door(north[0], north[1], 0.82, w=1.05, h0=0.06, h1=2.5, transom=False)
    # roof vent
    g.box("trim", [5.5, PARAPET+0.05, -1.5], [0.6,0.7,0.6])
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Regis Grocery", GERS, B,
      [0.93,0.83,0.55,1], [0.45,0.45,0.43,1], [0.13,0.30,0.32,1], PARAPET, TOTAL,
      "Manual bespoke; NPS Text/Photos PDFs are 'Unknown Asset' placeholders (not digitized) - from Historic Montana text + corner photos viewed. 1942 Streamline Moderne corner grocery, pale-yellow stucco, curved SW corner w/ raised curved parapet 5.5m + blank sign panel (lettering omitted), canopy slab, metal ribbon windows west+south, corner double doors; parapet 4.4m by photo (manifest total 7.57m rejected). OSM rectangle square corner vs actual curve - modeled curved inside footprint. No generator, no photo textures.",
      texture="stucco")
