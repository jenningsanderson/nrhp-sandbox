#!/usr/bin/env python3
"""MANUAL bespoke: Gallatin County Jail (83001064), Bozeman, 1911, Fred F. Willson.
Read nomination S7 + Photos PDF p.1 exterior (front looking north; pp.3,5,7
interiors: Pauly cells, cellblock, gallows; captions pp.2,4,6,8).
Evidence: red brick L-shaped; front section 50'0" wide x 36'2" deep, two
stories, flat roof slight pitch north; rear section extends north 37'2" wide
x 76'1" deep, lofty one story, low-pitched gable roof, male cells; east wall
of both portions continuous. South facade: brick battlemented parapet capped
with cast stone; one-story open entry porch off-center west, projecting,
battlemented parapet, large brick semicircular arch on each of three sides,
cast-stone blocks at springing. Wood double-hung 1/1 windows, cast-stone
sills/lintels, second-floor + rear windows barred in detention areas.
1961 one-story addition on northwest (living quarters) - not clearly visible
in photo, modeled as low plain block in NW notch, labeled inferred.
Footprint: Overture L polygon 15.3m wide x 35.6m deep matches text dims
(15.24m front width; 11.0+23.2=34.2m depth) well; notch west at front/rear
junction. East wall continuous in both text and footprint.
Heights: Overture ML 5.74m rejected - too low for 2 stories + parapet in
photo (front height/width ~0.55 x 15.2m). Parapet 8.0m, merlons 8.55m,
rear eave 5.0m / ridge 6.9m (lofty one story), by photo proportion, flagged.
Plan: x east, y north, footprint centroid origin. Front (south) y=-16.9,
east x=6.65, front west x=-8.45, rear west x=-5.45, rear north y=18.65,
front/rear junction y=-4.2 (footprint notch).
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
 {'gersId':'0450c0e1-d7c0-448c-9ee0-7b9dd719fada','version':2,
  'outline':[[-111.0423087,45.6795088],[-111.0421166,45.6795079],[-111.0421133,45.679829],[-111.0422696,45.6798298],[-111.0422718,45.6796224],[-111.0423099,45.6796242],[-111.0423087,45.6795088]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "83001064", "0450c0e1-d7c0-448c-9ee0-7b9dd719fada"
PARAPET, MERLON = 7.85, 8.6
REAR_EAVE, REAR_RIDGE = 4.8, 6.45
# plan bounds from footprint (see docstring)
FX0, FX1, FY0, FY1 = -8.45, 6.65, -16.9, -4.2      # front 2-story block
RX0, RX1, RY1 = -5.45, 6.65, 18.65                  # rear cell block (RY0=FY1)

def build():
    pts, b = footprint(GERS)
    B = Builder(pts); g = B.g
    # ---- front block walls ----
    front = ([FX0, FY0], [FX1, FY0]); east_f = ([FX1, FY0], [FX1, FY1])
    west_f = ([FX0, FY1], [FX0, FY0]); step = ([FX0, FY1], [RX0, FY1])
    for seg in (front, east_f, west_f, step):
        B.wall(seg[0], seg[1], PARAPET, "wall")
        B.strip(seg[0], seg[1], 0, 0.65, "trim", 0.07)        # stone foundation (photo)
        B.strip(seg[0], seg[1], 7.45, 7.72, "wall", 0.14)     # corbel band under parapet
        B.strip(seg[0], seg[1], 7.72, PARAPET, "wall", 0.07)  # parapet face
    # flat roof slab behind parapet
    g.quad("roof", P([FX0, FY0], 7.55), P([FX1, FY0], 7.55),
           P([FX1, FY1], 7.55), P([FX0, FY1], 7.55), u=5, v=4, normal=[0, 1, 0])
    # battlemented parapet: merlons with cast-stone caps, front + returns
    def merlons(seg, n):
        a, bb = seg
        for i in range(n):
            t = (i + 0.5) / n
            B.rect(a, bb, t, 0.98, PARAPET, MERLON, mat="wall", trim=False, mullions=0)
            B.rect(a, bb, t, 1.1, MERLON - 0.12, MERLON + 0.02, mat="trim", trim=False, mullions=0)
    merlons(front, 9); merlons(east_f, 7); merlons(west_f, 7)
    # raised corner blocks (photo: corner turret-like piers)
    for cx in (FX0 + 0.45, FX1 - 0.45):
        B.box("wall", cx - 0.45, cx + 0.45, FY0 - 0.08, FY0 + 0.8, PARAPET - 0.1, MERLON + 0.25)
        B.box("trim", cx - 0.55, cx + 0.55, FY0 - 0.16, FY0 + 0.88, MERLON + 0.13, MERLON + 0.28)
    # ---- entry porch: projecting, off-center west, arch on 3 sides ----
    PX0, PX1, PY0 = -4.9, -1.7, FY0 - 1.55   # porch front face south of facade
    PH = 4.35                                 # porch parapet
    porch_front = ([PX0, PY0], [PX1, PY0])
    porch_west = ([PX0, FY0], [PX0, PY0]); porch_east = ([PX1, PY0], [PX1, FY0])
    for seg in (porch_front, porch_west, porch_east):
        B.wall(seg[0], seg[1], PH, "wall")
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.06)
    B.box("roof", PX0, PX1, PY0, FY0, PH - 0.18, PH - 0.02)   # porch roof slab
    merlons(porch_front, 3)
    # big semicircular arches: dark open arch with brick surround on 3 sides
    B.arch(porch_front[0], porch_front[1], 0.5, 1.95, 0.12, 3.75, mat="accent", keystone=True)
    B.arch(porch_west[0], porch_west[1], 0.5, 1.05, 0.55, 3.35, mat="accent")
    B.arch(porch_east[0], porch_east[1], 0.5, 1.05, 0.55, 3.35, mat="accent")
    # door inside porch on main facade + steps
    B.door(front[0], front[1], (PX0 + PX1) / 2 and ((PX0 + PX1) / 2 - FX0) / (FX1 - FX0),
           w=1.15, h0=0.35, h1=2.75, transom=True)
    B.steps(porch_front[0], porch_front[1], 0.5, w=2.0, top=0.35, n=2)
    # small round sign above arch (photo oval plaque)
    B.disc(porch_front[0], porch_front[1], 0.5, 0.42, 4.02, "trim", 0.10, ring=True)
    # ---- front fenestration (photo p.1) ----
    def fx(x): return (x - FX0) / (FX1 - FX0)
    # ground: wide paired windows east of porch, one west under trees
    for x in (-6.9, 1.6, 4.7):
        B.rect(front[0], front[1], fx(x), 1.85, 1.15, 3.35, mullions=1)
    # upper: paired window over/left of porch (jailer's quarters, unbarred),
    # two narrow barred detention windows east
    B.rect(front[0], front[1], fx(-3.3), 1.9, 4.75, 6.75, mullions=1)
    B.rect(front[0], front[1], fx(-6.9), 1.5, 4.75, 6.75, mullions=1)
    for x in (1.6, 4.7):
        B.rect(front[0], front[1], fx(x), 0.95, 4.85, 6.95, mullions=0)
        for k in (-0.28, 0.0, 0.28):   # bars
            B.rect(front[0], front[1], fx(x + k), 0.06, 4.85, 6.75, mat="trim", trim=False, mullions=0)
    # ---- side walls of front block ----
    for seg, n in ((east_f, 4), (west_f, 4)):
        for i in range(n):
            t = (i + 0.5) / n
            B.rect(seg[0], seg[1], t, 1.15, 1.3, 3.1, mullions=0)
            B.rect(seg[0], seg[1], t, 0.95, 4.85, 6.8, mullions=0)
    # ---- rear cell block: lofty 1 story, low-pitched gable, ridge N-S ----
    rear_e = ([RX1, FY1], [RX1, RY1]); rear_w = ([RX0, RY1], [RX0, FY1])
    rear_n = ([RX1, RY1], [RX0, RY1])
    for seg in (rear_e, rear_w, rear_n):
        B.wall(seg[0], seg[1], REAR_EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.6, "trim", 0.07)
        B.strip(seg[0], seg[1], REAR_EAVE - 0.35, REAR_EAVE, "wall", 0.12)
    B.gable(RX0, RX1, FY1, RY1, REAR_EAVE, REAR_RIDGE, axis="y", mat="roof", over=0.28, gable_mat="wall")
    # barred tall cell windows along both long sides
    for seg in (rear_e, rear_w):
        for i in range(7):
            t = (i + 0.5) / 7
            B.rect(seg[0], seg[1], t, 1.0, 1.7, 4.15, mullions=0)
            for k in (-0.3, 0.0, 0.3):
                tt = t + k / 22.85
                B.rect(seg[0], seg[1], tt, 0.055, 1.7, 4.15, mat="trim", trim=False, mullions=0)
    for x in (-2.5, 0.6, 3.7):   # north gable end windows
        B.rect(rear_n[0], rear_n[1], (RX1 - x) / (RX1 - RX0), 1.0, 1.7, 4.0, mullions=0)
    B.disc(rear_n[0], rear_n[1], 0.5, 0.7, 5.85, "accent", 0.08, ring=True)  # gable vent
    # ---- 1961 NW addition (inferred plain low block in notch, west of rear) ----
    AX0, AX1, AY0, AY1, AH = -8.45, RX0 - 0.05, -4.2, 3.6, 3.4
    for seg in (([AX0, AY0], [AX1, AY0]), ([AX0, AY1], [AX0, AY0]), ([AX1, AY1], [AX0, AY1])):
        B.wall(seg[0], seg[1], AH, "wall")
    B.box("roof", AX0, AX1, AY0, AY1, AH - 0.12, AH + 0.05)
    B.rect([AX0, AY1], [AX0, AY0], 0.35, 1.4, 1.1, 2.5, mullions=1)
    B.rect([AX0, AY1], [AX0, AY0], 0.75, 1.4, 1.1, 2.5, mullions=1)
    # chimney on rear roof
    B.chimney(2.2, 10.0, REAR_RIDGE - 0.6, REAR_RIDGE + 1.15, w=0.75)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Gallatin County Jail", GERS, B,
        [0.58, 0.33, 0.25, 1], [0.34, 0.32, 0.30, 1], [0.15, 0.18, 0.22, 1],
        PARAPET, MERLON + 0.28,
        "Manual bespoke from S7+Photos p.1 viewed (interiors pp.3,5,7). Red brick L: 2-story front 15.2m wide flat roof behind battlemented parapet w/ cast-stone caps, projecting arched entry porch off-center west, lofty 1-story rear cell block low gable ridge N-S, barred detention windows, cast-stone sills/lintels. Footprint L fits text dims. Parapet 7.85m/merlons 8.88m by photo proportion; Overture ML 5.74m rejected as too low (flagged). 1961 NW addition inferred plain block. No generator, no photo textures.",
        texture="brick")
