#!/usr/bin/env python3
"""MANUAL bespoke: John Lagerquist House (88001284), 701 N. Fourth St,
Hamilton, c.1907. Read nomination text + Photos p.1 (view west: east front
+ south side), caption p.2. Evidence: 1.5-story wood frame, random ashlar
foundation, broad water table, full-width hip-roof front porch on wood Doric
columns with lattice infill under porch, four wide risers, narrow clapboard
3in exposure + vertical corner trim, frieze band, bracket detail in gable
peak and gable bays (photo: fan/sunburst screen), rectilinear plan with
shallow projecting square bays S and N, narrow 1/1 windows with cornice
molding, cottage window + transom flanked by narrow double-hung in
projecting bays, triple double-hung in main gable, half-lite front door,
screened back porch hip roof + bay to back, asphalt shingles metal cap/ball,
corbeled brick chimneys back roof + north of main bay, contributing barn
(not modelled). Footprint 19x13.3m is merged/complex incl. west block
(probably barn); house sculpted in east portion, west block left empty -
flagged. Heights eave 4.7m ridge 8.6m (manifest 4.95/9.01 close).
Plan coords approx axis-aligned x=E, y=N from footprint.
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
 {'gersId':'d37a8318-0d57-42f0-8b7a-a5dcd0ec4ddf','version':2,
  'outline':[[-114.1613685,46.2533478],[-114.1614707,46.2533412],[-114.161459,46.2532541],[-114.1614307,46.2532559],[-114.161427,46.2532279],[-114.1612874,46.2532368],[-114.1612886,46.2532461],[-114.1612233,46.2532503],[-114.1612328,46.2533217],[-114.1612945,46.2533177],[-114.1612963,46.2533308],[-114.1613656,46.2533264],[-114.1613685,46.2533478]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "88001284", "d37a8318-0d57-42f0-8b7a-a5dcd0ec4ddf"
EAVE, TOTAL = 4.7, 8.6
# house block: front wall x=8.0, rear x=-3.2, sides y=-4.6..3.9; porch x 8..10
HX0, HX1, HY0, HY1 = -3.2, 8.0, -4.6, 3.9

def gable_x(B, x0, x1, y0, y1, eave, top, over=0.35):
    g = B.g; ry = (y0+y1)/2
    g.quad("roof", P([x0-over,y0-over],eave), P([x1+over,y0-over],eave),
           P([x1+over,ry],top), P([x0-over,ry],top), u=4, v=2)
    g.quad("roof", P([x1+over,y1+over],eave), P([x0-over,y1+over],eave),
           P([x0-over,ry],top), P([x1+over,ry],top), u=4, v=2)
    for x in (x0, x1):
        g.triangle("wall", P([x,y0],eave), P([x,y1],eave), P([x,ry],top))

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def block(x0, x1, y0, y1, h, foundation=True):
        for seg in [([x0,y0],[x1,y0]), ([x1,y0],[x1,y1]), ([x1,y1],[x0,y1]), ([x0,y1],[x0,y0])]:
            B.wall(seg[0], seg[1], h, "wall", 0, 0)
            if foundation:
                B.strip(seg[0], seg[1], 0, 0.72, "trim", 0.09)   # ashlar foundation
                B.strip(seg[0], seg[1], 0.72, 0.92, "trim", 0.13) # water table
            B.strip(seg[0], seg[1], h-0.34, h, "trim", 0.12)      # frieze band
    block(HX0, HX1, HY0, HY1, EAVE)
    gable_x(B, HX0, HX1, HY0, HY1, EAVE, TOTAL)
    # projecting square bays S (cross gable, photo) and N
    block(0.6, 4.6, -5.85, HY0+0.1, EAVE)
    # cross-gable roof ridge N-S over south bay
    g.quad("roof", P([4.95,-6.2],EAVE), P([4.95,-1.2],EAVE), P([2.6,-1.2],7.75), P([2.6,-6.2],7.75), u=3, v=2)
    g.quad("roof", P([0.25,-1.2],EAVE), P([0.25,-6.2],EAVE), P([2.6,-6.2],7.75), P([2.6,-1.2],7.75), u=3, v=2)
    g.triangle("wall", P([0.6,-5.85],EAVE), P([4.6,-5.85],EAVE), P([2.6,-5.85],7.75))
    block(1.2, 4.8, HY1-0.1, 5.05, EAVE)
    g.quad("roof", P([5.15,1.6],EAVE), P([5.15,5.4],EAVE), P([3.0,5.4],7.5), P([3.0,1.6],7.5), u=2, v=2)
    g.quad("roof", P([0.85,5.4],EAVE), P([0.85,1.6],EAVE), P([3.0,1.6],7.5), P([3.0,5.4],7.5), u=2, v=2)
    g.triangle("wall", P([4.8,5.05],EAVE), P([1.2,5.05],EAVE), P([3.0,5.05],7.5))
    # east front: triple upper window, fan screen, door S, cottage window N
    front = ([HX1,HY0],[HX1,HY1]); L = HY1-HY0
    def ft(y): return (y-HY0)/L
    for y in (-1.25, -0.35, 0.55):
        B.rect(front[0], front[1], ft(y), 0.78, 4.95, 6.55, mullions=0)
    B.disc(front[0], front[1], ft(-0.35), 1.15, 7.55, mat="trim", ring=True, seg=18)
    B.disc(front[0], front[1], ft(-0.35), 0.55, 7.55, mat="accent", off=0.11, seg=18)
    B.door(front[0], front[1], ft(-2.5), w=1.05, h0=0.92, h1=3.15, transom=False)
    B.rect(front[0], front[1], ft(1.7), 1.5, 1.5, 3.0, mullions=1)
    B.rect(front[0], front[1], ft(1.7), 1.5, 3.06, 3.4, mat="trim", trim=False, mullions=2)
    B.rect(front[0], front[1], ft(-3.9), 0.8, 1.6, 3.1, mullions=0)
    # full-width hip porch east, Doric columns, lattice skirt, steps S end
    pe, pt = 3.6, 4.45
    g.quad("roof", P([10.25,HY0-0.25],pe), P([10.25,HY1+0.25],pe),
           P([9.0,HY1-1.15],pt), P([9.0,HY0+1.15],pt), u=3, v=1)
    g.quad("roof", P([7.9,HY1+0.2],pe+0.3), P([10.25,HY1+0.25],pe), P([9.0,HY1-1.15],pt), P([7.9,HY1-1.15],pt), u=1, v=1)
    g.quad("roof", P([10.25,HY0-0.25],pe), P([7.9,HY0-0.2],pe+0.3), P([7.9,HY0+1.15],pt), P([9.0,HY0+1.15],pt), u=1, v=1)
    for y in (-4.15, -1.4, 1.35, 3.5):
        B.column(9.85, y, 0.92, pe, r=0.15)
    for seg in [([10.0,HY0],[10.0,HY1]), ([10.0,HY1],[HX1,HY1]), ([HX1,HY0],[10.0,HY0])]:
        B.strip(seg[0], seg[1], 0.12, 0.92, "trim", 0.02)  # lattice skirt band
        n, LL = B.outward(seg[0], seg[1])
        for i in range(int(LL/0.3)):
            B.rect(seg[0], seg[1], (i+0.5)/int(LL/0.3), 0.08, 0.2, 0.85, mat="accent", trim=False, mullions=0)
    B.steps([10.0,HY0],[10.0,HY1], ft(-2.5), w=1.9, top=0.92, n=4)
    # south bay cottage window + transom + flankers, upper pair in cross gable
    sbay = ([0.6,-5.85],[4.6,-5.85])
    B.rect(sbay[0], sbay[1], 0.5, 1.45, 1.45, 2.9, mullions=1)
    B.rect(sbay[0], sbay[1], 0.5, 1.45, 2.96, 3.3, mat="trim", trim=False, mullions=2)
    for t in (0.14, 0.86):
        B.rect(sbay[0], sbay[1], t, 0.62, 1.55, 3.05, mullions=0)
    for t in (0.38, 0.62):
        B.rect(sbay[0], sbay[1], t, 0.72, 5.0, 6.45, mullions=0)
    B.disc(sbay[0], sbay[1], 0.5, 0.85, 7.05, mat="trim", ring=True, seg=14)
    nbay = ([4.8,5.05],[1.2,5.05])
    B.rect(nbay[0], nbay[1], 0.5, 1.35, 1.45, 2.9, mullions=1)
    for t in (0.16, 0.84):
        B.rect(nbay[0], nbay[1], t, 0.6, 1.55, 3.05, mullions=0)
    for t in (0.4, 0.6):
        B.rect(nbay[0], nbay[1], t, 0.68, 5.0, 6.3, mullions=0)
    # side windows (narrow 1/1) south + north, rear
    south = ([HX1,HY0],[HX0,HY0]); north = ([HX0,HY1],[HX1,HY1])
    for x in (6.6, 5.6, -0.6, -2.2):
        B.rect(south[0], south[1], (HX1-x)/(HX1-HX0), 0.8, 1.6, 3.15, mullions=0)
    for x in (6.4, -0.4, -2.2):
        B.rect(north[0], north[1], (x-HX0)/(HX1-HX0), 0.8, 1.6, 3.15, mullions=0)
    for x in (6.2, -1.4):
        B.rect(north[0], north[1], (x-HX0)/(HX1-HX0), 0.75, 3.55, 4.45, mullions=0)
    # screened back porch west + rear bay/door
    block(-5.1, HX0+0.1, -3.4, 2.6, 3.1)
    g.quad("roof", P([-5.45,-3.75],3.35), P([-5.45,2.95],3.35),
           P([-4.1,1.9],4.05), P([-4.1,-2.7],4.05), u=2, v=1)
    g.quad("roof", P([-3.1,2.95],3.6), P([-5.45,2.95],3.35), P([-4.1,1.9],4.05), P([-3.1,1.9],4.05), u=1, v=1)
    g.quad("roof", P([-5.45,-3.75],3.35), P([-3.1,-3.7],3.6), P([-3.1,-2.7],4.05), P([-4.1,-2.7],4.05), u=1, v=1)
    rear = ([-5.1,2.6],[-5.1,-3.4])
    B.door(rear[0], rear[1], 0.5, w=1.0, h0=0.72, h1=2.8, transom=False)
    for t in (0.18, 0.82):
        B.rect(rear[0], rear[1], t, 1.15, 1.35, 2.75, mullions=1)
    # corbeled brick chimneys: back roof + north of main bay; ridge ball finial
    for (x, y, h) in [(-1.9, -0.4, 9.0), (3.4, 3.3, 8.85)]:
        g.box("accent", [x, h/2+1.2, -y], [0.6, h-2.4, 0.6])
        g.box("accent", [x, h-0.32, -y], [0.92, 0.3, 0.92])
        g.box("trim", [x, h-0.08, -y], [0.84, 0.16, 0.84])
    g.cylinder("accent", [HX1+0.1, TOTAL-0.05, 0.35], 0.05, 0.55, segments=6)
    g.sphere("accent", [HX1+0.1, TOTAL+0.42, 0.35], 0.14, segments=10, rings=6)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Lagerquist, John, House", GERS, B,
        [0.84,0.81,0.74,1], [0.32,0.30,0.29,1], [0.46,0.30,0.23,1], EAVE, TOTAL,
        "Manual bespoke from nomination text + Photos p.1 viewed (view west). 1.5-story narrow-clapboard, east gable triple window + fan screen, full-width hip porch Doric columns lattice skirt, projecting S/N bays with cottage windows and cross gables, screened back porch, corbeled chimneys. Footprint merged west block left empty (flagged). No generator, no photo textures.",
        texture="clapboard")
