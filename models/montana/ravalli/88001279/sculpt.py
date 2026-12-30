#!/usr/bin/env python3
"""MANUAL bespoke: Blood, Oliver, House (88001279), c.1902, Hamilton.
Read nomination physical description + Photos p.1 (caption p.2, view E/SE,
camera NW). Evidence: prominent 1-1/2 story wood frame transitional Queen
Anne/Colonial Revival; concrete foundation w/ tooled joints simulating
cast concrete blocks; elongated-square plan, hip roof axis perpendicular to
1st St (front W), steep 12/12 gables from main roof; prominent wall dormer
faces 1st St w/ triple 1/1 windows (centre broader); gable bay projects S
toward DeSmet w/ angle bay 1st floor + square bay above, identical gable
bay N; all dormers strong eave returns, broad bargeboard + flat box soffit;
full-width wrap-around front porch on Doric columns, porch roof curves
around N side, tongue-and-groove deck, beadboard ceiling; front door
slightly offset S, half-lite relief panel; front 1/1 tall window + fixed
cottage window w/ stained-glass lite above; 3in clapboard, 1x4 corner trim
classical motif, window trim 1x4 w/ 1x6 cap + cornice molding; weathered
wood shingle roof, metal ridge + ball motif; low deteriorated fire-brick
chimney from roof top. Photo p.1: N side + W front, wall dormer triple
window, N gable bay, wrap porch partly shrub-hidden, picket fence (not
modeled), chimney left of dormer.
FOOTPRINT: Overture rectangle 11.32 (E-W) x 9.34m fits house+porch envelope;
plain rectangle (no porch/bay projections in polygon) - porch and bays
sculpted inside envelope, flagged minor. Heights: Overture ML 7.25m kept as
approx ridge zone; eave 4.7, ridge 8.35, chimney 9.05 by photo proportion
(manifest eave 7.25/total 9.1 reinterpreted, flagged).
Local: u W->E (depth), v S->N (front width). Origin footprint centre.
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
 {'gersId':'de1b2967-1c9d-4b11-8ee9-cf886e51e6ed','version':2,
  'outline':[[-114.1545913,46.2421732],[-114.154738,46.2421656],[-114.154729,46.2420813],[-114.1545823,46.2420888],[-114.1545913,46.2421732]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "88001279", "de1b2967-1c9d-4b11-8ee9-cf886e51e6ed"
EU = (0.997, 0.074); EV = (-0.074, 0.997)
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 4.7, 8.35
def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = T(0.6, 0); g = B.g
    def box_uv(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0 + u1) / 2, (v0 + v1) / 2)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [u1 - u0, h1 - h0, v1 - v0],
              yaw=math.atan2(-EU[1], EU[0]))
    def poly_uv(mat, lst):
        p3 = [P(T(u, v), h) for u, v, h in lst]
        for i in range(1, len(p3) - 1):
            g.triangle(mat, p3[0], p3[i], p3[i + 1])
    def rq(mat, a, b_, c, d):
        g.quad(mat, P(T(a[0], a[1]), a[2]), P(T(b_[0], b_[1]), b_[2]),
               P(T(c[0], c[1]), c[2]), P(T(d[0], d[1]), d[2]), u=4, v=2)
    # main block (porch W + N inside footprint envelope)
    U0, U1, V0, V1 = -3.35, 5.25, -3.85, 3.85
    front, rear = S(U0, V1, U0, V0), S(U1, V0, U1, V1)
    south, north = S(U0, V0, U1, V0), S(U1, V1, U0, V1)
    for seg in (front, rear, south, north):
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.62, "trim", 0.09)          # cast-block foundation
        for h in (0.21, 0.42):
            B.strip(seg[0], seg[1], h, h + 0.04, "accent", 0.1)
        B.strip(seg[0], seg[1], EAVE - 0.32, EAVE, "trim", 0.13)  # boxed eave/frieze
    for u, v in [(U0, V0), (U0, V1), (U1, V0), (U1, V1)]:       # corner trim
        box_uv("trim", u - 0.11, u + 0.11, v - 0.11, v + 0.11, 0.62, EAVE - 0.3)
    # main hip roof, ridge along u
    e = 0.42
    rq("roof", (U0 - e, V0 - e, EAVE), (U1 + e, V0 - e, EAVE), (3.55, 0, RIDGE), (-1.65, 0, RIDGE))
    rq("roof", (U1 + e, V1 + e, EAVE), (U0 - e, V1 + e, EAVE), (-1.65, 0, RIDGE), (3.55, 0, RIDGE))
    poly_uv("roof", [(U1 + e, V0 - e, EAVE), (U1 + e, V1 + e, EAVE), (3.55, 0, RIDGE)])
    poly_uv("roof", [(U0 - e, V1 + e, EAVE), (U0 - e, V0 - e, EAVE), (-1.65, 0, RIDGE)])
    box_uv("accent", -1.7, 3.6, -0.09, 0.09, RIDGE - 0.02, RIDGE + 0.1)  # metal ridge
    for u in (-1.65, 3.55):
        c = T(u, 0); g.sphere("accent", [c[0], RIDGE + 0.22, -c[1]], 0.14)  # ball motif
    # ---- front wall dormer (W), triple window ----
    dv0, dv1 = -0.55, 2.25
    poly_uv("wall", [(U0 - 0.06, dv0, EAVE - 0.3), (U0 - 0.06, dv1, EAVE - 0.3),
                     (U0 - 0.06, dv1, 6.9), (U0 - 0.06, 0.85, 8.4), (U0 - 0.06, dv0, 6.9)])
    rq("roof", (U0 - 0.45, dv0 - 0.35, 6.8), (U0 - 0.45, 0.85, 8.5), (1.2, 0.85, 8.25), (0.4, dv0 - 0.2, 6.45))
    rq("roof", (U0 - 0.45, 0.85, 8.5), (U0 - 0.45, dv1 + 0.35, 6.8), (0.4, dv1 + 0.2, 6.45), (1.2, 0.85, 8.25))
    for v, w in [(0.02, 0.56), (0.85, 0.76), (1.68, 0.56)]:
        B.rect(front[0], front[1], (V1 - v) / (V1 - V0), w, 5.05, 6.65, mullions=0)
    B.disc(front[0], front[1], (V1 - 0.85) / (V1 - V0), 0.42, 7.55, "accent", 0.1, ring=True)
    # ---- N & S gable bays: angle bay below, square bay above ----
    for sgn, seg in [(-1, south), (1, north)]:
        vc = sgn * V1; vo = sgn * 4.62
        # angle (chamfered) ground bay
        poly_uv("wall", [(0.15, vc, 0.62), (0.75, vo, 0.62), (2.55, vo, 0.62), (3.15, vc, 0.62),
                         (3.15, vc, 3.15), (2.55, vo, 3.15), (0.75, vo, 3.15), (0.15, vc, 3.15)])
        # square upper bay
        poly_uv("wall", [(0.55, vo, 3.15), (2.75, vo, 3.15), (2.75, vo, 5.35), (0.55, vo, 5.35)])
        for u in (0.55, 2.75):
            poly_uv("wall", [(u, vc, 3.15), (u, vo, 3.15), (u, vo, 5.35), (u, vc, 5.35)])
        # steep cross gable, ridge along v, eave returns
        poly_uv("wall", [(0.55, vo, 5.35), (2.75, vo, 5.35), (1.65, vo, 8.2)])
        rq("roof", (0.25, vo + sgn * 0.38, 5.3), (1.65, vo + sgn * 0.38, 8.35), (1.65, -sgn * 0.4, 8.15), (0.25, sgn * 1.2, 5.5))
        rq("roof", (1.65, vo + sgn * 0.38, 8.35), (3.05, vo + sgn * 0.38, 5.3), (3.05, sgn * 1.2, 5.5), (1.65, -sgn * 0.4, 8.15))
        B.strip(S(0.35, vo, 2.95, vo)[0], S(0.35, vo, 2.95, vo)[1], 5.12, 5.35, "trim", 0.14)
        # bay windows: ground angle faces + upper square
        outer = S(0.75, vo, 2.55, vo)
        B.rect(outer[0], outer[1], 0.5, 1.05, 1.05, 2.75, mullions=1)
        upper = S(0.55, vo, 2.75, vo)
        B.rect(upper[0], upper[1], 0.5, 1.0, 3.55, 5.0, mullions=1)
        B.disc(upper[0], upper[1], 0.5, 0.4, 6.35, "accent", 0.1, ring=True)
        for (a_, b_) in [((0.15, vc), (0.75, vo)), ((2.55, vo), (3.15, vc))]:
            s2 = S(a_[0], a_[1], b_[0], b_[1])
            B.rect(s2[0], s2[1], 0.5, 0.55, 1.15, 2.65, mullions=0)
    # ---- wrap porch W + N, Doric columns, curved N roof ----
    box_uv("trim", -5.62, U0, -4.62, 4.62, 0.28, 0.5)      # W deck
    box_uv("trim", -5.62, 0.6, 3.85, 4.62, 0.28, 0.5)      # N deck
    # porch roofs: W slope + N slope + chamfered curve corner segments
    rq("roof", (-5.78, -4.78, 3.32), (-5.78, 4.0, 3.32), (U0 + 0.1, 4.0, 3.85), (U0 + 0.1, -4.0, 3.85))
    rq("roof", (-5.0, 4.78, 3.32), (0.75, 4.78, 3.32), (0.75, 3.8, 3.85), (-4.2, 3.8, 3.85))
    rq("roof", (-5.78, 4.0, 3.32), (-5.0, 4.78, 3.32), (-4.2, 3.8, 3.85), (U0 + 0.1, 4.0, 3.85))
    B.strip(S(-5.7, -4.7, -5.7, 4.7)[0], S(-5.7, -4.7, -5.7, 4.7)[1], 3.05, 3.32, "trim", 0.06)
    B.strip(S(-5.7, 4.7, 0.7, 4.7)[0], S(-5.7, 4.7, 0.7, 4.7)[1], 3.05, 3.32, "trim", 0.06)
    cols = [(-5.45, v) for v in (-4.35, -2.2, 0.0, 2.2, 4.35)] + \
           [(u, 4.45) for u in (-3.2, -1.2, 0.45)]
    for u, v in cols:
        c = T(u, v); B.column(c[0], c[1], 0.5, 3.08, r=0.13)
        box_uv("trim", u - 0.2, u + 0.2, v - 0.2, v + 0.2, 0.5, 0.72)  # pedestal
    # front door offset S + tall window + cottage stained-glass window
    B.door(front[0], front[1], (V1 - (-1.55)) / (V1 - V0), w=1.05, h0=0.5, h1=2.85, transom=False)
    B.rect(front[0], front[1], (V1 - 0.35) / (V1 - V0), 0.85, 0.95, 2.95, mullions=0)
    B.rect(front[0], front[1], (V1 - 2.35) / (V1 - V0), 1.15, 1.35, 2.55, mullions=1)
    B.rect(front[0], front[1], (V1 - 2.35) / (V1 - V0), 1.15, 2.62, 3.12, mat="accent", mullions=2)
    B.steps(front[0], front[1], (V1 - (-1.55)) / (V1 - V0), w=1.7, top=0.5, n=3)
    # side/rear windows (inferred regular, bays carry N/S centre)
    for seg, us in [(south, (-2.2, 4.35)), (north, (4.35,))]:
        for u in us:
            t = (u - U0) / (U1 - U0) if seg is south else (U1 - u) / (U1 - U0)
            B.rect(seg[0], seg[1], t, 0.9, 1.15, 2.85, mullions=0)
            B.rect(seg[0], seg[1], t, 0.9, 3.6, 4.65, mullions=0)
    for v in (-2.2, 0, 2.2):
        B.rect(rear[0], rear[1], (v - V0) / (V1 - V0), 0.9, 1.15, 2.85, mullions=0)
    B.door(rear[0], rear[1], 0.5, w=0.95, h0=0.5, h1=2.7, transom=False)
    # fire-brick chimney near ridge (photo, left of dormer = E of centre)
    box_uv("roof", 2.75, 3.45, 0.55, 1.25, 7.3, 9.05)
    box_uv("trim", 2.65, 3.55, 0.45, 1.35, 8.88, 9.05)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Blood, Oliver, House", GERS, B,
      [0.93, 0.89, 0.79, 1], [0.54, 0.49, 0.43, 1], [0.24, 0.30, 0.34, 1], EAVE, 9.05,
      "Manual bespoke from description+Photos p.1 viewed. 1.5-story clapboard Queen Anne, hip roof ridge E-W, front wall dormer triple window, N/S steep cross-gable bays (angle below/square above), wrap porch W+N on Doric columns w/ curved N roof, cast-block foundation, chimney 9.05m. Footprint rectangle envelope kept, porch/bays inside it; ML 7.25m reinterpreted (eave 4.7/ridge 8.35). No generator, no photo textures.",
      texture="clapboard")
