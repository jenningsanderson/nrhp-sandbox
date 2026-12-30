#!/usr/bin/env python3
"""MANUAL bespoke: Rouse House (87001832), 506 E. Babcock, Bozeman.
Read physical description + Photo p.1 (caption p.2: looking SE, so front
facade faces NW/N toward Babcock). Evidence: detached 1.5-story brick single
family residence, ell-shaped plan, open front porch + open balcony accessed
by pair of second-story doors in cross-gable above, one-bay symmetrical facade
central glass-paned entrance with transom flanked by double-hung 2-over-2
windows, brick segmental arches with stone voussoirs/keystones, inoperable
shutters on bottom windows, concrete foundation, gable roof pink asphalt
shingles overhanging eaves, small sunroom addition SW corner of ell, two brick
chimneys one exterior one interior, 2-story brick building rear (south)
c.1980 attached by hallway NOT in nomination (not modeled).
Photo: steep central front cross-gable, balcony railing above porch, flanking
ground windows with shutters/light trim, side-gable main roof, 2 chimneys.
Footprint 10.2x8.2m rectangle: modeled main block+porch within it; ell plan
interpreted as rear wing + SW sunroom inside rectangle, flagged (rectangle
does not show ell notch; rear 1980 building excluded). Eave 4.6m, main ridge
7.5m, cross-gable apex 7.9m (Overture height 4.30 ~ eave, manifest total
7.55 consistent). Local coords = footprint coords, x east, y north, front +y."""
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
 {'gersId':'5b6c2866-d781-4b75-b1e0-4e4d57145bfb','version':2,
  'outline':[[-111.0300496,45.6781347],[-111.0299182,45.6781329],[-111.029916,45.678207],[-111.0300474,45.6782089],[-111.0300496,45.6781347]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001832", "5b6c2866-d781-4b75-b1e0-4e4d57145bfb"
EAVE, RIDGE = 4.6, 7.5
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # main block x[-5.1,5.1] y[-4.1,2.6]; porch y[2.6,4.2] center
    X0,X1,Y0,Y1 = -5.1,5.1,-4.1,2.6
    faces = {"front": ([X0,Y1],[X1,Y1]), "east": ([X1,Y1],[X1,Y0]),
             "rear": ([X1,Y0],[X0,Y0]), "west": ([X0,Y0],[X0,Y1])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0.35, 0)
        B.strip(seg[0], seg[1], 0, 0.38, "trim", 0.06)   # concrete foundation
    # main side-gable roof ridge E-W
    B.gable(X0, X1, Y0, Y1, EAVE, RIDGE, axis="x", over=0.45, gable_mat="wall")
    # cross-gable: front projection x[-2.1,2.1], face y=3.3, ridge N-S to main roof
    cg_front = ([-2.1,3.3],[2.1,3.3])
    B.wall(cg_front[0], cg_front[1], 5.0, "wall", 3.1, 0)  # balcony-level wall w/ doors
    for seg in [([-2.1,2.6],[-2.1,3.3]), ([2.1,3.3],[2.1,2.6])]:
        B.wall(seg[0], seg[1], 5.0, "wall", 3.1, 0)
    g.triangle("wall", P([-2.1,3.3],5.0), P([2.1,3.3],5.0), P([0,3.3],7.9))
    # cross roof slopes meeting main roof
    for (a,bb,c,d) in [([2.55,3.75], [2.55,-0.6], [0,-0.6], [0,3.75]),
                       ([-2.55,-0.6], [-2.55,3.75], [0,3.75], [0,-0.6])]:
        g.quad("roof", P(a,4.85), P(bb,4.85), P(c,7.75), P(d,7.9), u=3, v=2)
    # finial only (barge trim dashes removed in iter2 review)
    g.box("trim", [0,8.05,-3.3], [0.14,0.45,0.14])
    # FRONT: central door+transom, flanking 2-over-2 segmental-arch windows+shutters
    f = faces["front"]
    def t_of(x): return (x-X0)/(X1-X0)
    B.door(f[0], f[1], 0.5, w=1.15, h0=0.38, h1=2.75, transom=True)
    for x in (-3.6, 3.6):
        B.arch(f[0], f[1], t_of(x), 1.05, 1.0, 2.95, keystone=True)
        for sgn in (-1,1):  # inoperable shutters
            B.rect(f[0], f[1], t_of(x+sgn*0.95), 0.62, 1.0, 3.0, mat="accent", trim=False, mullions=0)
    for x in (-3.6, 3.6):  # upper half-story windows under eaves (photo small)
        B.rect(f[0], f[1], t_of(x), 0.85, 3.55, 4.45, mullions=1)
    # balcony doors pair in cross-gable + balcony platform/railing = porch roof
    for x in (-0.62, 0.62):
        B.door(cg_front[0], cg_front[1], (x+2.1)/4.2, w=0.95, h0=3.18, h1=4.95, transom=False)
    g.box("trim", [0,3.08,-3.75], [4.5,0.16,1.05])       # balcony floor / porch roof
    for seg in [([-2.2,4.25],[2.2,4.25]), ([-2.2,3.3],[-2.2,4.25]), ([2.2,4.25],[2.2,3.3])]:
        B.strip(seg[0], seg[1], 3.95, 4.05, "trim", 0.02)
        B.strip(seg[0], seg[1], 3.55, 3.63, "trim", 0.02)
        L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1])
        for i in range(int(L/0.28)):
            t = (i+0.5)/int(L/0.28)
            p = [seg[0][0]+(seg[1][0]-seg[0][0])*t, seg[0][1]+(seg[1][1]-seg[0][1])*t]
            g.cylinder("trim", [p[0],3.16,-p[1]], 0.03, 0.82, segments=6)
    # open front porch: columns, deck, steps
    for x in (-2.05, 2.05):
        B.column(x, 4.1, 0.35, 3.05, r=0.11)
    for x in (-0.7, 0.7):
        B.column(x, 4.1, 0.35, 3.05, r=0.09)
    g.box("trim", [0,0.22,-3.4], [4.6,0.28,1.7])
    B.steps(f[0], f[1], 0.5, w=1.8, top=0.38, n=2)
    # EAST/WEST gable ends: segmental windows both floors + attic window
    for name in ("east","west"):
        seg = faces[name]
        for yy in (-2.6, 0.4):
            t = (Y1-yy)/(Y1-Y0)
            B.arch(seg[0], seg[1], t, 1.05, 1.0, 3.05, keystone=True)
            B.rect(seg[0], seg[1], t, 0.85, 3.55, 4.45, mullions=1)
        B.rect(seg[0], seg[1], 0.5, 0.7, 5.5, 6.5, mullions=1)  # gable attic
    # REAR: door + windows (ell wing reading), sunroom SW corner
    r = faces["rear"]
    B.door(r[0], r[1], 0.62, w=1.05, h0=0.35, h1=2.6, transom=True)
    for x in (-3.4, 0.2, 3.8):
        B.arch(r[0], r[1], (X1-x)/(X1-X0), 1.05, 1.0, 3.05, keystone=True)
    for x in (-1.6, 2.2):
        B.rect(r[0], r[1], (X1-x)/(X1-X0), 0.85, 3.55, 4.45, mullions=1)
    # sunroom: glazed low addition SW rear corner x[-5.1,-2.7] y[-5.0,-4.1]... keep inside: overlay rear-west
    sx0,sx1,sy = -5.05,-2.75,-4.95
    for seg in [([sx0,sy],[sx1,sy]), ([sx0,-4.1],[sx0,sy]), ([sx1,sy],[sx1,-4.1])]:
        B.wall(seg[0], seg[1], 2.75, "wall", 0.3, 0)
        L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1])
        for i in range(max(2,int(L/0.8))):
            B.rect(seg[0], seg[1], (i+0.5)/max(2,int(L/0.8)), 0.62, 0.85, 2.45, mullions=0)
    B.box("roof", sx0-0.15, sx1+0.15, sy-0.15, -4.0, 2.75, 2.95)
    # two brick chimneys: exterior east, interior near ridge west
    B.chimney(5.35, -0.75, 0, 8.15, w=0.75, mat="wall")
    B.chimney(-2.9, -0.75, 6.4, 8.35, w=0.7, mat="wall")
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Rouse House", GERS, B,
      [0.42,0.26,0.22,1],[0.56,0.39,0.37,1],[0.20,0.24,0.22,1],EAVE,8.35,
      "Manual bespoke from description+Photo p.1 viewed (looking SE). 1.5-story brick, side-gable pink asphalt roof, steep central cross-gable, open porch+balcony w/ paired doors, segmental arches stone keystones, shutters, sunroom SW rear, 2 brick chimneys. Eave 4.6 ridge 7.5 cross apex 7.9 chimney 8.35. Footprint 10.2x8.2 rectangle vs ell plan flagged; rear c.1980 building excluded, sunroom extends 0.85m S of rectangle. No generator, no photo textures.",
      texture="brick")
