#!/usr/bin/env python3
"""MANUAL bespoke: Whaley Homestead / Peter Whaley House (91000442), 1885.
Read S7 + Photos pp.1,3,5,7 (outbuildings),9 (north),11 (east),13 (west),
15,25 (south),21 (log dovetail detail). Model is the main house only;
cooler/bunkhouse/outhouse/foundations are separate resources outside the
matched footprint (gap noted).
Evidence: two-story log building, square-hewn dovetailed logs covered with
pine weatherboard siding, rubble stone foundation; cross-axial symmetrical
plan, four steeply pitched gables one emphasized on each elevation; four
single-story ells between gables - two porches (NW/SW, west front), two
projecting rooms (NE/SE); verge boards hand-carved clover motif; tall
narrow pedimented 4-over-4 sash windows; west central gable tall windows
upper+lower + small off-center 4-pane pantry window; porches square
stanchions, plain balustrades, shed extensions of side gable roofs;
north gable two tall upper windows, horizontal lower unit, NE-ell kitchen
door under small gabled hood on knee braces; east gable single upper, two
lower, small square SE-ell window, NE-ell horizontal unit w/ pediment;
south gable tall upper, horizontal lower; three brick chimneys (two NE,
one above south gable ridge); wood shingle roof (being restored).
FOOTPRINT: ML polygon is a rotated ~11x15m rectangle with cut SE corner;
house is near-square cross plan. Model 12.6(u, along west front NNW) x
12.0m(v, east) centred, aligned to footprint west edge; ML elongation/
cut corner flagged, not followed.
Heights: ell eave 3.05, main eave 5.25 (Overture 5.45 close), gable peak
8.7 by photo steepness (manifest total 7.63 too low, flagged).
Local u south->north along front, v west->east. EU/EV from footprint edge.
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
 {'gersId':'08fec783-bf8c-4f79-af73-7b0901c11188','version':4,
  'outline':[[-114.0772185,46.5514872],[-114.0771702,46.5514809],[-114.0771425,46.5515805],[-114.0772787,46.5515985],[-114.0773163,46.5514632],[-114.0772284,46.5514517],[-114.0772185,46.5514872]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000442", "08fec783-bf8c-4f79-af73-7b0901c11188"
EU = (0.191, 0.982); EV = (0.982, -0.191)
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
ELL, EAVE, PEAK = 3.05, 5.25, 8.7
U, V, A = 6.3, 6.0, 2.6   # half width, half depth, arm half-width
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def wall(u0, v0, u1, v1, h1, h0=0.0, mat="wall", off=0.0):
        a, bb = S(u0, v0, u1, v1); B.wall(a, bb, h1, mat, h0, off)
    def quad(mat, c):  # c = [(u,v,h) x4]
        g.quad(mat, *[P(T(u, v), h) for u, v, h in c], u=3, v=2)
    def boxl(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2); yaw = math.atan2(-EU[1], EU[0])
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=yaw)
    # --- one-story perimeter: north, south, east ells; west porches recessed
    wall(U, -V, U, V, ELL)            # north
    wall(-U, V, -U, -V, ELL)          # south
    wall(-U, V, U, V, ELL)            # east
    wall(-A, -V, A, -V, EAVE)         # west central gable face
    wall(A, -3.9, U, -3.9, ELL)       # NW porch back
    wall(-U, -3.9, -A, -3.9, ELL)     # SW porch back
    # porch floors + posts + balustrades
    for sgn in (1, -1):
        boxl("trim", min(sgn*A, sgn*U), max(sgn*A, sgn*U), -V, -3.9, 0.0, 0.22)
        for uu in (sgn*(U-0.25), sgn*(A+0.25)):
            c = T(uu, -V+0.25); B.column(c[0], c[1], 0.22, ELL, r=0.09, square=True)
        a, bb = S(sgn*A, -V+0.12, sgn*U, -V+0.12)
        B.strip(a, bb, 0.95, 1.05, "trim", 0.02)
        for i in range(9):
            t = (i+0.5)/9; c = T(sgn*A+(sgn*U-sgn*A)*t, -V+0.12)
            B.column(c[0], c[1], 0.22, 0.98, r=0.035, square=True)
    # stone foundation strips
    for seg in [(U,-V,U,V),(-U,V,-U,-V),(-U,V,U,V),(-A,-V,A,-V)]:
        a, bb = S(*seg); B.strip(a, bb, 0, 0.45, "accent", 0.07)
    # --- upper plus arms
    wall(A, -V, A, V, EAVE, ELL)      # W-E arm north side
    wall(-A, V, -A, -V, EAVE, ELL)    # W-E arm south side
    wall(U, A, U, -A, EAVE, ELL) if False else None
    wall(U, -A, U, A, EAVE, ELL)      # north gable face (over ell)
    wall(-U, A, -U, -A, EAVE, ELL)    # south gable face
    wall(-A, V, A, V, EAVE, ELL)      # east gable face
    wall(U, A, A, A, EAVE, ELL)       # N arm east side
    wall(A, -A, U, -A, EAVE, ELL)     # N arm west side
    wall(-A, A, -U, A, EAVE, ELL)     # S arm east side
    wall(-U, -A, -A, -A, EAVE, ELL)   # S arm west side
    # gable triangles + vergeboard trim along slopes
    gables = [((-A,-V),(A,-V),(0,-V)), ((A,V),(-A,V),(0,V)),
              ((U,-A),(U,A),(U,0)), ((-U,A),(-U,-A),(-U,0))]
    for (u0, v0), (u1, v1), (uc, vc) in gables:
        g.triangle("wall", P(T(u0, v0), EAVE), P(T(u1, v1), EAVE), P(T(uc, vc), PEAK))
        for (uu, vv) in ((u0, v0), (u1, v1)):
            # verge strip: narrow quad just below slope, offset outward handled by size
            du, dv = uc-uu, vc-vv
            quad("trim", [(uu, vv, EAVE-0.05), (uc, vc, PEAK-0.05),
                          (uc, vc, PEAK-0.32), (uu, vv, EAVE-0.32)])
    # --- intersecting steep gable roofs (wood shingle, dark)
    quad("roof", [(-A-0.45, -V-0.5, EAVE-0.15), (-A-0.45, V+0.5, EAVE-0.15),
                  (0, V+0.5, PEAK+0.1), (0, -V-0.5, PEAK+0.1)])
    quad("roof", [(A+0.45, V+0.5, EAVE-0.15), (A+0.45, -V-0.5, EAVE-0.15),
                  (0, -V-0.5, PEAK+0.1), (0, V+0.5, PEAK+0.1)])
    quad("roof", [(-U-0.5, -A-0.45, EAVE-0.15), (U+0.5, -A-0.45, EAVE-0.15),
                  (U+0.5, 0, PEAK+0.1), (-U-0.5, 0, PEAK+0.1)])
    quad("roof", [(U+0.5, A+0.45, EAVE-0.15), (-U-0.5, A+0.45, EAVE-0.15),
                  (-U-0.5, 0, PEAK+0.1), (U+0.5, 0, PEAK+0.1)])
    # shed roofs over corner ells/porches
    for sgn in (1, -1):  # west porches slope down westward
        quad("roof", [(sgn*A, -A, 4.55), (sgn*U, -A, 4.55),
                      (sgn*(U+0.25), -V-0.35, ELL+0.12), (sgn*(A-0.2), -V-0.35, ELL+0.12)])
        quad("roof", [(sgn*U, A, 4.55), (sgn*A, A, 4.55),
                      (sgn*(A-0.2), V+0.35, ELL+0.12), (sgn*(U+0.25), V+0.35, ELL+0.12)])
    # triangular wall infill above corner ells, under shed-roof slopes
    for sgn in (1, -1):
        # north/south faces over west porch + east ell
        quad("wall", [(sgn*U, -V, ELL), (sgn*U, -A, ELL), (sgn*U, -A, 4.55), (sgn*U, -V, ELL+0.12)])
        quad("wall", [(sgn*U, A, ELL), (sgn*U, V, ELL), (sgn*U, V, ELL+0.12), (sgn*U, A, 4.55)])
        # east face over ells
        quad("wall", [(sgn*A, V, ELL), (sgn*U, V, ELL), (sgn*U, V, ELL+0.12), (sgn*A, V, 4.55)])
    # chimneys: two NE, one south ridge (brick -> roof mat)
    for u, v, h in [(3.6, 3.4, 8.6), (2.2, 4.6, 8.2), (-4.6, 0.0, 9.35)]:
        boxl("roof", u-0.32, u+0.32, v-0.32, v+0.32, h-1.6, h)
        boxl("trim", u-0.42, u+0.42, v-0.42, v+0.42, h-0.14, h)
    # --- fenestration: tall narrow pedimented sash
    def win(u0, v0, u1, v1, t, w=0.78, h0=0.95, h1=2.75, ped=True):
        a, bb = S(u0, v0, u1, v1)
        B.rect(a, bb, t, w, h0, h1, mullions=1)
        if ped:
            B.poly(a, bb, t, w+0.34, [(-.5, h1+0.08), (.5, h1+0.08), (0, h1+0.42)], "trim", 0.09)
    def door(u0, v0, u1, v1, t, w=1.0):
        a, bb = S(u0, v0, u1, v1)
        B.poly(a, bb, t, w+0.18, [(-.5,0.18),(.5,0.18),(.5,2.95),(-.5,2.95)], "trim", 0.05)
        B.poly(a, bb, t, w, [(-.5,0.22),(.5,0.22),(.5,2.45),(-.5,2.45)], "accent", 0.075)
        B.rect(a, bb, t, w, 2.52, 2.88, mullions=2)
    # west gable: upper pair, lower tall + pantry (north side, photo p.13)
    win(-A, -V, A, -V, 0.30, h0=4.35, h1=6.55); win(-A, -V, A, -V, 0.70, h0=4.35, h1=6.55)
    win(-A, -V, A, -V, 0.42, h0=0.8, h1=2.9)
    win(-A, -V, A, -V, 0.74, w=0.72, h0=1.55, h1=2.35)
    # porch backs: SW door to living room, NW kitchen door; balancing windows
    door(-U, -3.9, -A, -3.9, 0.62); win(-U, -3.9, -A, -3.9, 0.22)
    door(A, -3.9, U, -3.9, 0.38); win(A, -3.9, U, -3.9, 0.78)
    # north: gable upper pair, horizontal lower, NE-ell door + hood, NW porch side win
    win(U, -A, U, A, 0.32, h0=4.35, h1=6.55); win(U, -A, U, A, 0.68, h0=4.35, h1=6.55)
    win(U, -V, U, V, 0.42, w=1.25, h0=1.45, h1=2.2, ped=False)
    door(U, -V, U, V, 0.80)
    quad("roof", [(U+0.9, 2.95, 3.0), (U+0.9, 3.8, 3.45), (U-0.05, 3.8, 3.45), (U-0.05, 2.95, 3.0)])
    quad("roof", [(U+0.9, 4.65, 3.0), (U-0.05, 4.65, 3.0), (U-0.05, 3.8, 3.45), (U+0.9, 3.8, 3.45)])
    win(U, -V, U, V, 0.14)
    # south: gable tall upper, horizontal lower, ell windows
    win(-U, A, -U, -A, 0.5, h0=4.35, h1=6.55)
    win(-U, V, -U, -V, 0.5, w=1.25, h0=1.45, h1=2.2, ped=False)
    win(-U, V, -U, -V, 0.16); win(-U, V, -U, -V, 0.84)
    # east: gable upper single, lower pair, SE small square, NE horizontal
    win(A, V, -A, V, 0.5, h0=4.35, h1=6.55)
    win(A, V, -A, V, 0.30); win(A, V, -A, V, 0.70)
    win(-U, V, U, V, 0.13, w=0.65, h0=1.5, h1=2.15)
    win(-U, V, U, V, 0.87, w=1.2, h0=1.45, h1=2.2, ped=True)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Whaley Homestead", GERS, B,
        [0.86, 0.82, 0.74, 1], [0.32, 0.29, 0.26, 1], [0.18, 0.20, 0.22, 1],
        EAVE, 9.35,
        "Manual bespoke main house from S7 + Photos pp.9,11,13,15,25 viewed (outbuildings pp.1-7 separate resources, not modeled). Cross-axial plan, four steep gables, one-story corner ells (west porches open, east rooms), weatherboard over dovetailed log frame, pedimented tall sash, vergeboards, three brick chimneys, wood-shingle roofs. Aligned to ML footprint west edge; ML rotated 11x15m cut-corner polygon vs near-square 12.6x12.0m evidence plan flagged. Eave 5.25m, peak 8.7m, chimney 9.35m. No generator, no photo textures.",
        texture="clapboard")
