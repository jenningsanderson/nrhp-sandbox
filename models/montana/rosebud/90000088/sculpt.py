#!/usr/bin/env python3
"""MANUAL bespoke: Marcyes, Claude O., House (90000088), Forsyth, c.1899.
Read nomination Section 7 + Photos PDF p.1 (front/east in snow), caption p.2 (garbled OCR).
Evidence: 1.5-story Queen Anne, red brick walls (probably local), complex gable roof
unpainted wood shingles, stone foundation concrete finish, central red brick chimney;
primary (east) facade prominent gable end variegated wood shingles with Palladian
tri-partite window (central 1/1 flanked fixed panes); other gable ends similar
shingling no detail; rectangular fenestration, concrete sills, segmental brick arches,
wood 1/1 double-hung, white painted trim; south small fixed multiple-light colored
glass window; paneled wood doors; front door to small single-bay wooden porch gable
roof turned supports (not original; historic large shed porch E+S lost); small
shed-roof rear porch on Sanborn.
Photo: east facade, Palladian gable right/north with arched centre light, brick
ground floor pair window below it, gabled entry portico centre-left on slender
columns, tall 1/1 window left/south, main steep roof slope behind/left, chimney
near ridge centre, neighbouring house right NOT modeled.
FOOTPRINT: OSM hexagon rotated ~31deg, 17.7x14.4m bbox, confidence low/provisional;
east edge 9.7m used as facade width, depth 11m along footprint axis; hexagon
notches (porch/side jogs) approximated, flagged. Heights: ML eave 4.74 retained
approx (eave 4.6); manifest total 6.79 too low for steep 1.5-story complex gable
in photo -> ridge 8.1, flagged.
Local: u south->north along east facade (left->right looking west), v west inward.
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
 {'gersId':'635f6c3a-5213-4302-a383-1bc2d1190e1b','version':2,
  'outline':[[-106.6788351,46.2609554],[-106.6789018,46.2610304],[-106.6790658,46.2609607],[-106.6790124,46.2609005],[-106.6789288,46.2609361],[-106.6789156,46.2609212],[-106.6788351,46.2609554]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "90000088", "635f6c3a-5213-4302-a383-1bc2d1190e1b"
EU = (-0.515, 0.857); EV = (-0.857, -0.515); ORIGIN = (6.2, 3.3)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 4.6, 8.1

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = T(0, 5)
    def walls(u0, u1, v0, v1, h, mat="wall", h0=0.0):
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], h, mat, h0, 0)
    def cap(u0, u1, v0, v1, h, mat="roof"):
        a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        g.quad(mat, P(a, h), P(bb, h), P(c, h), P(d, h), u=3, v=2, normal=[0, 1, 0])
    def tri(p1, p2, p3, mat="wall"):
        g.triangle(mat, P(T(*p1[:2]), p1[2]), P(T(*p2[:2]), p2[2]), P(T(*p3[:2]), p3[2]))
    def quad(p1, p2, p3, p4, mat="roof"):
        B.roof_quad(mat, (T(*p1[:2]), p1[2]), (T(*p2[:2]), p2[2]), (T(*p3[:2]), p3[2]), (T(*p4[:2]), p4[2]))

    # ---- main 1.5-story brick block ----
    walls(-4.8, 4.8, 0, 11, EAVE)
    for seg in [S(-4.8, 0, 4.8, 0), S(4.8, 0, 4.8, 11), S(4.8, 11, -4.8, 11), S(-4.8, 11, -4.8, 0)]:
        B.strip(seg[0], seg[1], 0, 0.65, "trim", 0.07)       # stone/concrete foundation
        B.strip(seg[0], seg[1], EAVE-0.25, EAVE, "trim", 0.11)  # white eave trim
    # ---- complex gable roof: main ridge along v at u=-1.4 (south/centre),
    #      front cross-gable north half ridge along v at u=2.6 ----
    quad((-5.15, -0.4, EAVE), (-1.4, -0.4, RIDGE), (-1.4, 11.4, RIDGE), (-5.15, 11.4, EAVE))
    quad((0.6, -0.4, EAVE), (0.6, 11.4, EAVE), (-1.4, 11.4, RIDGE), (-1.4, -0.4, RIDGE))
    tri((-4.8, 11, EAVE), (0.6, 11, EAVE), (-1.4, 11, RIDGE))       # rear shingle gable
    quad((-5.15, -0.4, EAVE), (0.6, -0.4, EAVE), (-1.4, 2.2, RIDGE), (-1.4, -0.4, RIDGE))  # south front roof slope (photo)
    # north front gable (Palladian): projecting slightly, steep
    walls(0.6, 4.8, -0.35, 0.1, EAVE)
    quad((0.25, -0.7, EAVE), (2.7, -0.7, 7.7), (2.7, 6.5, 7.7), (0.25, 6.5, EAVE))
    quad((5.15, -0.7, EAVE), (5.15, 6.5, EAVE), (2.7, 6.5, 7.7), (2.7, -0.7, 7.7))
    tri((0.6, -0.35, EAVE), (4.8, -0.35, EAVE), (2.7, -0.35, 7.7), "trim")  # variegated shingle gable (pale)
    tri((4.8, 6.5, EAVE), (0.6, 6.5, EAVE), (2.7, 6.5, 7.7), "trim")
    # side cross gables (shingled, no detail) north + south mid-depth
    for (u_face, sgn) in [(4.8, 1), (-4.8, -1)]:
        quad((u_face + sgn*0.35, 4.2, EAVE), (u_face + sgn*0.35, 7.4, 6.9), (u_face - sgn*3.2, 7.4, 6.9), (u_face - sgn*3.2, 4.2, EAVE))
        tri((u_face, 4.4, EAVE), (u_face, 7.2, EAVE), (u_face, 5.8, 6.9), "trim")
    # central red brick chimney
    walls(-1.85, -0.95, 4.6, 5.5, 9.0, "wall", 6.0)
    cap(-1.95, -0.85, 4.5, 5.6, 9.05, "trim")
    # ---- east facade fenestration: segmental arches, concrete sills ----
    f = S(-4.8, 0, 4.8, 0)
    def at(u): return (u + 4.8) / 9.6
    B.rect(f[0], f[1], at(-3.6), 1.0, 1.0, 3.1, mullions=0)                    # tall south 1/1 (photo left)
    nf = S(0.6, -0.35, 4.8, -0.35)
    for t in (0.32, 0.68):                                           # pair below Palladian gable
        B.rect(nf[0], nf[1], t, 1.0, 1.0, 3.1, mullions=0)
    # Palladian tri-partite in shingle gable: arched centre + fixed sidelights
    B.arch(nf[0], nf[1], 0.5, 0.95, 5.0, 6.7)
    for t in (0.24, 0.76):
        B.arch(nf[0], nf[1], t, 0.5, 5.0, 6.15)
    B.rect(f[0], f[1], at(-1.4), 0.85, 5.1, 6.5, mullions=0)         # attic window south gable
    # ---- small gabled entry portico centre-left, turned supports ----
    cap(-1.55, 0.35, -1.9, 0.1, 0.32, "trim")
    quad((-1.75, -2.1, 3.05), (-0.6, -2.1, 3.95), (-0.6, 0.15, 3.95), (-1.75, 0.15, 3.05))
    quad((0.55, -2.1, 3.05), (0.55, 0.15, 3.05), (-0.6, 0.15, 3.95), (-0.6, -2.1, 3.95))
    tri((-1.55, -1.9, 3.05), (0.35, -1.9, 3.05), (-0.6, -1.9, 3.95), "trim")
    for u in (-1.4, 0.2):
        p = T(u, -1.75); B.column(p[0], p[1], 0.32, 3.05, r=0.09, mat="trim")
    B.door(f[0], f[1], at(-0.6), w=1.05, h0=0.32, h1=2.65, transom=False)
    B.steps(S(-1.55, -1.9, 0.35, -1.9)[0], S(-1.55, -1.9, 0.35, -1.9)[1], 0.5, w=1.5, top=0.32, n=2)
    # ---- south elevation: colored-glass small window + 1/1s ----
    sf = S(-4.8, 11, -4.8, 0)
    B.rect(sf[0], sf[1], 0.72, 0.75, 1.7, 2.7, mat="accent", mullions=3)  # colored glass, multiple lights
    for t in (0.25, 0.48):
        B.arch(sf[0], sf[1], t, 1.0, 1.0, 3.1)
    B.rect(sf[0], sf[1], 0.42, 0.85, 3.3, 4.35, mullions=0)
    # ---- north elevation ----
    nrf = S(4.8, 0, 4.8, 11)
    for t in (0.3, 0.62, 0.88):
        B.arch(nrf[0], nrf[1], t, 1.0, 1.0, 3.1)
    # ---- rear: windows + small shed porch ----
    rf = S(4.8, 11, -4.8, 11)
    for t in (0.25, 0.55):
        B.arch(rf[0], rf[1], t, 1.0, 1.0, 3.1)
    walls(-3.9, -1.9, 11, 12.6, 2.9)
    quad((-4.1, 12.85, 3.05), (-1.7, 12.85, 3.05), (-1.7, 10.9, 3.5), (-4.1, 10.9, 3.5))
    B.door(S(-1.9, 12.6, -3.9, 12.6)[0], S(-1.9, 12.6, -3.9, 12.6)[1], 0.5, w=0.95, h0=0.25, h1=2.5, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Marcyes, Claude O., House", GERS, B,
        [0.58, 0.30, 0.24, 1], [0.42, 0.38, 0.34, 1], [0.16, 0.20, 0.24, 1], EAVE, RIDGE,
        "Manual bespoke from S7 + Photos p.1 viewed. Red brick 1.5-story Queen Anne, complex "
        "gable, variegated-shingle Palladian front gable, segmental arches, gabled entry "
        "portico, central brick chimney, colored-glass south window. Eave 4.6/ridge 8.1m "
        "(manifest total 6.79 rejected, flagged); provisional hexagon footprint rooted on "
        "east edge. No generator, no photo textures.",
        texture="brick")
