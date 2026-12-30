#!/usr/bin/env python3
"""MANUAL bespoke: Caple, W. T., House (91000730), 210 Church St, Stevensville, 1909.
Read Section 7 + Photos pp.1,3 (captions 2,4: west+south, west+north).
Evidence: Dutch Colonial Revival, front-facing gambrel roof (gambrel end west,
ridge E-W) bisected by cross-gambrel dormers on north and south slopes, boxed
return gambrel ends, asphalt shingles; rock-faced cast concrete block
foundation; full-width engaged front porch on four Doric columns on wooden
piers + two columns carrying projecting centered pedimented entablature over
wide concrete steps, spindle balustrade, lattice beneath; entrance south of
center with oval beveled glass, small leaded window south of door, larger
cottage window with transom north; narrow-reveal beveled wood siding; 1-over-1
windows, three centered on second story of facade above porch pediment; bay
window first story south elevation; small hip-roofed rear (east) addition,
deck wrapping SE corner, pergola on Doric columns.
Footprint (OSM, 14 pts, 18.9x14.9m) merges main house + porch + rear addition
+ deck/pergola; modeled as those parts in footprint orientation (~-4 deg),
south strip of polygon left as open deck/pergola only (flagged).
Heights: gambrel eave 3.55, ridge 8.35 by photo proportion (Overture ML
height 5.48 roof-mean, manifest total 7.85 superseded - flagged).
Local: u east along house, v north; T() rotates to footprint frame.
Main u -4.7..6.5, v -4.6..4.6; porch u -6.9..-4.7.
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
 {'gersId':'1a0f140e-b169-4608-ad10-863282057224','version':2,
  'outline':[[-114.0915589,46.510521],[-114.0916519,46.5105312],[-114.0916694,46.5104554],[-114.0916107,46.510449],[-114.091612,46.5104435],[-114.091499,46.5104311],[-114.0914976,46.5104369],[-114.0914823,46.5104352],[-114.0914901,46.5104014],[-114.0914474,46.5103967],[-114.0914224,46.5105048],[-114.0914936,46.5105126],[-114.0914911,46.5105232],[-114.0915568,46.5105304],[-114.0915589,46.510521]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000730", "1a0f140e-b169-4608-ad10-863282057224"
EU = (0.998, -0.07); EV = (0.07, 0.998); ORIGIN = (-2.8, 1.4)
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U0, U1, V = -4.7, 6.5, 4.6
EAVE, BREAK, RIDGE = 3.55, 6.1, 8.35
YAW = math.atan2(-EU[1], EU[0])

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def lbox(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [u1 - u0, h1 - h0, v1 - v0], yaw=YAW)
    faces = {"west": S(U0, V, U0, -V), "north": S(U1, V, U0, V),
             "south": S(U0, -V, U1, -V), "east": S(U1, -V, U1, V)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.6, "trim", 0.06)  # cast block foundation
    # gambrel roof: steep lower + shallow upper slopes, ridge along u
    for sgn in (1, -1):
        B.roof_quad("roof", (T(U0 - 0.35, sgn * (V + 0.3)), EAVE), (T(U1 + 0.35, sgn * (V + 0.3)), EAVE),
                    (T(U1 + 0.35, sgn * 3.05), BREAK), (T(U0 - 0.35, sgn * 3.05), BREAK))
        B.roof_quad("roof", (T(U0 - 0.35, sgn * 3.05), BREAK), (T(U1 + 0.35, sgn * 3.05), BREAK),
                    (T(U1 + 0.35, 0), RIDGE), (T(U0 - 0.35, 0), RIDGE))
    # gambrel end walls (west facade + east), profile polygon
    for u in (U0, U1):
        prof = [(-V, EAVE), (V, EAVE), (3.05, BREAK), (0, RIDGE), (-3.05, BREAK)]
        cen = T(u, 0)
        for i in range(len(prof)):
            v0, h0 = prof[i]; v1, h1 = prof[(i + 1) % len(prof)]
            g.triangle("wall", P(cen, 6.2), P(T(u, v0), h0), P(T(u, v1), h1))
    # cross-gambrel dormers north + south, centered u=1.2, flush with side walls
    for sgn in (1, -1):
        seg = S(2.9, sgn * V, -0.5, sgn * V) if sgn > 0 else S(-0.5, -V, 2.9, -V)
        B.wall(seg[0], seg[1], 6.35, "wall", EAVE, 0.02)
        # dormer gambrel cap: steep cheeks + shallow top, ridge along v
        for uu in (-0.5, 2.9):
            g.triangle("wall", P(T(uu, sgn * V), 6.35), P(T(uu, sgn * 3.0), 6.35),
                       P(T(uu, sgn * 3.9), 7.45))
        B.roof_quad("roof", (T(-0.7, sgn * (V + 0.25)), 6.35), (T(3.1, sgn * (V + 0.25)), 6.35),
                    (T(3.1, sgn * 3.9), 7.45), (T(-0.7, sgn * 3.9), 7.45))
        B.roof_quad("roof", (T(-0.7, sgn * 3.9), 7.45), (T(3.1, sgn * 3.9), 7.45),
                    (T(3.1, sgn * 2.2), 7.85), (T(-0.7, sgn * 2.2), 7.85))
        # dormer gambrel front profile + paired windows + attic light
        g.triangle("wall", P(T(-0.5, sgn * V), 6.35), P(T(2.9, sgn * V), 6.35),
                   P(T(1.2, sgn * V), 7.45))
        for uu in (0.55, 1.85):
            t = (uu + 0.5) / 3.4 if sgn < 0 else (2.9 - uu) / 3.4
            B.rect(seg[0], seg[1], t, 0.85, 4.35, 6.15, mullions=0)
    # facade (west): 3 second-story windows, attic light, door S of center,
    # leaded window south, cottage window north
    w = faces["west"]
    def tw(v): return (V - v) / (2 * V)
    for v in (-1.15, 0, 1.15):
        B.rect(w[0], w[1], tw(v), 0.85, 4.35, 6.25, mullions=0)
    B.rect(w[0], w[1], tw(0), 0.7, 6.95, 7.65, mullions=0)
    B.door(w[0], w[1], tw(-1.2), w=1.05, h0=0.78, h1=2.95, transom=False)
    B.disc(w[0], w[1], tw(-1.2), 0.55, 2.35, "trim", 0.1)  # oval beveled glass
    B.rect(w[0], w[1], tw(-2.7), 0.55, 1.75, 2.6, mullions=1)   # leaded glass
    B.rect(w[0], w[1], tw(1.9), 1.5, 1.15, 2.95, mullions=1)    # cottage + transom
    B.rect(w[0], w[1], tw(3.9), 0.8, 1.25, 2.85, mullions=0)
    # north side first story (photo p.3: narrow, pair, narrow)
    n = faces["north"]
    for u, wid in ((-2.8, 0.7), (0.2, 1.5), (4.6, 0.7)):
        B.rect(n[0], n[1], (U1 - u) / (U1 - U0), wid, 1.25, 2.85, mullions=1 if wid > 1 else 0)
    # south side: bay window (projecting, hip cap) + flanking windows
    s = faces["south"]
    for u in (-2.8, 4.8):
        B.rect(s[0], s[1], (u - U0) / (U1 - U0), 0.85, 1.25, 2.85, mullions=0)
    bay_f = S(0.4, -5.35, 2.6, -5.35); bay_l = S(-0.3, -V, 0.4, -5.35); bay_r = S(2.6, -5.35, 3.3, -V)
    for seg in (bay_f, bay_l, bay_r):
        B.wall(seg[0], seg[1], 3.3, "wall")
        B.strip(seg[0], seg[1], 0, 0.6, "trim", 0.06)
    B.rect(bay_f[0], bay_f[1], 0.5, 1.5, 1.1, 2.8, mullions=1)
    B.rect(bay_l[0], bay_l[1], 0.5, 0.6, 1.2, 2.75, mullions=0)
    B.rect(bay_r[0], bay_r[1], 0.5, 0.6, 1.2, 2.75, mullions=0)
    apex = T(1.5, -4.55)
    ring = [T(-0.45, -V), T(0.3, -5.55), T(2.7, -5.55), T(3.45, -V)]
    for i in range(len(ring) - 1):
        g.triangle("roof", P(ring[i], 3.3), P(ring[i + 1], 3.3), P(apex, 4.05))
    # east rear wall window
    e = faces["east"]
    B.rect(e[0], e[1], 0.5, 0.85, 4.4, 6.1, mullions=0)
    # full-width engaged porch: floor, lattice skirt, columns on piers, roof,
    # centered pediment, balustrade, wide steps
    lbox("trim", -6.95, U0, -V, V, 0.62, 0.78)
    lbox("accent", -6.95, -6.82, -V, V, 0.05, 0.62)  # lattice skirt (dark)
    for v in (-4.25, -2.55, -0.85, 0.85, 2.55, 4.25):
        c = T(-6.72, v)
        lbox("trim", -6.95, -6.5, v - 0.24, v + 0.24, 0.78, 1.55)  # wooden pier
        B.column(c[0], c[1], 1.55, 3.5, r=0.13)
    lbox("roof", -7.15, U0 + 0.1, -V - 0.25, V + 0.25, 3.5, 3.78)
    lbox("trim", -7.15, U0 + 0.1, -V - 0.25, V + 0.25, 3.34, 3.5)  # entablature
    # pediment over center steps, projecting west
    g.triangle("trim", P(T(-7.6, -1.85), 3.78), P(T(-7.6, 1.85), 3.78), P(T(-7.6, 0), 4.85))
    B.roof_quad("roof", (T(-7.45, -1.7), 3.78), (T(-7.45, 0), 4.55),
                (T(-6.2, 0), 4.55), (T(-6.2, -1.7), 3.78))
    B.roof_quad("roof", (T(-7.45, 0), 4.55), (T(-7.45, 1.7), 3.78),
                (T(-6.2, 1.7), 3.78), (T(-6.2, 0), 4.55))
    for v0, v1 in ((-4.25, -1.0), (1.0, 4.25)):  # balustrade, gap at steps
        lbox("trim", -6.85, -6.74, v0, v1, 0.85, 1.32)
    for i in range(4):  # wide concrete steps
        lbox("trim", -8.15 + i * 0.3, -7.85 + i * 0.3, -1.15, 1.15, 0, 0.2 + i * 0.19)
    # hip-roofed rear addition (east) + SE deck/pergola
    add = {"a_s": S(U1, -3.4, 10.2, -3.4), "a_n": S(10.2, 2.8, U1, 2.8),
           "a_e": S(10.2, -3.4, 10.2, 2.8)}
    for seg in add.values():
        B.wall(seg[0], seg[1], 3.1, "wall")
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.06)
    # hip cap over addition in local coords
    ridge_a, ridge_b = T(7.6, -0.3), T(9.4, -0.3)
    corners = [T(U1 - 0.2, -3.65), T(10.45, -3.65), T(10.45, 3.05), T(U1 - 0.2, 3.05)]
    B.roof_quad("roof", (corners[0], 3.1), (corners[1], 3.1), (ridge_b, 5.0), (ridge_a, 5.0))
    B.roof_quad("roof", (corners[2], 3.1), (corners[3], 3.1), (ridge_a, 5.0), (ridge_b, 5.0))
    g.triangle("roof", P(corners[1], 3.1), P(corners[2], 3.1), P(ridge_b, 5.0))
    g.triangle("roof", P(corners[3], 3.1), P(corners[0], 3.1), P(ridge_a, 5.0))
    B.rect(add["a_s"][0], add["a_s"][1], 0.5, 0.9, 1.2, 2.7, mullions=0)
    B.rect(add["a_n"][0], add["a_n"][1], 0.5, 0.9, 1.2, 2.7, mullions=0)
    B.rect(add["a_e"][0], add["a_e"][1], 0.5, 0.9, 1.2, 2.7, mullions=0)
    lbox("trim", U1, 10.4, -6.2, -3.4, 0.45, 0.62)  # deck
    for u, v in [(10.15, -6.0), (10.15, -3.65), (7.0, -6.0)]:
        c = T(u, v); B.column(c[0], c[1], 0.62, 2.85, r=0.11)
    for v in (-6.0, -5.2, -4.4, -3.65):  # pergola beams
        lbox("trim", U1 - 0.1, 10.45, v - 0.07, v + 0.07, 2.85, 3.0)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Caple, W. T., House", GERS, B,
        [0.88, 0.86, 0.80, 1], [0.42, 0.40, 0.38, 1], [0.20, 0.23, 0.26, 1],
        EAVE, RIDGE,
        "Manual bespoke from Section 7 + Photos pp.1,3 viewed. Dutch Colonial Revival: front-facing gambrel (eave 3.55, break 6.1, ridge 8.35 by photo proportion; Overture ML height 5.48/manifest total 7.85 superseded), cross-gambrel dormers N+S, three facade windows over full-width engaged porch with Doric columns on piers, pedimented entablature, balustrade and wide steps, oval-glass door south of center, leaded + cottage windows, south bay window, hip-roofed rear addition with SE deck/pergola, clapboard siding, cast-block foundation. Footprint merges house+porch+addition+deck; parts modeled in footprint orientation, flagged. No generator, no photo textures.",
        texture="clapboard")
