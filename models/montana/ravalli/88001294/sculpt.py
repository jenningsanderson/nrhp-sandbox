#!/usr/bin/env python3
"""MANUAL bespoke: Gordon House (88001294), Hamilton, 1938.
Read nomination text + Photos p.1 (caption p.2, view looking east).
Evidence: 2-story brick lower / wood-frame upper residence, very steep
pitched gable roof, two small projecting dormers facing 4th St; plan
basically rectangular parallel to 4th; broad-width brick chimney south
end; steep-pitched 1-car garage north side (not in footprint, omitted,
flagged); concrete foundation, running-bond brick veneer w/ efflorescence;
upper 6-7in clapboard, metal corner trim, through-wall dormers; roof
cropped tight on gable ends, moulded fascia, 4in lateral overhang; big
square bay projects toward front w/ full-height shutter motif beside
relief-panel multi-pane fixed window + wood storm; solid Dutch front door
flush w/ 15-lite wood storm; recessed integral entry, 1-step concrete
stoop; 4/4 double-hung in pairs in dormers + first floor; stairway diamond
lite; wood shingles; square brick chimney centre near top of gable east
side; late Colonial Revival, dormered side-gabled roof, masonry 1-story
wing, second-story overhang effect (masonry first story, recessed entry,
clapboard above).
Photo p.1 looking east (front = WEST face to 4th St): north 2-story part
left w/ 2 gabled dormers + paired windows, recessed entry centre, south
1-story brick wing right under steep roof w/ shuttered window, brick
lower/clapboard upper contrast strong.
FOOTPRINT FLAG: OSM polygon 9.0x16.2m, provisional/low-confidence join;
its east protrusion (x4.6) sits opposite the described front square bay
(west), and north garage is absent - polygon may include rear addition
instead. Model rooted in polygon extents, front west per text+photo,
square bay modelled west as described. Heights: Overture 3.48m = south
wing eave only; main eave 5.4m, ridge 8.3m by stories/photo (manifest
total 7.07 low), centre chimney 9.0m. Local frame u=north, v=east.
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
 {'gersId':'634af22d-6d50-43f2-8fda-24d51692fb15','version':2,
  'outline':[[-114.1587366,46.2387937],[-114.1588362,46.2387888],[-114.1588331,46.2387584],[-114.1588441,46.2387579],[-114.1588328,46.2386474],[-114.158742,46.2386519],[-114.1587474,46.238704],[-114.1587275,46.238705],[-114.1587366,46.2387937]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "88001294", "634af22d-6d50-43f2-8fda-24d51692fb15"
ANG = math.radians(2.0)
EU = (-math.sin(ANG), math.cos(ANG))   # u = north
EV = (math.cos(ANG), math.sin(ANG))    # v = east
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 5.4, 8.3

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g; B.c = (0, 0)
    # main block u -0.5..7.6, v -3.6..3.6 ; south wing u -8.0..-0.5
    def mass(u0, u1, v0, v1, brick_h, top_h, upper_mat="trim"):
        B.c = T((u0 + u1) / 2, (v0 + v1) / 2)
        faces = [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]
        for seg in faces:
            B.wall(seg[0], seg[1], brick_h, "wall")
            if top_h > brick_h:
                B.wall(seg[0], seg[1], top_h, upper_mat, brick_h, 0.06)  # overhang effect
            B.strip(seg[0], seg[1], 0, 0.4, "trim", 0.08)
            B.strip(seg[0], seg[1], brick_h - 0.14, brick_h + 0.02, "trim", 0.1)
        B.c = (0, 0)
        return faces
    mf = mass(-0.5, 7.6, -3.6, 3.6, 2.85, EAVE)
    wf = mass(-8.0, -0.5, -3.5, 3.5, 3.55, 3.55)
    def gable_roof(u0, u1, v0, v1, eave, ridge, gable_mat):
        vm = (v0 + v1) / 2
        g.quad("roof", P(T(u0, v0 - .12), eave), P(T(u1, v0 - .12), eave),
               P(T(u1, vm), ridge), P(T(u0, vm), ridge), u=4, v=2)      # west slope
        g.quad("roof", P(T(u1, v1 + .12), eave), P(T(u0, v1 + .12), eave),
               P(T(u0, vm), ridge), P(T(u1, vm), ridge), u=4, v=2)      # east slope
        for u in (u0, u1):
            g.triangle(gable_mat, P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), ridge))
    gable_roof(-0.5, 7.6, -3.6, 3.6, EAVE, RIDGE, "trim")
    gable_roof(-8.0, -0.5, -3.5, 3.5, 3.55, 6.7, "wall")
    west = S(-0.5, -3.66, 7.6, -3.66)      # t: south->north along front
    def wt(u): return (u + 0.5) / 8.1
    wwing = S(-8.0, -3.5, -0.5, -3.5)
    def wwt(u): return (u + 8.0) / 7.5
    # front lower paired 4/4 windows + shutters (north part)
    for u in (6.1, 3.9):
        B.rect(west[0], west[1], wt(u), 1.55, 1.05, 2.55, mullions=1)
        for du in (-1.05, 1.05):
            B.rect(west[0], west[1], wt(u + du), 0.42, 0.95, 2.65, mat="trim", trim=False, mullions=0)
    # small upper window between dormers/entry (photo dark opening)
    B.rect(west[0], west[1], wt(1.35), 0.62, 3.6, 4.75, mullions=0)
    # recessed entry: dark reveal, Dutch door w/ 15-lite storm, stoop
    B.rect(west[0], west[1], wt(0.55), 1.35, 0.25, 2.85, mat="accent", trim=False, mullions=0)
    B.door(west[0], west[1], wt(0.55), w=1.05, h0=0.3, h1=2.55, transom=False)
    B.rect(west[0], west[1], wt(0.55), 0.78, 1.75, 2.45, mat="accent", trim=False, mullions=2)
    B.rect(west[0], west[1], wt(0.55), 0.9, 0.45, 1.65, mat="wall", trim=False, mullions=0)
    B.poly(west[0], west[1], wt(0.55), 0.72, [(-.5,1.8),(.5,1.8),(.5,2.42),(-.5,2.42)], "accent", 0.11)
    c = T(0.55, -4.15)
    g.box("trim", [c[0], 0.14, -c[1]], [1.9, 0.28, 1.0], yaw=math.atan2(-EU[1], EU[0]))
    # --- through-wall dormers on west slope (u=6.0, 3.1) ---
    for uc in (6.0, 3.1):
        B.c = T(uc, -2.4)
        front = S(uc - 0.95, -3.72, uc + 0.95, -3.72)
        B.wall(front[0], front[1], 6.85, "trim", 3.1, 0)
        for seg in [S(uc - 0.95, -1.2, uc - 0.95, -3.72), S(uc + 0.95, -3.72, uc + 0.95, -1.2)]:
            B.wall(seg[0], seg[1], 6.85, "trim", 4.2, 0)   # cheeks (approx)
        g.triangle("trim", P(T(uc - 0.95, -3.72), 6.85), P(T(uc + 0.95, -3.72), 6.85),
                   P(T(uc, -3.72), 7.65))
        g.quad("roof", P(T(uc - 1.08, -3.85), 6.85), P(T(uc - 1.08, -0.9), 7.1),
               P(T(uc, -0.9), 7.85), P(T(uc, -3.85), 7.65), u=2, v=1)
        g.quad("roof", P(T(uc + 1.08, -0.9), 7.1), P(T(uc + 1.08, -3.85), 6.85),
               P(T(uc, -3.85), 7.65), P(T(uc, -0.9), 7.85), u=2, v=1)
        B.c = (0, 0)
        for du in (-0.42, 0.42):
            B.rect(front[0], front[1], 0.5 + du / 1.9, 0.68, 4.35, 5.95, mullions=0)
    # --- square front bay (west, at wing/main junction) + shutter motif ---
    B.c = T(-1.6, -4.0)
    bayf = [S(-2.7, -4.55, -0.5, -4.55), S(-0.5, -4.55, -0.5, -3.5), S(-2.7, -3.5, -2.7, -4.55)]
    for seg in bayf:
        B.wall(seg[0], seg[1], 3.35, "wall")
        B.strip(seg[0], seg[1], 3.35, 3.55, "trim", 0.09)
    c = T(-1.6, -4.02)
    g.box("roof", [c[0], 3.62, -c[1]], [2.35, 0.16, 1.2], yaw=math.atan2(-EU[1], EU[0]))
    B.c = (0, 0)
    B.rect(bayf[0][0], bayf[0][1], 0.5, 1.25, 1.0, 2.7, mullions=2)  # relief-panel multi-pane
    for t in (0.08, 0.92):
        B.rect(bayf[0][0], bayf[0][1], t, 0.4, 0.75, 3.0, mat="trim", trim=False, mullions=0)  # full-height shutters
    # south wing west shuttered window (photo right)
    B.rect(wwing[0], wwing[1], wwt(-5.2), 1.5, 1.05, 2.6, mullions=1)
    for du in (-1.05, 1.05):
        B.rect(wwing[0], wwing[1], wwt(-5.2 + du), 0.44, 0.9, 2.75, mat="trim", trim=False, mullions=0)
    B.rect(wwing[0], wwing[1], wwt(-7.2), 0.9, 1.2, 2.5, mullions=0)
    # north gable + east rear + south gable windows; diamond stair lite east
    north = S(7.6, -3.6, 7.6, 3.6)
    B.rect(north[0], north[1], 0.5, 0.95, 3.8, 5.1, mullions=0)
    B.rect(north[0], north[1], 0.32, 1.1, 1.1, 2.55, mullions=0)
    B.rect(north[0], north[1], 0.68, 1.1, 1.1, 2.55, mullions=0)
    east = S(7.6, 3.66, -0.5, 3.66)
    for t in (0.18, 0.42, 0.68, 0.88):
        B.rect(east[0], east[1], t, 1.05, 1.1, 2.55, mullions=0)
    for t in (0.3, 0.62):
        B.rect(east[0], east[1], t, 1.0, 3.8, 5.1, mullions=0)
    B.poly(east[0], east[1], 0.5, 0.6, [(0, 3.15), (0.5, 3.6), (0, 4.05), (-0.5, 3.6)], "accent", 0.1)
    south = S(-8.0, 3.5, -8.0, -3.5)
    B.rect(south[0], south[1], 0.5, 1.1, 1.15, 2.6, mullions=0)
    ewing = S(-0.5, 3.5, -8.0, 3.5)
    for t in (0.3, 0.65):
        B.rect(ewing[0], ewing[1], t, 1.05, 1.1, 2.55, mullions=0)
    # chimneys: broad south end + square centre-east
    for uc, vc, wdt, top in [(-7.55, 0.7, 1.35, 7.35), (2.8, 1.7, 0.85, 9.0)]:
        c = T(uc, vc)
        g.box("wall", [c[0], top / 2 + 1.5, -c[1]], [wdt, top - 3.0, wdt * 0.75],
              yaw=math.atan2(-EU[1], EU[0]))
        g.box("trim", [c[0], top - 0.07, -c[1]], [wdt + 0.18, 0.15, wdt * 0.75 + 0.18],
              yaw=math.atan2(-EU[1], EU[0]))
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Gordon House", GERS, B,
        [0.66, 0.47, 0.36, 1], [0.38, 0.34, 0.30, 1], [0.18, 0.22, 0.27, 1],
        EAVE, 9.0,
        "Manual bespoke from nomination text + Photos p.1 viewed (looking east, front west). Brick lower/clapboard upper (trim material), steep side-gable eave 5.4 ridge 8.3m (Overture 3.48 = wing eave only), 2 through-wall west dormers, recessed Dutch-door entry, square shuttered front bay, south masonry wing, broad south + square centre-east chimneys to 9.0m. Footprint provisional, east protrusion opposite front bay, garage absent (flagged). No generator, no photo textures.",
        texture="brick")
