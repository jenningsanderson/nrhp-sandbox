#!/usr/bin/env python3
"""MANUAL bespoke: Adams Hotel (05001377), Lavina, Link & Haire, Colonial Revival.
Read S7 + Photos p.1 (view SW: north+east), p.3 (view NW: east front+south),
p.5 (view SE: north+west). Evidence: large two-story wood-frame, sandstone
foundation, trapezoid footprint (north wall at irregular angle parallel to
railroad, west wall 10ft longer than east), clapboard siding, shed roof with
parapet south/east/north, east+north parapets each pair of decorative towers
framing centred painted sign boards (north reads 'The Adams', east never
painted), lower square towers SE/NE/NW corners, decorative pent roof with
exposed brackets below parapet east+north, west parapet stepped; 1-over-1
double-hung windows, original trim; east full-length open porch (roof was
balcony floor, balustrade dismantled), flat porch roof on round columns
(replaced by telephone poles), central paired glazed doors+transom, north
wall 3 adjacent windows + 1 at edge, south door + 3 mirroring; second story
central door flanked pair+single each side, bracketed overhang above
entrance group; north formal: 12 upper + 12 ground openings (11 windows +
easternmost paired doors), bracketed overhang above central pair both
floors; west rear mixed doors/windows incl. triple fixed sash, sided-in
door; south 7 upper, ground 2 windows + sided-in door + small boarded.
FOOTPRINT: ML rectangle 24.6x18.1m used as-is (east front 17.8m, north
24.3m); trapezoid angle/west-longer not captured by ML polygon (flagged).
Porch projects east beyond footprint wall line.
Heights: porch roof 3.5, pent roof 6.7, parapet 7.55, sign towers 8.35 by
photo proportion; Overture ML 5.21m rejected (too low, 2 stories+parapet),
manifest total 9.09 too high. Eave 7.55, total 8.35 (flagged).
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
 {'gersId':'f12cb2ab-2e58-407d-a6ac-a12501f865ed','version':4,
  'outline':[[-108.9382154,46.2955291],[-108.9385318,46.2955325],[-108.9385354,46.295372],[-108.938219,46.2953686],[-108.9382154,46.2955291]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "05001377", "f12cb2ab-2e58-407d-a6ac-a12501f865ed"
PARAPET, TOTAL = 7.55, 8.35
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    NE, NW, SW, SE = pts[0], pts[1], pts[2], pts[3]
    east = (SE, NE); north = (NE, NW); west = (NW, SW); south = (SW, SE)
    for a, bb in (east, north, west, south):
        B.wall(a, bb, 7.05, "wall")
        B.strip(a, bb, 0, 0.5, "accent", 0.08)              # sandstone foundation
        B.strip(a, bb, 3.42, 3.58, "trim", 0.06)            # floor band
    # parapets: east/north/south straight, west stepped
    for a, bb in (east, north, south):
        B.strip(a, bb, 7.05, PARAPET, "wall", 0.10)
        B.strip(a, bb, PARAPET-0.12, PARAPET, "trim", 0.16)  # cap
    for i, h in enumerate((7.55, 7.3, 7.05)):
        a = [NW[0]+(SW[0]-NW[0])*i/3, NW[1]+(SW[1]-NW[1])*i/3]
        bb = [NW[0]+(SW[0]-NW[0])*(i+1)/3, NW[1]+(SW[1]-NW[1])*(i+1)/3]
        B.strip(a, bb, 7.0, h, "wall", 0.10)
    # shed roof behind parapet, sloping down westward
    g.quad("roof", P([SE[0]-0.4, SE[1]+0.4], 7.25), P([NE[0]-0.4, NE[1]-0.4], 7.25),
           P([NW[0]+0.4, NW[1]-0.4], 6.75), P([SW[0]+0.4, SW[1]+0.4], 6.75),
           u=6, v=4, normal=[0, 1, 0])
    # pent roof with brackets below parapet, east + north
    def pent(a, bb):
        n, L = B.outward(a, bb)
        lo = [[a[0]+n[0]*0.62, a[1]+n[1]*0.62], [bb[0]+n[0]*0.62, bb[1]+n[1]*0.62]]
        B.roof_quad("roof", (lo[0], 6.62), (lo[1], 6.62), (bb, 7.02), (a, 7.02))
        nb = int(L/1.9)
        for i in range(nb):
            t = (i+0.5)/nb
            B.rect(a, bb, t, 0.14, 6.18, 6.66, mat="trim", trim=False, mullions=0)
    pent(east[0], east[1]); pent(north[0], north[1])
    # sign towers + boards, corner towers
    def tower_on(a, bb, t, w=0.95, h=TOTAL):
        n, L = B.outward(a, bb)
        cx = a[0]+(bb[0]-a[0])*t+n[0]*0.22; cy = a[1]+(bb[1]-a[1])*t+n[1]*0.22
        yaw = math.atan2(-(bb[1]-a[1])/L, (bb[0]-a[0])/L)
        g.box("wall", [cx, (7.0+h)/2, -cy], [w, h-7.0, 0.55], yaw=yaw)
        g.box("trim", [cx, h-0.07, -cy], [w+0.22, 0.15, 0.72], yaw=yaw)
    for a, bb, painted in ((east[0], east[1], False), (north[0], north[1], True)):
        tower_on(a, bb, 0.40); tower_on(a, bb, 0.60)
        # sign board between towers; north painted (dark lettering band), east blank
        B.poly(a, bb, 0.5, 3.4, [(-.5,7.62),(.5,7.62),(.5,8.18),(-.5,8.18)], "trim", 0.20)
        if painted:
            B.poly(a, bb, 0.5, 2.5, [(-.5,7.82),(.5,7.82),(.5,8.02),(-.5,8.02)], "accent", 0.23)
    for a, bb, t in ((east[0], east[1], 0.015), (east[0], east[1], 0.985),
                     (north[0], north[1], 0.985)):
        tower_on(a, bb, t, w=0.85, h=8.05)
    # --- east porch: full length, round columns, flat roof (balcony floor)
    ex = SE[0] + 2.25
    B.box("trim", SE[0]-0.1, ex+0.15, SE[1]-0.2, NE[1]+0.2, 0.0, 0.28)   # platform
    B.box("roof", SE[0]-0.15, ex+0.3, SE[1]-0.35, NE[1]+0.35, 3.42, 3.62)  # porch roof
    B.box("trim", ex+0.05, ex+0.3, SE[1]-0.35, NE[1]+0.35, 3.18, 3.44)    # fascia
    for i in range(6):
        cy = SE[1] + (NE[1]-SE[1])*(i+0.5)/6
        g.cylinder("trim", [ex, 0.28, -cy], 0.13, 3.16, segments=12)
    B.steps(east[0], east[1], 0.5, w=2.6, top=0.28, n=2)
    # --- fenestration helpers
    def win(a, bb, t, h0=0.95, h1=2.95, w=0.95):
        B.rect(a, bb, t, w, h0, h1, mullions=0)
    def door(a, bb, t, w=1.7, h0=0.28, h1=2.75):
        B.poly(a, bb, t, w+0.2, [(-.5, h0-0.04), (.5, h0-0.04), (.5, h1+0.62), (-.5, h1+0.62)], "trim", 0.05)
        B.poly(a, bb, t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "accent", 0.075)
        if w > 1.3:
            B.rect(a, bb, t, 0.07, h0, h1, mat="trim", trim=False, mullions=0)
        B.rect(a, bb, t, w, h1+0.08, h1+0.52, mullions=2)   # transom
    def overhang(a, bb, t, w=4.6, h=6.28):
        n, L = B.outward(a, bb)
        cx = a[0]+(bb[0]-a[0])*t; cy = a[1]+(bb[1]-a[1])*t
        d = [(bb[0]-a[0])/L, (bb[1]-a[1])/L]
        p = [[cx+d[0]*s*w/2+n[0]*o, cy+d[1]*s*w/2+n[1]*o] for s, o in ((-1, 0.55), (1, 0.55), (1, 0), (-1, 0))]
        B.roof_quad("roof", (p[0], h-0.22), (p[1], h-0.22), (p[2], h), (p[3], h))
        for s in (-0.42, 0.42):
            B.rect(a, bb, t+s*w/L, 0.13, h-0.62, h-0.2, mat="trim", trim=False, mullions=0)
    # east ground: centre doors; north 3 adjacent + edge; south door + 3
    door(east[0], east[1], 0.5)
    for t in (0.635, 0.705, 0.775, 0.945):
        win(east[0], east[1], t)
    door(east[0], east[1], 0.375, w=1.05)
    for t in (0.055, 0.225, 0.295):
        win(east[0], east[1], t)
    # east upper: centre door, pair+single each side, bracketed overhang
    door(east[0], east[1], 0.5, w=1.0, h0=3.66, h1=5.95)
    for t in (0.13, 0.30, 0.375, 0.625, 0.70, 0.87):
        win(east[0], east[1], t, h0=4.15, h1=6.05)
    overhang(east[0], east[1], 0.5)
    # north: 12 upper, 12 ground (easternmost = paired doors, t small since NE->NW)
    for i in range(12):
        t = (i+0.5)/12
        win(north[0], north[1], t, h0=4.15, h1=6.05)
        if i == 0:
            door(north[0], north[1], t)
        else:
            win(north[0], north[1], t, h0=0.95, h1=2.95)
    overhang(north[0], north[1], 0.5, w=4.4, h=6.28)
    overhang(north[0], north[1], 0.5, w=4.4, h=3.3)
    # south: 7 upper; ground 2 windows, sided door, small boarded
    for i in range(7):
        win(south[0], south[1], (i+0.5)/7, h0=4.15, h1=6.05)
    win(south[0], south[1], 0.18); win(south[0], south[1], 0.38)
    B.rect(south[0], south[1], 0.62, 1.0, 0.28, 2.75, mat="wall", trim=True, mullions=0)
    B.rect(south[0], south[1], 0.85, 0.7, 1.5, 2.3, mat="accent", trim=False, mullions=0)
    # west rear: mixed openings per S7 list (approx. order)
    win(west[0], west[1], 0.12)
    door(west[0], west[1], 0.30, w=1.0)
    door(west[0], west[1], 0.48, w=1.0)
    for dt in (-0.045, 0, 0.045):
        win(west[0], west[1], 0.66+dt, w=0.62)
    win(west[0], west[1], 0.84)
    B.rect(west[0], west[1], 0.95, 1.0, 0.28, 2.75, mat="wall", trim=True, mullions=0)
    for t in (0.14, 0.82):
        win(west[0], west[1], t, h0=4.15, h1=6.05)
    door(west[0], west[1], 0.32, w=1.0, h0=3.66, h1=5.95)
    door(west[0], west[1], 0.66, w=1.0, h0=3.66, h1=5.95)
    for t in (0.45, 0.52):
        win(west[0], west[1], t, h0=4.15, h1=6.05)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Adams Hotel", GERS, B,
        [0.92, 0.90, 0.85, 1], [0.36, 0.34, 0.31, 1], [0.18, 0.21, 0.25, 1],
        PARAPET, TOTAL,
        "Manual bespoke from S7 + Photos pp.1,3,5 viewed. Two-story clapboard Colonial Revival hotel on ML footprint 24.6x18.1m (trapezoid angle not in ML polygon, flagged): parapet with paired sign towers east+north (north board painted, east blank), corner towers, bracketed pent roof, full-length east porch on round columns (balustrade dismantled, omitted), fenestration counts per S7 (north 12+12, south 7 upper, east porch/balcony doors). Parapet 7.55m, towers 8.35m by photo proportion; ML height rejected. No generator, no photo textures.",
        texture="clapboard")
