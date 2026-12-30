#!/usr/bin/env python3
"""MANUAL bespoke model: McMannamy House (94000902), Kalispell.

Read Section 7 + Photos PDF pp.1-22 (photos odd, captions even).
Evidence: "one-story front-gabled Colonial Revival-style residence with a
full-width front porch with Palladian window above, a multi-paned leaded
glass window on the front elevation, a bay window on the south, and hipped
dormers on the north and south. There is another porch towards the rear of
the house facing south that has turned porch supports. The roof ... is
covered with composition shingles, and the siding is clapboard (the porch
supports are also sheathed in clapboard). The windows are one-over-one-light
wooden double-hung units. There is a brick chimney in the center."
Photos: p.19 east front (shingled gable, Palladian center+sidelights,
3 square clapboard porch piers, door south, leaded window north, lattice
skirt); p.21 SE (south bay, hipped dormer); p.17 NE (north dormer);
p.5 NW rear gable; p.7 SW.
FOOTPRINT PARTIAL: GERS polygon 13.76x7.24 m, long axis 12.5 deg, is the
main house at 1020 5th Ave W only. Listing also includes rentals 1004,
1020-1/2 5th Ave W, 508/516 10th St W, garage (pp.1,3,9,11,13) and
noncontributing 1012 (p.15) -- separate buildings, NOT fabricated here.
Local u=east-ish along ridge (front +u), v=north. No generator/photo tex.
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
from manual_lib import Builder, footprint, P, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'e8e76151-85a8-4e1c-8262-05d035c2d91a','version':2,
  'outline':[[-114.317818,48.187208],[-114.317797,48.187144],[-114.317616,48.187171],[-114.317637,48.187235],[-114.317818,48.187208]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "94000902", "e8e76151-85a8-4e1c-8262-05d035c2d91a"
A = math.radians(12.5)
U, V = (math.cos(A), math.sin(A)), (-math.sin(A), math.cos(A))
EAVE, RIDGE = 3.55, 6.35

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def L(u, v): return [u * U[0] + v * V[0], u * U[1] + v * V[1]]
    def face(u0, v0, u1, v1): return L(u0, v0), L(u1, v1)
    def quad3(mat, a, ha, b, hb, c, hc, d, hd):
        g.quad(mat, P(L(*a), ha), P(L(*b), hb), P(L(*c), hc), P(L(*d), hd), u=3, v=2)
    def tri3(mat, a, ha, b, hb, c, hc):
        g.triangle(mat, P(L(*a), ha), P(L(*b), hb), P(L(*c), hc))
    def box(mat, u, v, su, sv, h0, h1):
        c = L(u, v)
        g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [su, h1 - h0, sv], yaw=-A)

    # body u -6.2..4.6, v +-3.62; concrete foundation, clapboard walls
    u0, u1, vs, vn = -6.2, 4.6, -3.62, 3.62
    sides = [face(u0, vs, u1, vs), face(u1, vs, u1, vn),
             face(u1, vn, u0, vn), face(u0, vn, u0, vs)]
    for a, b in sides:
        B.wall(a, b, 0.45, "trim")
        B.wall(a, b, EAVE, "wall", 0.45)
        B.strip(a, b, EAVE - 0.16, EAVE, "trim", 0.14)
    # front gable shingled (roof mat, p.19), rear gable clapboard (p.5)
    tri3("roof", (u1, vs), EAVE, (u1, vn), EAVE, (u1, 0), RIDGE)
    tri3("wall", (u0, vn), EAVE, (u0, vs), EAVE, (u0, 0), RIDGE)
    ov = 0.38
    quad3("roof", (u0 - 0.25, vs - ov), EAVE, (u1 + 0.25, vs - ov), EAVE,
          (u1 + 0.25, 0), RIDGE, (u0 - 0.25, 0), RIDGE)
    quad3("roof", (u1 + 0.25, vn + ov), EAVE, (u0 - 0.25, vn + ov), EAVE,
          (u0 - 0.25, 0), RIDGE, (u1 + 0.25, 0), RIDGE)
    # central brick chimney (accent reads dark brick vs pale clapboard)
    box("accent", -0.3, 0, 0.75, 0.75, RIDGE - 0.6, RIDGE + 0.85)
    box("trim", -0.3, 0, 0.95, 0.95, RIDGE + 0.85, RIDGE + 1.0)

    # Palladian window in front gable: tall center + sidelights (p.19)
    a, b = sides[1]
    B.rect(a, b, 0.5, 0.95, 4.25, 5.6, mullions=1)
    B.rect(a, b, 0.5 - 0.95 / 7.24, 0.55, 4.25, 5.15)
    B.rect(a, b, 0.5 + 0.95 / 7.24, 0.55, 4.25, 5.15)
    # front door south (t small = vs end), leaded multi-pane window north
    B.door(a, b, 0.25, w=1.05, h0=0.55, h1=2.75, transom=False)
    B.rect(a, b, 0.74, 2.1, 1.15, 2.75, mullions=3)
    # rear windows + attic light
    a, b = sides[3]
    B.rect(a, b, 0.3, 0.95, 1.2, 2.7); B.rect(a, b, 0.7, 0.95, 1.2, 2.7)
    B.rect(a, b, 0.5, 0.7, 4.3, 5.2)

    # full-width front porch u 4.6..6.75 (p.19)
    box("trim", 5.68, 0, 2.15, 7.24, 0.32, 0.55)          # porch floor
    box("accent", 6.68, 0, 0.1, 7.0, 0.02, 0.34)          # lattice skirt
    for v in (-3.3, 0.0, 3.3):                            # square piers
        box("wall", 6.45, v, 0.46, 0.46, 0.55, 3.02)
        box("trim", 6.45, v, 0.58, 0.58, 2.82, 3.02)
    box("trim", 6.5, 0, 0.5, 7.5, 3.02, 3.24)             # entablature
    quad3("roof", (4.55, -3.95), 3.48, (6.95, -3.95), 3.24,
          (6.95, 3.95), 3.24, (4.55, 3.95), 3.48)         # porch roof
    a, b = face(6.75, vs, 6.75, vn)
    B.steps(a, b, 0.25, w=1.7, top=0.55, n=3)

    # south bay window (p.21): 1-story projection, hip cap, 3 lights
    box("wall", 2.3, -4.08, 2.3, 1.0, 0.45, 2.9)
    quad3("roof", (1.0, -4.75), 2.9, (3.6, -4.75), 2.9, (3.3, -3.55), 3.42, (1.3, -3.55), 3.42)
    a, b = face(1.15, -4.58, 3.45, -4.58)
    for t in (0.2, 0.5, 0.8): B.rect(a, b, t, 0.8, 1.15, 2.65)

    # hipped dormers north + south
    for sgn, uc in ((-1, -1.6), (1, -0.6)):
        vface = sgn * 3.55
        box("wall", uc, sgn * 3.05, 1.7, 1.1, 3.7, 5.05)
        quad3("roof", (uc - 1.0, sgn * 3.75), 5.05, (uc + 1.0, sgn * 3.75), 5.05,
              (uc + 0.45, sgn * 2.35), 5.62, (uc - 0.45, sgn * 2.35), 5.62)
        tri3("roof", (uc + 1.0, sgn * 3.75), 5.05, (uc + 0.85, sgn * 2.5), 5.05,
             (uc + 0.45, sgn * 2.35), 5.62)
        tri3("roof", (uc - 0.85, sgn * 2.5), 5.05, (uc - 1.0, sgn * 3.75), 5.05,
             (uc - 0.45, sgn * 2.35), 5.62)
        a, b = face(uc - 0.85, vface, uc + 0.85, vface)
        B.rect(a, b, 0.5, 0.95, 3.95, 4.9, mullions=1)

    # side 1/1 windows
    a, b = sides[0]  # south
    for t in (0.14, 0.42, 0.88): B.rect(a, b, t, 0.95, 1.2, 2.7)
    a, b = sides[2]  # north
    for t in (0.14, 0.4, 0.66, 0.9): B.rect(a, b, t, 0.95, 1.2, 2.7)

    # rear south porch, turned supports (text; p.5/p.7 glimpse)
    box("trim", -5.2, -4.15, 2.2, 1.15, 0.25, 0.45)
    quad3("roof", (-6.35, -4.85), 2.75, (-4.05, -4.85), 2.75,
          (-4.05, -3.55), 3.25, (-6.35, -3.55), 3.25)
    for u in (-6.15, -5.2, -4.25):
        c = L(u, -4.6); B.column(c[0], c[1], 0.45, 2.75, r=0.09)
    a, b = sides[0]
    B.door(a, b, 0.09, w=0.95, h0=0.45, h1=2.55, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "McMannamy House and Rental Properties", GERS, B,
                [0.87, 0.85, 0.79, 1], [0.26, 0.25, 0.24, 1], [0.17, 0.20, 0.23, 1],
                EAVE, RIDGE + 1.0,
                "Manual bespoke MAIN HOUSE (1020 5th Ave W) from Section 7 + Photos pp.5,7,17,19,21 viewed. "
                "Footprint GERS 13.76x7.24m axis 12.5deg is main house only; rentals 1004/1020-1/2/508/516, garage and "
                "noncontributing 1012 are separate buildings, not fabricated. Front-gabled Colonial Revival, full-width "
                "porch with square clapboard piers, Palladian gable window, leaded front window, south bay, hipped "
                "dormers N+S, rear south porch, central brick chimney. Eave 3.55/ridge 6.35m by photo (Overture ML "
                "4.18 between). No generic generator, no photo textures.",
                texture="clapboard")
