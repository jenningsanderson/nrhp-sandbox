#!/usr/bin/env python3
"""MANUAL bespoke: Yucca Theatre (93001447), 1931, Mission style, Hysham.
Read S7 + Photos pp.1 (south front),3 (east),5 (south+east),7 (north end),
9,11,13 (interior),15 (west entry addition),17 (north end),19.
Evidence: two-story brick, stuccoed exterior, rectangular plan, large
battered towers frame front (south) entrance; buttressed walls, vega ends,
stucco; entrance centred recessed between towers, French doors+transoms
beneath balcony with simple wooden rail; octagonal ticket window bay,
solid stucco below three glass panels, pediment with four vega ends;
poster frames in tower walls facing entry; second-story recessed panels
behind balcony (arcaded), tall narrow panels on towers above paired vegas;
towers terminate in square units crowned gently peaked polygonal domes;
curvilinear pedimented cornice between towers on curved knee braces;
east/west long stucco walls, projecting gable ends + two buttresses,
false parapets step down front/rear; tower-base multipaned windows,
4-over-4 sash second story rear of tower (west 1, east pair), later rear
windows; 1936-37 two-story rear (north) living addition, narrow lapped
siding; 1950 single-story additions wrap NE/NW corners, wider clapboard,
barely sloped hip, picture windows NW, casements NE, oversized red brick
chimney NW corner, patios/awnings north (awnings omitted, gap).
FOOTPRINT: OSM polygon fits well: front strip 14.3m wide (towers) at
south y=-17.1, hall 12.1m wide, west widening x=-8 north of y=4.9 (1950
wing), total depth 33.3m. Model follows it. Guest house at rear of lot
is outside footprint, not modeled.
Heights: hall parapet 7.2m, pediment 8.9m, tower 9.7m, domes 10.6m by
photo proportion vs 14.3m front; Overture ML 5.37m is hall-wall only,
manifest total 9.33 close. Eave reported 7.2, total 10.6 (flagged).
Plan x east, y north; front south.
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
 {'gersId':'0f74e25e-ce06-47cc-a149-9c89cb0ae45e','version':2,
  'outline':[[-107.2325532,46.2932996],[-107.2325505,46.2935686],[-107.2327391,46.2935695],[-107.2327401,46.2934668],[-107.2327066,46.2934666],[-107.2327083,46.2933012],[-107.23272,46.2933012],[-107.2327204,46.2932684],[-107.2325346,46.2932675],[-107.2325343,46.2932995],[-107.2325532,46.2932996]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "93001447", "0f74e25e-ce06-47cc-a149-9c89cb0ae45e"
PARAPET, TOWER = 7.2, 9.7
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    HX0, HX1, HY0, HY1 = -5.6, 6.5, -13.6, 9.5   # hall
    # hall walls
    B.wall([HX1, HY0], [HX1, HY1], PARAPET, "wall")          # east
    B.wall([HX0, HY1], [HX0, HY0], PARAPET, "wall")          # west
    B.wall([HX0, HY0], [HX1, HY0], 8.0, "wall")              # recess back wall
    # stepped false parapets east/west (higher at front, stepping down rear)
    for x, sgn in ((HX1, 1), (HX0, -1)):
        for i, (y0, y1, h) in enumerate([(-13.6, -6, 7.75), (-6, 2, 7.45), (2, 9.5, 7.15)]):
            B.box("wall", min(x, x+sgn*0.32), max(x, x+sgn*0.32), y0, y1, PARAPET-0.1, h)
        # buttresses midway + toward rear, with sloped caps
        for by in (-4.0, 4.5):
            B.box("wall", min(x, x+sgn*0.62), max(x, x+sgn*0.62), by-0.6, by+0.6, 0, 5.9)
            B.roof_quad("wall", ([x+sgn*0.62, by-0.6], 5.9), ([x+sgn*0.62, by+0.6], 5.9),
                        ([x, by+0.6], 6.7), ([x, by-0.6], 6.7))
        # vega ends row under parapet
        for i in range(9):
            vy = -11.5 + i*2.4
            B.box("trim", min(x, x+sgn*0.55), max(x, x+sgn*0.55), vy-0.09, vy+0.09, 6.55, 6.73)
        # projecting gablets along top
        for gy in (-8.0, 0.0, 7.0):
            g.triangle("wall", P([x+sgn*0.3, gy-1.1], 7.35), P([x+sgn*0.3, gy+1.1], 7.35),
                       P([x+sgn*0.3, gy], 8.05))
    # hall roof behind parapet: low gable ridge N-S
    B.roof_quad("roof", ([HX1-0.2, HY0], 7.0), ([HX1-0.2, HY1], 7.0),
                ([0.45, HY1], 7.75), ([0.45, HY0], 7.75))
    B.roof_quad("roof", ([HX0+0.2, HY1], 7.0), ([HX0+0.2, HY0], 7.0),
                ([0.45, HY0], 7.75), ([0.45, HY1], 7.75))
    # --- battered towers (frustums)
    def tower(cx):
        base = [(cx-1.95, -17.1), (cx+1.95, -17.1), (cx+1.95, -13.35), (cx-1.95, -13.35)]
        top = [(cx-1.45, -16.55), (cx+1.45, -16.55), (cx+1.45, -13.55), (cx-1.45, -13.55)]
        for i in range(4):
            a, bb = base[i], base[(i+1) % 4]; c, d = top[(i+1) % 4], top[i]
            g.quad("wall", P(a, 0), P(bb, 0), P(c, TOWER), P(d, TOWER), u=2, v=4)
        g.quad("wall", P(top[0], TOWER), P(top[1], TOWER), P(top[2], TOWER), P(top[3], TOWER),
               u=1, v=1, normal=[0, 1, 0])
        front = ([cx-1.7, -16.85], [cx+1.7, -16.85])
        # tall narrow inset panel + paired vegas below (photo p.1)
        B.rect(front[0], front[1], 0.5, 0.62, 4.1, 7.3, mat="accent", trim=False, mullions=0)
        for dx in (-0.45, 0.45):
            B.box("trim", cx+dx-0.09, cx+dx+0.09, -17.25, -16.7, 3.55, 3.73)
        # square units + polygonal domes (pair visible front, photo p.1)
        for dx in (-0.82, 0.82):
            B.box("wall", cx+dx-0.55, cx+dx+0.55, -16.75, -15.6, TOWER, TOWER+0.62)
            g.cylinder("wall", [cx+dx, TOWER+0.58, 16.18], 0.62, 0.55, segments=8, radius_top=0.14)
        # poster case on inner face + base window on outer side
        inner_x = cx + (1.95 if cx < 0 else -1.95)
        seg = ([inner_x, -16.4], [inner_x, -14.2])
        B.rect(seg[0], seg[1], 0.5, 1.15, 1.15, 2.75, mullions=0)
    tower(-4.55); tower(5.85)
    # --- recessed entry: balcony, balustrade, ticket booth, French doors
    B.box("trim", -2.6, 3.9, -15.85, HY0, 3.78, 3.98)        # balcony slab
    B.box("trim", -2.6, 3.9, -15.98, -15.76, 5.02, 5.18)     # rail
    for i in range(26):
        bx = -2.45 + i*0.25
        B.box("trim", bx-0.045, bx+0.045, -15.94, -15.79, 3.98, 5.04)
    back = ([HX0, HY0], [HX1, HY0])
    for dx in (-1.75, 3.05):                                  # French door pairs
        t = (dx-HX0)/(HX1-HX0)
        B.rect(back[0], back[1], t, 1.7, 0.12, 2.75, mullions=3)
        B.rect(back[0], back[1], t, 1.7, 2.85, 3.35, mullions=3)  # transom
    # octagonal ticket booth
    g.cylinder("wall", [0.65, 0, 14.75], 0.98, 1.05, segments=8)
    g.cylinder("accent", [0.65, 1.05, 14.75], 0.98, 1.05, segments=8)
    B.box("trim", -0.55, 1.85, -15.75, -13.8, 2.12, 2.42)    # pediment cap
    for dx in (-0.75, -0.25, 0.25, 0.75):
        B.box("trim", 0.65+dx-0.07, 0.65+dx+0.07, -16.05, -15.6, 1.92, 2.08)  # vegas
    # arcaded recessed panels behind balcony
    for i in range(5):
        px = -1.9 + i*1.28
        B.rect(back[0], back[1], (px-HX0)/(HX1-HX0), 0.92, 5.15, 7.55,
               mat="trim", trim=False, mullions=0)
    # curvilinear pedimented cornice between towers (front plane)
    seg = ([-2.6, -15.9], [3.9, -15.9])
    outline = [(-.5, 7.55), (-.5, 8.05), (-.34, 8.28), (-.16, 8.42), (0, 9.05),
               (.16, 8.42), (.34, 8.28), (.5, 8.05), (.5, 7.55)]
    B.poly(seg[0], seg[1], 0.5, 6.5, outline, "wall", 0.0)
    B.rect(seg[0], seg[1], 0.5, 1.15, 8.02, 8.42, mat="trim", trim=False, mullions=0)
    for sx in (-2.35, 3.65):                                  # knee braces
        g.quad("wall", P([sx, -15.9], 6.7), P([sx+0.28, -15.9], 6.7),
               P([sx+0.28, -15.9], 7.6), P([sx, -15.9], 7.6), u=1, v=1)
    # side windows: tower-base pair, 4/4 sash rear of tower, later rear windows
    east = ([HX1, HY0], [HX1, HY1]); west = ([HX0, HY1], [HX0, HY0])
    B.rect(east[0], east[1], 0.10, 1.5, 1.0, 2.3, mullions=2)
    B.rect(west[0], west[1], 0.90, 1.5, 1.0, 2.3, mullions=2)
    for t in (0.20, 0.27):
        B.rect(east[0], east[1], t, 0.85, 4.6, 6.2, mullions=1)
    B.rect(west[0], west[1], 0.80, 0.85, 4.6, 6.2, mullions=1)
    for t in (0.62, 0.78):
        B.rect(east[0], east[1], t, 1.0, 1.6, 3.0, mullions=1)
        B.rect(west[0], west[1], 1-t, 1.0, 1.6, 3.0, mullions=1)
    # --- rear living addition (1936-37, 2-story, lapped siding) + 1950 wings
    B.wall([HX1, HY1], [HX1, 16.2], 5.8, "wall")
    B.wall([HX0, 16.2], [HX0, HY1], 5.8, "wall")
    B.wall([HX1, 16.2], [HX0, 16.2], 5.8, "wall")            # north face
    B.gable(HX0, HX1, HY1, 16.2, 5.8, 7.45, axis="x", mat="roof", over=0.3, gable_mat="wall")
    north = ([HX1, 16.2], [HX0, 16.2])
    for t in (0.22, 0.5, 0.78):
        B.rect(north[0], north[1], t, 1.05, 3.9, 5.3, mullions=1)
    B.rect(north[0], north[1], 0.3, 1.5, 1.1, 2.6, mullions=1)
    B.door(north[0], north[1], 0.68, w=1.0, h0=0.1, h1=2.35, transom=False)
    # west 1950 wing (footprint widening) + picture windows + brick chimney
    B.wall([-8.0, 16.2], [-8.0, 4.9], 3.15, "wall")
    B.wall([-8.0, 4.9], [HX0, 4.9], 3.15, "wall")
    B.wall([HX0, 16.2], [-8.0, 16.2], 3.15, "wall")
    B.hip(-8.0, HX0, 4.9, 16.2, 3.15, 3.95, 1.0, mat="roof", over=0.25)
    wing = ([-8.0, 16.2], [-8.0, 4.9])
    for t in (0.25, 0.55, 0.82):
        B.rect(wing[0], wing[1], t, 1.7, 0.85, 2.55, mullions=2)
    B.box("accent", -8.35, -7.45, 15.2, 16.35, 0, 6.4)       # oversized brick chimney
    B.box("trim", -8.45, -7.35, 15.1, 16.45, 6.25, 6.45)
    # east rear casements on addition
    add_e = ([HX1, HY1], [HX1, 16.2])
    for t in (0.3, 0.65):
        B.rect(add_e[0], add_e[1], t, 1.25, 1.2, 2.7, mullions=3)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Yucca Theatre", GERS, B,
        [0.90, 0.85, 0.76, 1], [0.42, 0.39, 0.35, 1], [0.20, 0.24, 0.28, 1],
        PARAPET, 10.85,
        "Manual bespoke from S7 + Photos pp.1,3,5,7,15,17 viewed. Mission stucco theatre: battered front towers with domed square units and inset panels, recessed balcony entry, octagonal ticket booth, French doors, arcaded panels, curvilinear pediment, stepped parapets, buttresses, vega ends; 1936-37 rear living addition and 1950 west wing with brick chimney per footprint. Parapet 7.2m, domes 10.85m by photo proportion. No generator, no photo textures.",
        texture="stucco")
