#!/usr/bin/env python3
"""MANUAL bespoke: Litening Gas (87001843), Bozeman, 424 E. Main, 1939.
Read S7/physical description + Photo p.1 (caption p.2: looking SW).
Evidence: 1-story Streamline/Moderne, squared-back oval-shaped plan,
symmetrical facade, central entrance, metal multi-paned curved windows
span central bulge, flanked by two multi-light overhanging-door service
bays, restrooms in corner curves, rear tapers back (wedge illusion of
free-standing facade), large wooden overhanging garage door centre rear,
metal porcelain panels + stucco over brick rear, concrete foundation,
flat roof parallel to street, dark stripe of three rounded projecting
moldings on parapet (removed by nomination), large sign originally.
Photo: cream porcelain facade, left service bay open dark, right bay
glazed, central curved glazing grid, raised central sign band w/
crenellated top (lettering NOT modeled), curved corner returns.
FOOTPRINT FLAG (MAJOR): Overture polygon 56.2x17.4m named 'Jacobs
Crossing' is a merged commercial block, not this station. Model =
evidence form ~19x9m placed at polygon centre, facade north to E. Main;
exact siting within merged polygon unverified. Height parapet 4.3m,
sign band 5.3m; Overture ML 10.43m rejected for 1-story station."""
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
 {'gersId':'5cdd6936-6fb5-484a-be35-76ffee441fd8','version':2,
  'outline':[[-111.0311429,45.6790766],[-111.0307676,45.6790755],[-111.0307674,45.6791065],[-111.0307444,45.6791064],[-111.0307438,45.6792082],[-111.0307669,45.6792083],[-111.0307668,45.6792306],[-111.0314427,45.6792327],[-111.0314429,45.6791948],[-111.0314662,45.6791948],[-111.0314667,45.6791163],[-111.0314405,45.6791162],[-111.0314407,45.679079],[-111.0313305,45.6790787],[-111.0313304,45.6790941],[-111.0313016,45.679094],[-111.0313016,45.6791076],[-111.0311428,45.6791071],[-111.0311429,45.6790766]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001843", "5cdd6936-6fb5-484a-be35-76ffee441fd8"
PARAPET, TOP = 4.3, 5.3
# plan polygon (x east, y north): oval bulge front (north), tapered rear
PLAN = [(-9.5, 0.5), (-9.3, 2.6), (-8.2, 4.0), (-5.5, 4.7), (-2.8, 5.15),
        (0, 5.35), (2.8, 5.15), (5.5, 4.7), (8.2, 4.0), (9.3, 2.6),
        (9.5, 0.5), (7.8, -3.8), (-7.8, -3.8)]
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = (0, 0.5)  # outward reference = station centre, not merged polygon
    n = len(PLAN)
    for i in range(n):
        a, bb = PLAN[i], PLAN[(i+1) % n]
        B.wall(list(a), list(bb), PARAPET, "wall", 0, 0)
        B.strip(list(a), list(bb), 0, 0.35, "trim", 0.05)          # concrete foundation
        B.strip(list(a), list(bb), 3.95, PARAPET, "trim", 0.09)    # parapet cap
        # three rounded projecting moldings (dark stripe, restored as geometry)
        for h in (3.45, 3.62, 3.79):
            B.strip(list(a), list(bb), h, h+0.09, "accent", 0.07)
    # flat roof slab
    for i in range(1, n-1):
        g.triangle("roof", P(list(PLAN[0]), PARAPET-0.12), P(list(PLAN[i]), PARAPET-0.12),
                   P(list(PLAN[i+1]), PARAPET-0.12), normal=[0, 1, 0])
    # porcelain panel seams on front segments
    for i in range(10):
        a, bb = PLAN[i], PLAN[i+1]
        for t in (0.33, 0.66):
            B.rect(list(a), list(bb), t, 0.05, 0.4, 3.4, mat="trim", trim=False, mullions=0)
    # central curved glazing: segments 3-6, multi-pane grid
    for i in (3, 4, 5, 6):
        a, bb = list(PLAN[i]), list(PLAN[i+1])
        if i in (4, 5):  # centre pair flanks entrance
            B.rect(a, bb, 0.5, 2.35, 0.75, 3.35, mullions=2)
        else:
            B.rect(a, bb, 0.5, 2.3, 0.75, 3.35, mullions=2)
        for h in (2.05,):
            B.strip(a, bb, h, h+0.07, "trim", 0.10)
    # central entrance on bulge apex segment pair: door at apex point
    B.door([-0.85, 5.32], [0.85, 5.32], 0.5, w=1.25, h0=0.1, h1=2.75, double=False, transom=True)
    B.steps([-0.85, 5.32], [0.85, 5.32], 0.5, w=1.8, top=0.18, n=1)
    # service bays: west open dark (photo left), east multi-light door
    B.rect(list(PLAN[1]), list(PLAN[2]), 0.55, 2.5, 0.08, 3.15, mat="accent", trim=True, mullions=0)
    B.rect(list(PLAN[7]), list(PLAN[8]), 0.45, 2.5, 0.08, 3.15, mat="accent", trim=True, mullions=3)
    for h in (1.05, 2.05):
        B.strip(list(PLAN[7]), list(PLAN[8]), h, h+0.08, "trim", 0.10)
    # corner-curve restroom windows (small, high)
    B.rect(list(PLAN[2]), list(PLAN[3]), 0.35, 0.85, 2.0, 3.0, mullions=1)
    B.rect(list(PLAN[6]), list(PLAN[7]), 0.65, 0.85, 2.0, 3.0, mullions=1)
    # side windows on returns
    B.rect(list(PLAN[0]), list(PLAN[1]), 0.5, 1.1, 1.3, 2.9, mullions=1)
    B.rect(list(PLAN[9]), list(PLAN[10]), 0.5, 1.1, 1.3, 2.9, mullions=1)
    # raised central sign band (no lettering), crenellated top (photo)
    g.box("wall", [0, (PARAPET+TOP)/2, -4.55], [7.6, TOP-PARAPET, 0.55])
    B.rect([-3.8, 4.86], [3.8, 4.86], 0.5, 7.2, 4.5, 5.05, mat="trim", trim=False, mullions=0)
    B.strip([-3.8, 4.86], [3.8, 4.86], 5.05, 5.18, "accent", 0.06)
    B.strip([-3.8, 4.86], [3.8, 4.86], 4.38, 4.5, "accent", 0.06)
    for i in range(11):
        g.box("wall", [-3.5+i*0.7, TOP+0.14, -4.55], [0.38, 0.28, 0.5])
    # rear: stucco taper walls, large wooden overhanging garage door centre
    rear = [list(PLAN[11]), list(PLAN[12])]
    B.rect(rear[0], rear[1], 0.5, 3.6, 0.08, 3.2, mat="accent", trim=True, mullions=3)
    for h in (0.85, 1.65, 2.45):
        B.strip(rear[0], rear[1], h, h+0.09, "trim", 0.10)
    for t in (0.16, 0.84):
        B.rect(rear[0], rear[1], t, 0.95, 1.6, 2.8, mullions=1)
    # small roof vent
    g.cylinder("trim", [4.5, PARAPET-0.1, 1.5], 0.18, 0.55, segments=10)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Litening Gas", GERS, B,
      [0.88, 0.85, 0.78, 1], [0.45, 0.44, 0.42, 1], [0.14, 0.18, 0.22, 1], PARAPET, TOP,
      "Manual bespoke from physical description+Photo p.1 viewed. 1-story Moderne squared-back oval plan, curved central multi-pane glazing, central entrance, flanking service bays, porcelain panels, parapet moldings, raised sign band no lettering, tapered stucco rear w/ garage door. Footprint is merged 56m Jacobs Crossing block (major flag); evidence form ~19x9m at centre, facade north. Parapet 4.3/sign 5.3; ML 10.43 rejected. No generator, no photo textures.",
      texture="ashlar")
