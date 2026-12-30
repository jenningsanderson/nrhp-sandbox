#!/usr/bin/env python3
"""MANUAL bespoke: Bright House, Lewistown (92001766).
Read Section 7, viewed Photos p.1 (north/west elevations caption; front +
gambrel end) and p.3 (front, octagonal bay left, shed dormer right),
captions pp.2,4 (cache-first, no NPS fetch).
Evidence: 1.5-story coursed rock-faced ashlar sandstone Dutch Colonial
Revival, dramatic gambrel roof ridge parallel street, flying/flared eaves
at one-story height front+back, upper gambrel composition shingles, lower
steeper wood shingles, engaged veranda 3 equal bays tapered wood columns
(right bay open to entrance, other two balcony-height enclosed railing),
projecting octagonal bay window flat roof left-of-center above veranda,
shed dormer single double-hung right-of-center, tri-part window
left-of-center first floor, 1-over-1 double-hung, stone beltcourse at sill
level half around, sandstone lintels/sills, oval attic vent each gambrel
end, stucco chimney through back roof, shed-roof carport on NE wall, wood
frame shed addition back on concrete foundation asbestos siding sliding
casements, basement entrance SW elevation, gambrel ends sided (vinyl SW /
wood shingle NE in text compass), outlooker tails under overhangs.
FOOTPRINT FLAG: Overture/OSM rectangle 19.74x9.97m rotated NW-SE is too
long for the photographed house (3 veranda bays); main house sculpted
15.2x9.2m rooted on NW portion, SE remainder as the documented carport,
so bays/door/dormers keep photo proportions. Front = NE long edge,
SE gambrel end right in photo p.1. Overture ML height 4.50m is between
flared eave and gambrel break; eave 3.30, break 5.70, ridge 7.35 by
photo proportion (placeholder total 7.03 close)."""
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
 {'gersId':'ebd85d5d-7ac9-43cb-8e86-1f81708a78bf','version':2,
  'outline':[[-109.432623,47.063692],[-109.432529,47.063755],[-109.432712,47.063882],[-109.432806,47.063819],[-109.432623,47.063692]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "92001766", "ebd85d5d-7ac9-43cb-8e86-1f81708a78bf"
ANG = math.radians(-45); U = (math.cos(ANG), math.sin(ANG)); V = (-math.sin(ANG), math.cos(ANG))
def T(u, v): return [u*U[0]+v*V[0], u*U[1]+v*V[1]]
# local: u NW(-)..SE(+) along ridge, v SW(-)..NE(+) front
U0, U1, V0, V1 = -9.0, 6.2, -4.6, 4.6   # main house 15.2 x 9.2, NW-rooted; door NW bay (photo p.3 right)
EAVE, BREAK, RIDGE = 3.30, 5.70, 7.35

def build():
    pts, _ = footprint(GERS); B = Builder(pts); g = B.g
    def C(u, v): B.c = tuple(T(u, v))
    def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    def box(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=-ANG)
    def quad(mat, a, b, c, d):
        g.quad(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]),
               P(T(c[0], c[1]), c[2]), P(T(d[0], d[1]), d[2]), u=4, v=2)
    def tri(mat, a, b, c):
        g.triangle(mat, P(T(a[0], a[1]), a[2]), P(T(b[0], b[1]), b[2]), P(T(c[0], c[1]), c[2]))
    def poly(mat, outline):  # outline [(u,v,h)] fan
        for i in range(1, len(outline)-1):
            tri(mat, outline[0], outline[i], outline[i+1])
    CU, CV = (U0+U1)/2, 0.0
    # --- stone ground story; front wall recessed behind veranda ---
    C(CU, CV)
    B.wall(*seg(U0, V0, U1, V0), EAVE)                    # back SW
    B.wall(*seg(U1, V0, U1, V1), EAVE)                    # SE end
    B.wall(*seg(U0, V1, U0, V0), EAVE)                    # NW end
    B.wall(*seg(U1, 2.75, U0, 2.75), EAVE)                # front wall behind veranda
    for face in [seg(U0, V0, U1, V0), seg(U1, V0, U1, V1), seg(U0, V1, U0, V0), seg(U1, 2.75, U0, 2.75)]:
        B.strip(*face, 0, 0.45, "trim", 0.06)             # foundation
        B.strip(*face, 0.95, 1.12, "trim", 0.10)          # stone beltcourse at sill level
    # veranda floor + enclosed railing (left two bays) + tapered columns
    box("trim", U0, U1, 2.75, V1+0.15, 0.0, 0.42)
    C(CU, 3.6)
    B.wall(*seg(CU-2.35, V1-0.05, U1-0.15, V1-0.05), 1.45, "trim", 0.42)  # railing, SE 2 bays
    for u in (U0+0.25, CU-2.35, CU+2.75, U1-0.25):
        box("trim", u-0.17, u+0.17, V1-0.32, V1+0.02, 0.42, EAVE-0.12)
        box("trim", u-0.24, u+0.24, V1-0.38, V1+0.08, EAVE-0.30, EAVE-0.08)  # capital
        box("trim", u-0.23, u+0.23, V1-0.37, V1+0.07, 0.42, 0.72)             # base
    # --- gambrel roof: flared lower (wood shingle) + upper (composition) ---
    for s in (1, -1):  # front / back slopes
        quad("accent", (U0-0.45, s*(V1+0.55), EAVE-0.18), (U1+0.45, s*(V1+0.55), EAVE-0.18),
             (U1+0.45, s*2.55, BREAK), (U0-0.45, s*2.55, BREAK))
        quad("roof", (U0-0.45, s*2.55, BREAK), (U1+0.45, s*2.55, BREAK),
             (U1+0.45, 0, RIDGE), (U0-0.45, 0, RIDGE))
        # outlooker tails under front/back overhang
        for i in range(13):
            u = U0 + 0.6 + i*1.18
            box("trim", u-0.06, u+0.06, min(s*(V1+0.45), s*(V1-0.1)), max(s*(V1+0.45), s*(V1-0.1)),
                EAVE-0.38, EAVE-0.22)
    # sided gambrel ends (profile polygon) + oval vents
    for u, sgn in [(U1, 1), (U0, -1)]:
        prof = [(u, -V1, EAVE), (u, V1, EAVE), (u, 2.55, BREAK), (u, 0, RIDGE), (u, -2.55, BREAK)]
        poly("trim", prof if sgn > 0 else prof[::-1])
        C(CU, CV)
        face = seg(u, V0, u, V1) if sgn > 0 else seg(u, V1, u, V0)
        # oval vent: disc scaled by using narrow disc + trim ring disc behind
        B.disc(*face, 0.5, 0.80, 6.55, "trim", 0.10, seg=14)
        B.disc(*face, 0.5, 0.58, 6.55, "accent", 0.14, seg=14)
    # SE end windows (photo p.1): upper 2 tall + narrow, ground small + tall
    C(CU, CV); SE = seg(U0, V1, U0, V0)  # NW end detailed (photo p.1)
    for t, w, h0, h1 in [(0.30, 0.85, 3.9, 5.6), (0.52, 0.45, 3.7, 5.0), (0.74, 0.85, 3.9, 5.6),
                         (0.32, 0.80, 1.25, 2.05), (0.68, 0.75, 0.45, 2.35), (0.88, 0.55, 1.15, 1.95)]:
        B.rect(*SE, t, w, h0, h1, "accent", True, 1)
    NW = seg(U1, V0, U1, V1)  # SE end simpler
    for t in (0.32, 0.68):
        B.rect(*NW, t, 0.85, 3.9, 5.6, "accent", True, 1)
        B.rect(*NW, t, 0.85, 1.15, 2.45, "accent", True, 1)
    # --- front ground: tri-part left-of-center, door right bay ---
    C(CU, 0); F = seg(U1, 2.75, U0, 2.75)   # t: 0 at SE(right in photo) .. 1 NW(left)
    def ft(u): return (U1-u)/(U1-U0)
    B.rect(*F, ft(CU+2.6), 2.35, 1.05, 2.75, "accent", True, 2)   # tri-part, SE of center
    B.rect(*F, ft(CU-0.6), 0.95, 1.05, 2.60, "accent", True, 1)
    B.door(*F, ft(CU-5.1), w=1.05, h0=0.42, h1=2.55, transom=True)
    B.steps(*seg(CU-6.1, V1+0.1, CU-4.1, V1+0.1), 0.5, w=1.9, top=0.42, n=2)
    # back: windows + basement entrance + shed addition
    BK = seg(U0, V0, U1, V0)
    for u in (U0+2.2, CU-1.0, CU+3.4):
        B.rect(*BK, (u-U0)/(U1-U0), 0.95, 1.05, 2.60, "accent", True, 1)
    B.door(*BK, (U1-1.6-U0)/(U1-U0), w=0.95, h0=0.05, h1=2.15, transom=False)
    box("trim", CU-4.6, CU-0.4, V0-0.75, V0+0.05, 0, 2.55)        # back shed addition
    quad("roof", (CU-4.85, V0-0.95, 2.45), (CU-0.15, V0-0.95, 2.45),
         (CU-0.15, V0+0.25, 3.05), (CU-4.85, V0+0.25, 3.05))
    C(CU-2.5, V0-0.4)
    for t in (0.3, 0.7):  # sliding casements
        B.rect(*seg(CU-4.6, V0-0.75, CU-0.4, V0-0.75), t, 1.15, 1.05, 2.15, "accent", True, 1)
    # --- octagonal bay window left-of-center, flat roof (photo p.3) ---
    bu = CU+2.6
    # projecting bay volume through lower gambrel slope
    box("trim", bu-1.05, bu+1.05, 2.45, 4.05, EAVE+0.55, 5.85)
    for du, dv, wdt in [(0, 4.05, 1.25)]:
        C(bu, 3.2)
        B.rect(*seg(bu+1.05, dv, bu-1.05, dv), 0.5, wdt, 4.05, 5.55, "accent", True, 1)
    for sgn in (1, -1):  # angled side lights
        C(bu, 3.2)
        B.rect(*seg(bu+sgn*1.05, 4.05, bu+sgn*1.45, 3.15), 0.5, 0.62, 4.05, 5.55, "accent", True, 0)
        quad("trim", (bu+sgn*1.05, 2.45, EAVE+0.55), (bu+sgn*1.45, 3.15, EAVE+0.55),
             (bu+sgn*1.45, 3.15, 5.85), (bu+sgn*1.05, 2.45, 5.85))
    box("roof", bu-1.55, bu+1.55, 2.30, 4.30, 5.85, 6.05)         # flat roof cap
    # --- shed dormer right-of-center, single double-hung ---
    du = CU-2.9
    box("trim", du-0.75, du+0.75, 2.70, 4.15, 3.95, 5.95)
    C(du, 3.4)
    B.rect(*seg(du+0.75, 4.15, du-0.75, 4.15), 0.5, 0.95, 4.25, 5.70, "accent", True, 1)
    quad("roof", (du-0.95, 4.45, 5.80), (du+0.95, 4.45, 5.80),
         (du+0.95, 2.35, 6.55), (du-0.95, 2.35, 6.55))            # shed roof = upper slope projection
    # back dormer inferred single
    box("trim", CU-2.3, CU-0.8, -4.15, -2.70, 3.95, 5.95)
    C(CU-1.55, -3.4)
    B.rect(*seg(CU-2.3, -4.15, CU-0.8, -4.15), 0.5, 0.95, 4.25, 5.70, "accent", True, 1)
    quad("roof", (CU-0.6, -4.45, 5.80), (CU-2.5, -4.45, 5.80),
         (CU-2.5, -2.35, 6.55), (CU-0.6, -2.35, 6.55))
    # stucco chimney through back roof near ridge (photo p.1)
    box("trim", CU-4.65, CU-3.9, -1.15, -0.40, 6.2, 8.15)
    box("trim", CU-4.73, CU-3.82, -1.23, -0.32, 7.95, 8.18)
    # --- carport NW remainder of footprint (documented NE wall carport) ---
    for u, v in [(9.55, -0.6), (9.55, -3.6), (6.55, -0.6)]:
        box("trim", u-0.11, u+0.11, v-0.11, v+0.11, 0, 2.75)
    quad("roof", (9.85, -4.2, 2.95), (9.85, -0.2, 2.95), (6.15, -0.2, 3.35), (6.15, -4.2, 3.35))
    return B

def main():
    B = build()
    write_model(REF, "Bright House", GERS, B,
                [0.78, 0.70, 0.56, 1], [0.46, 0.43, 0.39, 1], [0.23, 0.20, 0.18, 1],
                EAVE, RIDGE,
                "Manual bespoke from NRHP Section 7 and Photos pp.1,3 viewed; ashlar sandstone, "
                "gambrel eave 3.30m break 5.70m ridge 7.35m photo proportion (Overture ML 4.50m). "
                "FOOTPRINT FLAG: 19.74m OSM rectangle too long; house 15.2m + SE carport. "
                "No generic generator, no photo textures.",
                texture="ashlar")

if __name__ == "__main__":
    main()
