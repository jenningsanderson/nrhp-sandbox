#!/usr/bin/env python3
"""MANUAL bespoke: DeNayer House (94000782), 327 Main, Stevensville.
Read S7 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12: NE/SE/East/NE/
South&East elevations, 1988/1994 + c.1915 parade).
Evidence: 2-story frame transitional Queen Anne/Colonial Revival, modified
cross plan main axis E-W, medium-pitched combination hipped+gabled wood-shingle
roof, clapboard, cornerboards with entablatures at eaves; principal facade
east to Main St; gabled windowless wall dormer (imbricated shingles) north side
of roof facing east (pp.7,9: centred over east facade); 1990 porch spans entire
east facade and wraps SE+NE corners, round columns, hipped porch roof with
small gablet over entrance (south half, p.7), bay window beneath porch roof on
north half; 1/1 double-hung, molded heads; chimneys centre of east wing and
centre interior west wall of N-S axis; cross gables facing north (p.7 right)
and south (p.9 left); lower rear-west addition (p.9 left).
East upper: 2 tall windows flanking dormer axis (p.7). North upper: 1 window
in gable wing + 1 east (p.7). South upper: gable-wing window + 2 + 2 east (p.9).
FOOTPRINT: Overture polygon ~20x12m rotated, provisional/low-confidence match;
house+porch ~11m wide x 13m deep fits its east/south/north edges, irregular
west tail likely rear addition/outbuilding merged - modelled as lower rear
addition only, west tail not filled (flagged).
Heights: eave 6.3m (Overture 6.29), ridge 8.7m (manifest total 8.65).
Local: u north along east front, v west inward. Porch front v=0, facade v=2.1.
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
 {'gersId':'68851cde-3558-42b9-b88d-fdd70b4ab81f','version':2,
  'outline':[[-114.0941049,46.508888],[-114.0941978,46.508901],[-114.0942015,46.5088885],[-114.0942559,46.5088961],[-114.0942665,46.5088602],[-114.0942883,46.5088633],[-114.0942951,46.50884],[-114.094269,46.5088363],[-114.0942711,46.5088291],[-114.0942197,46.5088219],[-114.0942232,46.5088101],[-114.0940622,46.5087876],[-114.0940323,46.5088889],[-114.0941018,46.5088986],[-114.0941049,46.508888]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000782", "68851cde-3558-42b9-b88d-fdd70b4ab81f"
EU = (0.20, 0.98); EV = (-0.98, 0.20); ORIGIN = (7.2, -0.6)
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 6.3, 8.7
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = tuple(T(0, 7))
    yaw = math.atan2(-EU[1], EU[0])
    def ubox(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [w, h1 - h0, d], yaw=yaw)
    # main block u[-5.5,5.5] v[2.1,13]; cross wings N/S at v[7,13] project to u=+-6.3
    f = S(-5.5, 2.1, 5.5, 2.1); B.wall(f[0], f[1], EAVE, "wall")
    n1 = S(5.5, 2.1, 5.5, 7); n2 = S(5.5, 7, 6.3, 7); n3 = S(6.3, 7, 6.3, 13)
    s1 = S(-5.5, 7, -5.5, 2.1); s2 = S(-6.3, 7, -5.5, 7); s3 = S(-6.3, 13, -6.3, 7)
    r = S(-6.3, 13, 6.3, 13)
    for seg in (n1, n2, n3, s1, s2, s3, r):
        B.wall(seg[0], seg[1], EAVE, "wall")
    for seg in (f, n1, n3, s1, s3, r):  # cornerboard entablature band at eaves + water table
        B.strip(seg[0], seg[1], EAVE - 0.42, EAVE, "trim", 0.09)
        B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.06)
    # combination roof: main hip over u[-5.9,5.9] v[1.7,13.4], ridge along v at u=0
    B.roof_quad("roof", (T(5.9, 1.7), EAVE), (T(5.9, 13.4), EAVE), (T(0, 10.6), RIDGE), (T(0, 4.6), RIDGE))
    B.roof_quad("roof", (T(-5.9, 13.4), EAVE), (T(-5.9, 1.7), EAVE), (T(0, 4.6), RIDGE), (T(0, 10.6), RIDGE))
    g.triangle("roof", P(T(-5.9, 1.7), EAVE), P(T(5.9, 1.7), EAVE), P(T(0, 4.6), RIDGE))   # east hip
    g.triangle("roof", P(T(5.9, 13.4), EAVE), P(T(-5.9, 13.4), EAVE), P(T(0, 10.6), RIDGE)) # west hip
    # cross gables N and S over wings v[7,13]: ridge along u, gable face at u=+-6.3
    for sgn in (1, -1):
        uo, ui = sgn * 6.6, sgn * 0.5
        B.roof_quad("roof", (T(uo, 6.7), EAVE), (T(ui, 6.7), EAVE + 0.9), (T(ui, 10), RIDGE - 0.15), (T(uo, 10), RIDGE - 0.55))
        B.roof_quad("roof", (T(ui, 13.3), EAVE + 0.9), (T(uo, 13.3), EAVE), (T(uo, 10), RIDGE - 0.55), (T(ui, 10), RIDGE - 0.15))
        g.triangle("wall", P(T(sgn * 6.3, 7), EAVE), P(T(sgn * 6.3, 13), EAVE), P(T(sgn * 6.3, 10), RIDGE - 0.55))
        B.disc(S(sgn * 6.3, 7, sgn * 6.3, 13)[0], S(sgn * 6.3, 7, sgn * 6.3, 13)[1], 0.5, 0.55, EAVE + 0.95, "trim", ring=True)
    # east windowless wall dormer: gabled, imbricated shingles (roof mat face), u[-1.9,1.9]
    for seg in [S(-1.9, 2.1, -1.9, 4.4), S(1.9, 4.4, 1.9, 2.1)]:
        B.wall(seg[0], seg[1], EAVE + 0.75, "wall", EAVE - 0.2, 0)
    g.triangle("wall", P(T(-2.3, 1.85), EAVE - 0.15), P(T(2.3, 1.85), EAVE - 0.15), P(T(0, 1.85), RIDGE - 0.05))
    B.roof_quad("roof", (T(-2.55, 1.7), EAVE - 0.1), (T(0, 1.7), RIDGE + 0.05), (T(0, 4.8), RIDGE - 0.3), (T(-2.55, 4.8), EAVE + 0.5))
    B.roof_quad("roof", (T(0, 1.7), RIDGE + 0.05), (T(2.55, 1.7), EAVE - 0.1), (T(2.55, 4.8), EAVE + 0.5), (T(0, 4.8), RIDGE - 0.3))
    # chimneys: centre east wing + interior west wall N-S axis
    ubox(0, 5.6, 0.7, 0.7, RIDGE - 1.2, RIDGE + 0.7, "roof")
    ubox(-1.5, 11.5, 0.7, 0.7, RIDGE - 1.4, RIDGE + 0.55, "roof")
    # --- wraparound porch: east full width + N/S corner returns, hipped roof
    for i in range(7):  # east columns
        u = -5.5 + i * (11 / 6); c = T(u, 0.15)
        B.column(c[0], c[1], 0.25, 3.15, r=0.11, mat="trim")
    for sgn in (1, -1):
        for v in (1.6, 3.4):
            c = T(sgn * 5.9, v); B.column(c[0], c[1], 0.25, 3.15, r=0.11, mat="trim")
    ubox(0, 1.05, 12.3, 2.5, 0, 0.25, "trim")                       # porch deck
    for sgn in (1, -1):
        ubox(sgn * 5.75, 2.6, 0.9, 3.6, 0, 0.25, "trim")
    # porch roof: east slope + corner hips + returns
    B.roof_quad("roof", (T(-6.1, -0.35), 3.35), (T(6.1, -0.35), 3.35), (T(5.5, 2.3), 4.35), (T(-5.5, 2.3), 4.35))
    for sgn in (1, -1):
        B.roof_quad("roof", (T(sgn * 6.1, -0.35), 3.35), (T(sgn * 6.35, 4.0), 3.35),
                    (T(sgn * 5.5, 4.2), 4.3), (T(sgn * 5.5, 2.3), 4.35))
        B.strip(S(sgn * 6.1, -0.35, sgn * 6.1, 4.0)[0], S(sgn * 6.1, -0.35, sgn * 6.1, 4.0)[1], 3.12, 3.35, "trim", 0.05)
    B.strip(S(-6.1, -0.35, 6.1, -0.35)[0], S(-6.1, -0.35, 6.1, -0.35)[1], 3.12, 3.35, "trim", 0.05)
    # small gablet over entrance (south half east, p.7)
    g.triangle("wall", P(T(-4.3, -0.4), 3.35), P(T(-1.9, -0.4), 3.35), P(T(-3.1, -0.4), 4.25))
    B.roof_quad("roof", (T(-4.45, -0.5), 3.3), (T(-3.1, -0.5), 4.3), (T(-3.1, 1.6), 4.45), (T(-4.45, 1.6), 3.75))
    B.roof_quad("roof", (T(-3.1, -0.5), 4.3), (T(-1.75, -0.5), 3.3), (T(-1.75, 1.6), 3.75), (T(-3.1, 1.6), 4.45))
    B.steps(S(-5.5, 0, 5.5, 0)[0], S(-5.5, 0, 5.5, 0)[1], ( -3.1 + 5.5) / 11, w=1.8, top=0.25, n=2)
    def atf(u): return (u + 5.5) / 11
    # east facade: upper 2 tall windows; ground door south, bay window north half
    for u in (-2.9, 2.9):
        B.rect(f[0], f[1], atf(u), 1.0, 4.15, 6.0, mullions=0)
    B.door(f[0], f[1], atf(-3.1), w=1.05, h0=0.25, h1=2.75, transom=True)
    B.rect(f[0], f[1], atf(-0.6), 1.1, 0.85, 2.75, mullions=0)
    # bay window north half under porch: 3-sided projection
    ubox(2.9, 1.75, 2.6, 0.75, 0.25, 3.1, "wall")
    bf = S(1.6, 1.35, 4.2, 1.35)
    for u in (2.15, 2.9, 3.65):
        B.rect(bf[0], bf[1], (u - 1.6) / 2.6, 0.62, 0.8, 2.8, mullions=0)
    # north elevations: gable wing window + east part (p.7); ground windows
    B.rect(n3[0], n3[1], 0.5, 0.95, 4.15, 5.95, mullions=0)
    B.rect(n3[0], n3[1], 0.5, 0.95, 0.9, 2.75, mullions=0)
    B.rect(n1[0], n1[1], 0.45, 0.9, 4.15, 5.9, mullions=0)
    # south elevations (p.9): gable wing + 2 upper mid + east pair handled on s1
    B.rect(s3[0], s3[1], 0.5, 0.95, 4.15, 5.95, mullions=0)
    B.rect(s3[0], s3[1], 0.28, 0.9, 0.9, 2.75, mullions=0)
    B.rect(s3[0], s3[1], 0.72, 0.9, 0.9, 2.75, mullions=0)
    # south wall of east wing is s1 segment v[7..2.1]; windows along it
    B.rect(s1[0], s1[1], 0.35, 0.9, 4.15, 5.9, mullions=0)
    B.rect(s1[0], s1[1], 0.75, 0.9, 4.15, 5.9, mullions=0)
    # rear west: regular windows + door; lower rear addition
    for u in (-4.2, -1.4, 1.4, 4.2):
        B.rect(r[0], r[1], (6.3 - u) / 12.6, 0.95, 4.1, 5.9, mullions=0)
        B.rect(r[0], r[1], (6.3 - u) / 12.6, 0.95, 0.9, 2.75, mullions=0)
    for seg in [S(-5.5, 13, -5.5, 16.2), S(-5.5, 16.2, -1.5, 16.2), S(-1.5, 16.2, -1.5, 13)]:
        B.wall(seg[0], seg[1], 3.4, "wall")
    B.roof_quad("roof", (T(-5.8, 12.9), 3.4), (T(-5.8, 16.5), 3.4), (T(-3.5, 16.5), 4.7), (T(-3.5, 12.9), 4.7))
    B.roof_quad("roof", (T(-3.5, 12.9), 4.7), (T(-3.5, 16.5), 4.7), (T(-1.2, 16.5), 3.4), (T(-1.2, 12.9), 3.4))
    g.triangle("wall", P(T(-5.5, 16.2), 3.4), P(T(-1.5, 16.2), 3.4), P(T(-3.5, 16.2), 4.7))
    B.door(S(-5.5, 16.2, -1.5, 16.2)[0], S(-5.5, 16.2, -1.5, 16.2)[1], 0.5, w=0.95, h0=0.1, h1=2.4, transom=False)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "DeNayer House", GERS, B,
      [0.88, 0.86, 0.80, 1], [0.30, 0.28, 0.26, 1], [0.15, 0.18, 0.21, 1], EAVE, RIDGE,
      "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. White clapboard cross-plan, hipped+gabled shingle roof eave 6.3m ridge 8.7m, windowless imbricated wall dormer east, N/S cross gables, wraparound porch round columns + entrance gablet, bay window north half, 2 chimneys, lower rear addition. Footprint provisional, west tail merged (flagged). No generator, no photo textures.",
      texture="clapboard")
