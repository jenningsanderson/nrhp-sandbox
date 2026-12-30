#!/usr/bin/env python3
"""MANUAL bespoke: Anderson, Herman and Hannah, House (90000084), Forsyth,
209 S. 7th Ave. Read nomination Section 7 + Photos PDF p.1 (N+W corner,
snow), cache-first, no NPS fetch.
Colonial Revival/Queen Anne: 2-story wood frame, cross-gable roof,
1-1/2 story gabled addition east (1910/1920 Sanborn) with longer roof
surface, clapboard walls, diamond-pattern wood-shingle gable ends,
asphalt shingles, concrete foundation, large shed-roofed porch along
much of north and west elevations (wood floor, partial solid
balustrade, simple Tuscan columns), single-story octagonal bay just
east of porch on north, prominent 2-story cutaway bay south with
historic bracketing near it, small 1-story hip-roof rear-porch addition
east facade, mostly 1/1 double-hung, 2 large cottage windows first
floor, small coloured-glass casements in gable ends, painted white with
green trim. Photo p.1: front cross-gable with paired upper windows +
attic casement, west gable end, porch wrapping corner with solid
balustrade on west return, octagonal bay + lower east addition left.
FOOTPRINT MISMATCH (provisional, low confidence): Overture polygon
17.7 long x 8.7 deep + 7.3x5.2 south protrusion; porch/bays not in
polygon, south protrusion larger than cutaway bay (may merge garage/
yard). Sculpted main+addition on footprint axis 30deg, porch proud
north/west, cutaway bay inside protrusion, flagged. Eave 5.6 (Overture
5.57), ridge 8.6 photo-ratio. Green trim: accent material only (shared
trim is cream) -- noted gap."""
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
 {'gersId':'eda07fc5-7d3b-4af4-b163-3669acf0da41','version':2,
  'outline':[[-106.6796758,46.2625802],[-106.6796188,46.2625133],[-106.6795483,46.262542],[-106.6795137,46.2625014],[-106.6794317,46.2625348],[-106.6794632,46.2625718],[-106.6794173,46.2625905],[-106.6794773,46.262661],[-106.6796758,46.2625802]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "90000084", "eda07fc5-7d3b-4af4-b163-3669acf0da41"
ANG = math.radians(30)  # u NE (east), v NW (north front +v, west -u)
def T(u, v): return [u*math.cos(ANG)-v*math.sin(ANG), u*math.sin(ANG)+v*math.cos(ANG)]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def centre(u, v): B.c = tuple(T(u, v))
    def walls(u0, u1, v0, v1, h, mat="wall", h0=0.0):
        centre((u0+u1)/2, (v0+v1)/2)
        for a, bb in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(a, bb, h, mat, h0, 0)
    def box(mat, u, v, hc, su, sh, sv):
        p = T(u, v); g.box(mat, [p[0], hc, -p[1]], [su, sh, sv], yaw=-ANG)
    def gable_u(u0, u1, v0, v1, eave, ridge, mat="roof", gmat="trim"):
        # ridge along u at v mid; gable triangles at u ends (shingle = trim)
        vm = (v0+v1)/2; ov = 0.45
        B.roof_quad(mat, (T(u0-ov, v0-ov), eave), (T(u1+ov, v0-ov), eave),
                    (T(u1+ov, vm), ridge), (T(u0-ov, vm), ridge))
        B.roof_quad(mat, (T(u1+ov, v1+ov), eave), (T(u0-ov, v1+ov), eave),
                    (T(u0-ov, vm), ridge), (T(u1+ov, vm), ridge))
        for u in (u0, u1):
            g.triangle(gmat, P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), ridge-0.06))
    def gable_v(u0, u1, v0, v1, eave, ridge, gmat="trim"):
        um = (u0+u1)/2; ov = 0.45
        B.roof_quad("roof", (T(u0-ov, v0-ov), eave), (T(u0-ov, v1+ov), eave),
                    (T(um, v1+ov), ridge), (T(um, v0-ov), ridge))
        B.roof_quad("roof", (T(u1+ov, v1+ov), eave), (T(u1+ov, v0-ov), eave),
                    (T(um, v0-ov), ridge), (T(um, v1+ov), ridge))
        for v in (v0, v1):
            g.triangle(gmat, P(T(u0, v), eave), P(T(u1, v), eave), P(T(um, v), ridge-0.06))

    # main 2-story west block + 1.5-story east addition
    MU0, MU1, V0, V1 = -8.9, 1.6, -2.9, 5.7
    AU0, AU1, AV1 = 1.6, 8.5, 4.3
    EAVE, RIDGE = 5.6, 8.6
    walls(MU0, MU1, V0, V1, EAVE, "wall")
    walls(AU0, AU1, V0, AV1, 3.7, "wall")
    centre(-3.6, 1.4)
    for a, bb in [S(MU0, V0, MU1, V0), S(MU1, V0, MU1, V1), S(MU1, V1, MU0, V1), S(MU0, V1, MU0, V0)]:
        B.strip(a, bb, 0, 0.5, "roof", 0.07)
        B.strip(a, bb, EAVE-0.3, EAVE, "accent", 0.1)   # green frieze
    centre(5, 0.7)
    for a, bb in [S(AU0, V0, AU1, V0), S(AU1, V0, AU1, AV1), S(AU1, AV1, AU0, AV1)]:
        B.strip(a, bb, 0, 0.5, "roof", 0.07)
    # cross-gable: main ridge along u, front cross gable over west-centre
    gable_u(MU0, MU1, V0, V1, EAVE, RIDGE)
    gable_v(-7.6, -2.2, 0.2, V1, EAVE, 8.35)
    # east addition longer roof surface, ridge along u, lower
    gable_u(AU0, AU1, V0, AV1, 3.7, 6.55)
    box("wall", -4.9, 1.4, 8.75, 0.7, 1.6, 0.7)  # chimney at crossing (photo)
    box("accent", -4.9, 1.4, 9.62, 0.9, 0.2, 0.9)
    # gable-end coloured-glass casements + diamond shingle suggestion
    centre(-3.6, 1.4); a, bb = S(MU0, V1, MU0, V0)   # west gable
    B.rect(a, bb, 0.5, 0.65, 6.55, 7.45)
    for v in (0.2, 2.6):
        B.rect(a, bb, (V1-v)/(V1-V0), 0.9, 3.8, 5.25, mullions=1)
        B.rect(a, bb, (V1-v)/(V1-V0), 0.95, 1.25, 2.9, mullions=1)
    centre(-4.9, 3); a, bb = S(-2.2, V1, -7.6, V1)   # front cross-gable face
    B.rect(a, bb, 0.5, 0.65, 6.6, 7.5)
    for du in (-0.62, 0.62):                          # paired upper (photo)
        B.rect(a, bb, 0.5-du/5.4, 0.92, 3.8, 5.3, mullions=1)
    B.rect(a, bb, 0.16, 0.7, 3.95, 5.1)
    centre(5, 0.7); a, bb = S(AU1, V0, AU1, AV1)     # east gable end
    B.rect(a, bb, 0.5, 0.6, 4.7, 5.55)
    B.rect(a, bb, 0.5, 0.95, 1.3, 2.95, mullions=1)
    # north front ground: cottage windows + doors behind porch
    centre(-3.6, 1.4); a, bb = S(MU1, V1, MU0, V1)
    def tf(u): return (MU1-u)/(MU1-MU0)
    B.rect(a, bb, tf(-6.2), 1.6, 1.15, 2.95, mullions=2)  # cottage window
    B.rect(a, bb, tf(-3.4), 1.5, 1.15, 2.95, mullions=2)
    B.door(a, bb, tf(-0.6), w=1.0, h0=0.55, h1=2.7, transom=False)
    B.rect(a, bb, tf(0.9), 0.85, 3.85, 5.25, mullions=1)
    B.rect(a, bb, tf(-8.0), 0.85, 3.85, 5.25, mullions=1)
    # addition north windows
    centre(5, 0.7); a, bb = S(AU1, AV1, AU0, AV1)
    for u in (3.4, 5.6, 7.5):
        B.rect(a, bb, (AU1-u)/(AU1-AU0), 0.9, 1.3, 2.9, mullions=1)
    B.rect(a, bb, (AU1-5.6)/(AU1-AU0), 0.8, 3.95, 5.15, mullions=1)
    # ---- shed porch north + west, Tuscan columns, solid balustrade ----
    # north porch roof
    B.roof_quad("roof", (T(MU0-2.35, 8.05), 3.25), (T(1.15, 8.05), 3.25),
                (T(1.15, V1-0.2), 3.95), (T(MU0-2.35, V1-0.2), 3.95))
    # west porch roof
    B.roof_quad("roof", (T(MU0-2.35, -0.6), 3.25), (T(MU0-2.35, 8.05), 3.25),
                (T(MU0+0.2, 8.05), 3.95), (T(MU0+0.2, -0.6), 3.95))
    box("trim", (MU0+1.15)/2-1.1, 7.95, 3.18, 12.6, 0.22, 0.3)  # porch fascia
    for u in (-11.0, -8.6, -6.1, -3.6, -1.1, 0.95):
        p = T(u, 7.8); B.column(p[0], p[1], 0.55, 3.15, r=0.13)
    for v in (5.6, 3.4, 1.2, -0.4):
        p = T(-11.0, v); B.column(p[0], p[1], 0.55, 3.15, r=0.13)
    # solid balustrade: west return full + north east section (photo)
    box("wall", -11.05, 3.6, 0.62, 0.28, 1.25, 8.6)
    box("accent", -11.05, 3.6, 1.3, 0.4, 0.14, 8.6)
    box("wall", -0.1, 7.9, 0.62, 2.3, 1.25, 0.28)
    box("accent", -0.1, 7.9, 1.3, 2.3, 0.14, 0.4)
    box("trim", -4.9, 6.85, 0.2, 12.4, 0.4, 2.5)   # porch floor/base
    box("trim", -10.0, 3.6, 0.2, 2.3, 0.4, 8.8)
    centre(-3.6, 6.8); a, bb = S(1.15, 8.05, MU0-2.35, 8.05)
    B.steps(a, bb, (1.15+6.2)/12.4, w=1.7, top=0.55, n=3)
    # ---- octagonal bay north, east of porch ----
    bu, bv = 2.85, 5.55
    for k in range(8):
        ang0 = math.radians(22.5 + k*45); ang1 = math.radians(22.5 + (k+1)*45)
        p0 = T(bu+1.45*math.cos(ang0), bv+1.45*math.sin(ang0))
        p1 = T(bu+1.45*math.cos(ang1), bv+1.45*math.sin(ang1))
        centre(bu, bv); B.wall(p0, p1, 3.05, "wall", 0, 0)
        if k in (1, 2, 3):
            B.rect(p0, p1, 0.5, 0.78, 1.2, 2.75, mullions=1)
    for k in range(8):
        ang0 = math.radians(22.5 + k*45); ang1 = math.radians(22.5 + (k+1)*45)
        p0 = T(bu+1.65*math.cos(ang0), bv+1.65*math.sin(ang0))
        p1 = T(bu+1.65*math.cos(ang1), bv+1.65*math.sin(ang1))
        g.triangle("roof", P(p0, 3.12), P(p1, 3.12), P(T(bu, bv), 3.95))
    # ---- south 2-story cutaway bay (inside footprint protrusion) ----
    walls(-1.6, 3.1, -5.7, V0, EAVE, "wall")
    # chamfered corners suggestion: angled window faces
    centre(0.75, -4.3); a, bb = S(-1.6, -5.7, 3.1, -5.7)
    for u in (-0.7, 0.75, 2.2):
        B.rect(a, bb, (u+1.6)/4.7, 0.92, 1.25, 2.95, mullions=1)
        B.rect(a, bb, (u+1.6)/4.7, 0.92, 3.85, 5.3, mullions=1)
    gable_u(-1.6, 3.1, -5.7, V0, EAVE, 7.25)
    for sgn, uu in [(-1, -1.6), (1, 3.1)]:  # bracketing near bay
        centre(0.75, -4.3)
        a, bb = S(uu, V0, uu, -5.7) if sgn > 0 else S(uu, -5.7, uu, V0)
        for t in (0.25, 0.75):
            B.poly(a, bb, t, 0.16, [(-.5, 5.0), (.5, 5.0), (.5, 5.62), (-.5, 5.62)], "accent", 0.3)
        B.rect(a, bb, 0.5, 0.85, 1.25, 2.95, mullions=1)
        B.rect(a, bb, 0.5, 0.85, 3.85, 5.3, mullions=1)
    # south wall remaining + east hip rear-porch addition
    centre(-3.6, 1.4); a, bb = S(MU0, V0, -1.6, V0)
    for u in (-7.2, -4.6):
        B.rect(a, bb, (u-MU0)/7.3, 0.92, 1.25, 2.95, mullions=1)
        B.rect(a, bb, (u-MU0)/7.3, 0.92, 3.85, 5.3, mullions=1)
    walls(8.5, 10.3, -1.8, 1.6, 2.95, "wall")
    # hip cap east addition
    B.roof_quad("roof", (T(10.55, -2.05), 3.0), (T(10.55, 1.85), 3.0),
                (T(9.4, 1.0), 3.85), (T(9.4, -1.2), 3.85))
    B.roof_quad("roof", (T(8.3, 1.85), 3.0), (T(10.55, 1.85), 3.0),
                (T(9.4, 1.0), 3.85), (T(8.3, 1.0), 3.85))
    B.roof_quad("roof", (T(10.55, -2.05), 3.0), (T(8.3, -2.05), 3.0),
                (T(8.3, -1.2), 3.85), (T(9.4, -1.2), 3.85))
    centre(9.4, -0.1); a, bb = S(10.3, -1.8, 10.3, 1.6)
    B.door(a, bb, 0.5, w=0.95, h0=0.5, h1=2.6, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Anderson, Herman and Hannah, House", GERS, B,
        [0.93, 0.92, 0.88, 1], [0.34, 0.32, 0.31, 1], [0.17, 0.27, 0.23, 1],
        5.6, 9.72,
        "Manual bespoke Section7+Photo p.1: white clapboard 2-story cross-gable Queen Anne/Colonial Revival, diamond-shingle gable ends w/ coloured casements, 1.5-story east gabled addition, shed porch N+W w/ Tuscan columns + partial solid balustrade, octagonal bay N, 2-story cutaway bay S, hip rear-porch addition E, green accent trim. FOOTPRINT MISMATCH provisional: porch proud of polygon, south protrusion oversize. No generator/photo textures.",
        texture="clapboard")
