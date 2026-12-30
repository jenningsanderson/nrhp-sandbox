#!/usr/bin/env python3
"""MANUAL bespoke: Fromberg High School (92001788), 1939 + 1926 gym.
Read nomination text + Photos PDF pp.1,3,5,7 (captions 2,4,6,8): p.1 east
facade straight-on, p.3 entry detail, p.5 east+south elevations, p.7 1939
building + 1926 gym from north.
Evidence: two-story reinforced brick over basement, L-shaped classroom/
office wing south, rectangular auditorium wing north, long narrow west wing
tying to 1926 gymnasium (one story + basement, segmental-arch tall windows
N/S, garage door lower south), entry tower east projecting between wings,
massive concrete surround curved fluted corners + 'High School' fascia,
concrete steps between low rails, pair half-light doors, tower upper
eight-over-eight window + six-light transom extending to parapet, cast
concrete panel on tower parapet, built-up roof hemmed by tall flat parapet,
continuous concrete belt courses (water table, basement, parapet, first-
story sills), vertical window strips with spandrels, basement windows.
Heights by photo proportion (basement+2 stories+parapet): main parapet
10.2 m, tower 11.3 m, gym 6.9 m; Overture ML 6.66 m rejected (flagged).
FOOTPRINT: ML polygon zones used as massing (south-east front x=22, north-
east front x=17.9 set back 4.1 m, west gym block); tower placed at the
junction projecting to x=22.4 bridging the setback. Photo p.1 wings look
near-flush, so setback may be ML error (flagged). Plan x=east, y=north."""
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
 {'gersId':'ae5e708f-a91f-4122-99e9-386346de9d9e','version':4,
  'outline':[[-108.9119851,45.39326],[-108.9123364,45.3932607],[-108.9123372,45.3930714],[-108.9118476,45.3930704],[-108.9118477,45.3930402],[-108.9117526,45.3930401],[-108.9117521,45.3931729],[-108.9118057,45.393173],[-108.9118051,45.3933237],[-108.9119848,45.3933241],[-108.9119851,45.39326]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "92001788", "ae5e708f-a91f-4122-99e9-386346de9d9e"
MAIN, TOWER, GYM = 10.2, 11.3, 6.9

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def block(x0, x1, y0, y1, h, roof_h=None):
        faces = [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                 ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]
        for a, bb in faces:
            B.wall(a, bb, h, "wall", 0, 0)
        rh = roof_h if roof_h is not None else h - 0.45
        g.quad("roof", P([x0, y0], rh), P([x1, y0], rh), P([x1, y1], rh), P([x0, y1], rh),
               u=6, v=4, normal=[0, 1, 0])
        return faces  # S, E, N, W
    def belts(faces, hs=(1.55, 2.05, 4.35)):
        for a, bb in faces:
            B.strip(a, bb, 0, 1.5, "wall", 0.05)          # basement brick
            for h in hs:
                B.strip(a, bb, h, h+0.22, "trim", 0.09)   # concrete belt courses
            B.strip(a, bb, MAIN-0.75, MAIN-0.5, "trim", 0.09)
            B.strip(a, bb, MAIN-0.28, MAIN, "trim", 0.14)  # parapet cap
    # massing zones from footprint polygon
    se = block(8.0, 22.0, -14.7, -1.2, MAIN)        # south classroom wing (east front)
    ne = block(3.9, 17.9, 3.2, 16.7, MAIN)          # north auditorium wing
    mid = block(-6.0, 14.6, -11.3, 9.7, MAIN)       # central / west connecting wing
    gym = block(-23.7, -6.0, -11.2, 9.7, GYM)       # 1926 gymnasium, lower
    belts(se); belts(ne); belts(mid)
    for a, bb in gym:
        B.strip(a, bb, 0, 1.4, "wall", 0.05)
        B.strip(a, bb, GYM-0.55, GYM-0.32, "trim", 0.09)
        B.strip(a, bb, GYM-0.24, GYM, "trim", 0.13)
    # entry tower at junction, projecting east past both wings
    tw = block(16.8, 22.4, -1.6, 3.6, TOWER)
    for a, bb in tw:
        B.strip(a, bb, TOWER-0.8, TOWER-0.55, "trim", 0.09)
        B.strip(a, bb, TOWER-0.3, TOWER, "trim", 0.15)
    te = tw[1]  # east face, y -1.6..3.6, centre t=0.5
    # massive concrete entry surround with curved-corner suggestion (stepped)
    B.rect(te[0], te[1], 0.5, 4.3, 1.5, 5.6, mat="trim", trim=False, mullions=0)
    B.rect(te[0], te[1], 0.5, 3.0, 1.5, 4.75, mat="accent", trim=False, mullions=0)
    B.door(te[0], te[1], 0.5, w=2.0, h0=1.55, h1=4.15, double=True, transom=False)
    for dy in (-0.52, 0.52):  # light half-light door leaves (photo p.3)
        B.poly(te[0], te[1], 0.5+dy/5.2, 0.88, [(-.5,1.65),(.5,1.65),(.5,4.05),(-.5,4.05)], "trim", 0.13)
        B.poly(te[0], te[1], 0.5+dy/5.2, 0.62, [(-.5,3.05),(.5,3.05),(.5,3.9),(-.5,3.9)], "accent", 0.16)
    B.rect(te[0], te[1], 0.5, 3.4, 5.65, 6.15, mat="trim", trim=False, mullions=0)  # fascia panel
    B.steps(te[0], te[1], 0.5, w=3.4, top=1.55, n=6)
    for dy in (-2.05, 2.05):  # low concrete rails flanking steps
        g.box("trim", [23.6, 0.85, -(1.0+dy)], [2.6, 1.7, 0.55])
    # tower tall window to parapet + cast panel
    B.rect(te[0], te[1], 0.5, 1.65, 6.6, 10.55, mullions=2)
    B.rect(te[0], te[1], 0.5, 1.7, 10.62, 11.05, mat="trim", trim=False, mullions=0)
    # east facade south wing: 3 regular bays, paired windows, basement row
    se_e = se[1]
    for y in (-12.4, -8.6, -4.8):
        t = (y + 14.7) / 13.5
        B.rect(se_e[0], se_e[1], t, 2.3, 4.6, 7.1, mullions=1)
        B.rect(se_e[0], se_e[1], t, 2.3, 7.55, 9.55, mullions=1)
        B.rect(se_e[0], se_e[1], t, 2.0, 0.35, 1.35, mullions=1)
    # east facade north auditorium wing: 3 tall bays w/ spandrels + basement
    ne_e = ne[1]
    for y in (6.2, 10.0, 13.8):
        t = (y - 3.2) / 13.5
        B.rect(ne_e[0], ne_e[1], t, 2.0, 4.6, 9.55, mullions=1)
        B.rect(ne_e[0], ne_e[1], t, 2.0, 6.95, 7.5, mat="wall", trim=False, mullions=0)  # spandrel
        B.rect(ne_e[0], ne_e[1], t, 1.8, 0.35, 1.35, mullions=1)
    # south wall (photo p.5): vertical strips on classroom wing
    se_s = se[0]
    for x in (10.5, 14.0, 17.5, 20.5):
        t = (x - 8.0) / 14.0
        B.rect(se_s[0], se_s[1], t, 1.7, 4.6, 9.55, mullions=0)
        B.rect(se_s[0], se_s[1], t, 1.5, 0.35, 1.35, mullions=0)
    mid_s = mid[0]
    for x in (-3.0, 1.5, 6.0, 11.0):
        t = (x + 6.0) / 20.6
        B.rect(mid_s[0], mid_s[1], t, 1.7, 4.6, 7.1, mullions=0)
        B.rect(mid_s[0], mid_s[1], t, 1.7, 7.55, 9.55, mullions=0)
        B.rect(mid_s[0], mid_s[1], t, 1.4, 0.35, 1.35, mullions=0)
    # north wall auditorium + central
    ne_n = ne[2]
    for x in (6.5, 10.5, 14.5):
        t = 1 - (x - 3.9) / 14.0
        B.rect(ne_n[0], ne_n[1], t, 1.8, 4.6, 9.55, mullions=0)
        B.rect(ne_n[0], ne_n[1], t, 1.5, 0.35, 1.35, mullions=0)
    # gym: segmental-arch tall windows N/S, basement row, garage door S-west
    gym_s, gym_n = gym[0], gym[2]
    for x in (-21.0, -17.5, -14.0, -10.5):
        B.arch(gym_s[0], gym_s[1], (x+23.7)/17.7, 1.6, 2.2, 5.9)
        B.arch(gym_n[0], gym_n[1], 1-(x+23.7)/17.7, 1.6, 2.2, 5.9)
        B.rect(gym_s[0], gym_s[1], (x+23.7)/17.7, 1.3, 0.3, 1.25, mullions=0)
    B.rect(gym_s[0], gym_s[1], 0.16, 2.6, 0.05, 2.5, mat="accent", mullions=2)  # garage door
    # side entry south end of west wing (projecting brick surround)
    B.rect(mid_s[0], mid_s[1], 0.06, 2.2, 1.4, 4.6, mat="wall", trim=True, mullions=0)
    B.door(mid_s[0], mid_s[1], 0.06, w=1.7, h0=1.45, h1=3.9, double=True, transom=False)
    B.steps(mid_s[0], mid_s[1], 0.06, w=2.4, top=1.45, n=5)
    # west end + chimney stack (photo p.7 tall stack near gym)
    gym_w = gym[3]
    for y in (-6.0, 0.0, 6.0):
        B.arch(gym_w[0], gym_w[1], 1-(y+11.2)/20.9, 1.5, 2.2, 5.6)
    B.chimney(-4.0, 6.0, MAIN-0.5, MAIN+2.6, w=0.9, mat="wall")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Fromberg High School", GERS, B,
        [0.48, 0.26, 0.20, 1], [0.30, 0.29, 0.28, 1], [0.15, 0.18, 0.22, 1],
        MAIN, TOWER,
        "Manual bespoke from nomination text + Photos pp.1,3,5,7. Brick Art Deco school: "
        "south classroom wing, north auditorium wing, projecting east entry tower with massive "
        "concrete surround/steps/rails, tall tower window, concrete belt courses, flat parapet "
        "roofs, lower 1926 gym west with segmental-arch windows. Parapet 10.2m/tower 11.3m by "
        "photo proportion; Overture ML 6.66m rejected. ML footprint zones used; north wing "
        "setback vs near-flush photo flagged. No generator, no photo textures.",
        texture="brick")
