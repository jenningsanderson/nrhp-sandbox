#!/usr/bin/env python3
"""MANUAL bespoke: House at 805 W. Watson, Lewistown (92001767).
Read Section 7 + viewed Photos pp.1,3 (captions pp.2,4), cache-first.
Evidence: 1905 single-story coursed cut sandstone pyramid cottage,
rectangular except recessed corner providing covered entry at NE corner
of entry elevation, originally two entrances in the small porch (wood
floor, single turned wooden column supporting cantilevered porch roof
corner, low railing + steps in photos); narrow dimension parallels
street; hipped wood-shingle roof a complete rectangle projecting over
entry, modest overhang, narrow flat fascia, boxed soffit; pitched-face
coursed stone, smeared mortar with raised bead, stone walls painted,
single stone beam lintels/sills; large cottage window with stained-glass
transom on entry elevation; wood 1-over-1 double-hung windows equally
spaced; small historic wooden rear addition (four-light fixed window,
six-panel door, hipped porch roof, concrete foundation, pre-WWII siding).
Photos pp.1/3 handedness is inconsistent about which corner is recessed;
text (NE corner) followed and flagged.
FOOTPRINT FLAG: Overture/OSM rectangle 8.77 x 21.49 m rotated 45 deg
(front short edge NW, as 813 W. Watson) is far too long for this cottage
+ rear addition (neighbours 13.7-14.3 m deep); stone house sculpted
8.76 wide x 11.0 deep rooted at NW front, wood addition to 14.5 m total,
SE remainder (~7 m, likely merged rear structure/garage) not modeled.
Overture ML height 4.08 m sits between eave and ridge; eave 3.35 m,
hip ridge 6.10 m by photo proportion (cf. 813: 3.35/6.2)."""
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
 {'gersId':'da523c07-54db-43da-a393-87be92145093','version':2,
  'outline':[[-109.429835,47.060372],[-109.429753,47.060428],[-109.429954,47.060565],[-109.430036,47.060509],[-109.429835,47.060372]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "92001767", "da523c07-54db-43da-a393-87be92145093"
EAVE, RIDGE = 3.35, 6.10
# local: u NE across NW front, v SE front->rear; footprint u +-4.38, v +-10.74
U0, U1, V0, VM, VA = -4.38, 4.38, -10.74, 0.26, 3.76  # front, stone rear, addition rear
RU, RV = 1.55, -8.85   # recessed NE entry corner: recess u>RU, v<V0..RV

def rotate(B):
    s = math.sqrt(0.5)
    for bucket in B.g.materials.values():
        for key in ("positions", "normals"):
            a = bucket[key]
            for i in range(0, len(a), 3):
                u, h, v = a[i], a[i + 1], -a[i + 2]
                a[i] = (u + v) * s; a[i + 2] = -(u - v) * s; a[i + 1] = h

def build():
    pts, _ = footprint(GERS)
    loc = [[U0, V0], [U1, V0], [U1, VA], [U0, VA]]
    B = Builder(loc); g = B.g
    B.c = (0.0, (V0 + VM) / 2)
    # stone walls with recessed NE entry corner
    walls = [([U0, V0], [RU, V0]),            # front SW segment (cottage window)
             ([RU, RV], [U1, RV]),            # recess back wall (door 1)
             ([RU, V0], [RU, RV]),            # recess side wall (door 2)
             ([U1, RV], [U1, VM]),            # NE side
             ([U1, VM], [U0, VM]),            # rear stone wall
             ([U0, VM], [U0, V0])]            # SW side
    for a, b in walls:
        B.wall(a, b, 0.38, "roof")            # stone foundation
        B.wall(a, b, EAVE, "wall", 0.38)
    for a, b in [([U0, V0], [U1, V0]), ([U1, V0], [U1, VM]),
                 ([U1, VM], [U0, VM]), ([U0, VM], [U0, V0])]:
        B.strip(a, b, EAVE - 0.22, EAVE, "trim", 0.15)  # fascia/boxed soffit
    # complete-rectangle hipped wood-shingle roof over house + recessed porch
    B.hip(U0, U1, V0, VM, EAVE, RIDGE, inset=4.85, over=0.42)
    # small chimney/vent near ridge toward rear (photo p.3)
    B.chimney(0.0, -2.2, 5.4, 6.42, w=0.42, mat="wall")
    # recessed porch: wood floor, turned column at cantilevered corner,
    # low railing on NE side, steps at front, two entrances
    B.box("trim", RU, U1, V0, RV, 0.0, 0.42)
    B.column(U1 - 0.22, V0 + 0.22, 0.42, EAVE - 0.18, r=0.085)
    B.column(RU + 0.22, V0 + 0.22, 0.42, EAVE - 0.18, r=0.075)
    rail = ([U1 - 0.05, V0 + 0.1], [U1 - 0.05, RV + 0.1])
    B.strip(rail[0], rail[1], 1.22, 1.32, "trim", 0.0)
    for i in range(6):
        B.rect(rail[0], rail[1], (i + 0.5) / 6, 0.05, 0.48, 1.22,
               mat="trim", trim=False, mullions=0)
    B.door([RU, RV], [U1, RV], 0.42, w=0.95, h0=0.42, h1=2.55, transom=False)
    B.poly([RU, RV], [U1, RV], 0.42, 0.60,
           [(-0.5, 1.45), (0.5, 1.45), (0.5, 2.42), (-0.5, 2.42)], "trim", 0.09)
    B.poly([RU, RV], [U1, RV], 0.42, 0.46,
           [(-0.5, 1.55), (0.5, 1.55), (0.5, 2.32), (-0.5, 2.32)], "accent", 0.10)
    B.door([RU, V0], [RU, RV], 0.55, w=0.88, h0=0.42, h1=2.50, transom=False)
    B.steps([RU, V0], [U1, V0], 0.45, w=1.8, top=0.42, n=3)
    # front cottage window with stained-glass transom (SW of porch)
    front = ([U0, V0], [RU, V0])
    B.rect(front[0], front[1], 0.48, 1.55, 0.95, 2.80, "accent", True, 1)
    B.poly(front[0], front[1], 0.48, 1.55,
           [(-0.5, 2.38), (0.5, 2.38), (0.5, 2.80), (-0.5, 2.80)], "trim", 0.095)
    B.poly(front[0], front[1], 0.48, 1.30,
           [(-0.5, 2.44), (0.5, 2.44), (0.5, 2.74), (-0.5, 2.74)], "accent", 0.105)
    # side 1/1 windows equally spaced: NE 3 (photo p.3), SW 3 (p.1 + text)
    ne = ([U1, RV], [U1, VM]); sw = ([U0, VM], [U0, V0])
    for t in (0.22, 0.52, 0.82):
        B.rect(ne[0], ne[1], t, 0.80, 1.05, 2.72, "accent", True, 1)
    for t in (0.20, 0.50, 0.80):
        B.rect(sw[0], sw[1], t, 0.80, 1.05, 2.72, "accent", True, 1)
    # rear stone wall window beside addition (inferred)
    B.rect([U1, VM], [U0, VM], 0.88, 0.80, 1.05, 2.60, "accent", True, 1)
    # historic wooden rear addition: narrower, siding, hipped porch roof,
    # four-light fixed window + six-panel door on rear, concrete foundation
    B.c = (0.0, (VM + VA) / 2)
    for a, b in [([-3.35, VM], [3.35, VM]), ([3.35, VM], [3.35, VA]),
                 ([3.35, VA], [-3.35, VA]), ([-3.35, VA], [-3.35, VM])]:
        B.wall(a, b, 0.32, "roof")
        B.wall(a, b, 2.72, "trim", 0.32)
    B.hip(-3.35, 3.35, VM - 0.15, VA, 2.72, 3.95, inset=2.6, over=0.35)
    rear_a = ([3.35, VA], [-3.35, VA])
    B.door(rear_a[0], rear_a[1], 0.30, w=0.92, h0=0.32, h1=2.42, transom=False)
    for i in range(3):  # six-panel door suggestion: panel rails
        B.poly(rear_a[0], rear_a[1], 0.30, 0.68,
               [(-0.5, 0.65 + i * 0.58), (0.5, 0.65 + i * 0.58),
                (0.5, 1.05 + i * 0.58), (-0.5, 1.05 + i * 0.58)], "trim", 0.09)
    B.rect(rear_a[0], rear_a[1], 0.72, 1.05, 1.25, 2.30, "accent", True, 1)  # 4-light
    B.rect([3.35, VM], [3.35, VA], 0.5, 0.85, 1.15, 2.35, "accent", True, 1)
    B.rect([-3.35, VA], [-3.35, VM], 0.5, 0.85, 1.15, 2.35, "accent", True, 1)
    B.steps(rear_a[0], rear_a[1], 0.30, w=1.3, top=0.32, n=2)
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "House at 805 W. Watson", GERS, B,
                [0.84, 0.79, 0.69, 1],   # painted coursed sandstone (text+photo)
                [0.42, 0.38, 0.33, 1],   # weathered wood shingle
                [0.17, 0.20, 0.23, 1],
                EAVE, RIDGE,
                "Manual bespoke from NRHP Section 7 + Photos pp.1,3 viewed; "
                "eave 3.35m/hip ridge 6.10m photo proportion (Overture ML "
                "4.08m between). FOOTPRINT FLAG: 21.49m OSM rectangle too "
                "long; stone house 11.0m + rear wood addition to 14.5m "
                "rooted at NW front, SE remainder not modeled. "
                "No generic generator, no photo textures.",
                texture="stone")

if __name__ == "__main__":
    main()
