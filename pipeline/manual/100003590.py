#!/usr/bin/env python3
"""MANUAL bespoke: Lyman-Neel Residence (100003590), Helena, 1870-74, facade remodel c.1901.
Read nomination Section 7 in full + photos embedded in Text PDF pp.36 (west),
41 (south), 42 (north), 45-48 (rear addition) [PDF pagination; printed pp.35,40,41,44-47].
No separate Photos PDF in cache; photos are in the 73pp Text PDF, so no NPS fetch needed.
Evidence: faces west; wood frame, stone foundation, clapboard covered in stucco;
generally two-story rectangular + early one-story rear (east) addition; steeply pitched
intersecting gable main roof, four gable ends, pyramidal roof on west caps attic;
saltbox rear addition; open porch spans facade on stone foundation, six Ionic columns
(pairs at NW/SW corners + entry), nearly flat porch roof; glass bay-vestibule centre,
12-light storm door, sidelights/transom; north second-story pair in gable end + door
onto porch roof; south bay windows both stories (leaded-glass transom below, picture
+ sidelights above) under modified pyramidal roof with inset dormer; south exterior
brick chimney, paired windows in/ below south gable; north cross gable small casement,
shed dormers both slopes, enclosed north porch; east gable vent + door, interior-slope
brick chimney; rear addition 3 north windows, 2 east, 2 south + deck/entry.
Photo west: cream stucco, dark asphalt roof, north front gable dominant, south bay
hipped cap behind tree, porch columns grey.
FOOTPRINT: OSM polygon rotated ~29deg (Helena grid), 22.7x19.2m bbox incl. rear
addition/garage-side jogs; model rooted on its west edge, main 11m wide x 9m deep +
8m rear addition along footprint long axis. Heights: ML 4.94m is eave-ish only for
1 story; 2 stories+attic by photo -> eave 6.1, ridge 9.5 (flagged override).
Local: u north->south along west facade (left->right from street), v east inward.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from manual_lib import Builder, footprint, write_model, P
REF, GERS = "100003590", "cb88f821-2d7f-403a-9548-6daec941b387"
EU = (-0.485, -0.875); EV = (0.875, -0.485); ORIGIN = (-9.0, 1.6)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 6.1, 9.5

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    B.c = T(0, 6)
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
    def chimney(u, v, h1, w=0.75):
        walls(u-w/2, u+w/2, v-w/2, v+w/2, h1, "trim", 0)
        # brick colour via accent-dark overlay strips is wrong; use trim cap only
        cap(u-w/2-0.08, u+w/2+0.08, v-w/2-0.08, v+w/2+0.08, h1, "trim")

    # ---- main two-story block + stone foundation ----
    walls(-5.5, 5.5, 0, 9, EAVE)
    for seg in [S(-5.5, 0, 5.5, 0), S(5.5, 0, 5.5, 9), S(5.5, 9, -5.5, 9), S(-5.5, 9, -5.5, 0)]:
        B.strip(seg[0], seg[1], 0, 0.7, "trim", 0.07)
        B.strip(seg[0], seg[1], EAVE-0.28, EAVE, "trim", 0.12)  # eave frieze
    # south two-story bay projection (front, u 2.2..5.3)
    walls(2.2, 5.3, -0.75, 0.1, 5.9)
    # ---- intersecting gable roof: main ridge E-W (along v) at u=-1.2,
    #      north cross-gable ridge along u at v=3.2, south pyramidal cap ----
    # main slopes (overhang 0.35)
    quad((-5.85, -0.35, EAVE), (-1.2, -0.35, RIDGE), (-1.2, 9.35, RIDGE), (-5.85, 9.35, EAVE))
    quad((2.6, -0.35, EAVE), (2.6, 9.35, EAVE), (-1.2, 9.35, RIDGE), (-1.2, -0.35, RIDGE))
    tri((-5.5, 0, EAVE), (2.6, 0, EAVE), (-1.2, 0, RIDGE))          # west/north-half gable end (photo dominant)
    tri((2.6, 9, EAVE), (-5.5, 9, EAVE), (-1.2, 9, RIDGE))          # east gable end
    # north cross gable (u=-5.5 face): ridge along u
    quad((-5.85, -0.35, EAVE), (-5.85, 3.2, 8.7), (-1.2, 3.2, 8.7), (-1.2, -0.35, RIDGE))
    quad((-5.85, 6.7, EAVE), (-5.85, 3.2, 8.7), (-1.2, 3.2, 8.7), (-1.2, 6.7, RIDGE))
    tri((-5.5, 0.2, EAVE), (-5.5, 6.2, EAVE), (-5.5, 3.2, 8.7))
    # south cross gable similarly (paired windows in it, text)
    quad((5.85, 6.7, EAVE), (5.85, 3.4, 8.7), (2.6, 3.4, 8.7), (2.6, 6.7, EAVE))
    quad((5.85, 0.1, EAVE), (2.6, 0.1, EAVE), (2.6, 3.4, 8.7), (5.85, 3.4, 8.7))
    tri((5.5, 6.2, EAVE), (5.5, 0.6, EAVE), (5.5, 3.4, 8.7))
    # pyramidal/hipped cap over south bay + attic (inset dormer below)
    quad((1.9, -1.05, 5.9), (5.6, -1.05, 5.9), (4.4, 0.4, 8.3), (3.1, 0.4, 8.3))
    quad((5.6, -1.05, 5.9), (5.6, 1.6, 5.9), (4.4, 1.2, 8.3), (4.4, 0.4, 8.3))
    quad((1.9, 1.6, 5.9), (1.9, -1.05, 5.9), (3.1, 0.4, 8.3), (3.1, 1.2, 8.3))
    cap(3.1, 4.4, 0.4, 1.2, 8.3)
    # shed dormers on both main slopes near rear (text)
    for (u0, u1) in [(-4.6, -2.6), (0.2, 2.0)]:
        walls(u0, u1, 6.6, 7.6, 7.5, "wall", EAVE)
        quad((u0-0.15, 6.45, 7.65), (u1+0.15, 6.45, 7.65), (u1+0.15, 7.75, 7.25), (u0-0.15, 7.75, 7.25))
    # ---- west facade fenestration ----
    f = S(-5.5, 0, 5.5, 0)
    def at(u): return (u + 5.5) / 11
    for u in (-3.6, -2.4):  # pair in north gable end, 2nd story
        B.rect(f[0], f[1], at(u), 0.95, 4.15, 5.85, mullions=0)
    B.door(f[0], f[1], at(-0.7), w=0.95, h0=3.55, h1=5.7, transom=False)  # door onto porch roof
    for u in (-4.2, -2.9):  # pair w/ transoms overlooking porch, ground north
        B.rect(f[0], f[1], at(u), 1.0, 1.05, 2.95, mullions=0)
        B.rect(f[0], f[1], at(u), 1.0, 3.0, 3.35, mat="trim", trim=False, mullions=2)
    # south bay windows both stories on bay face
    bf = S(2.2, -0.75, 5.3, -0.75)
    B.rect(bf[0], bf[1], 0.5, 2.3, 0.95, 2.7, mullions=2)                    # picture window
    B.rect(bf[0], bf[1], 0.5, 2.3, 2.75, 3.2, mat="accent", trim=False, mullions=5)  # leaded transom
    B.rect(bf[0], bf[1], 0.5, 1.5, 3.9, 5.6, mullions=0)                     # 2nd picture
    for t in (0.12, 0.88):
        B.rect(bf[0], bf[1], t, 0.55, 3.9, 5.6, mullions=0)                  # sidelights
    for seg in [S(2.2, -0.75, 2.2, 0.1), S(5.3, 0.1, 5.3, -0.75)]:           # bay side windows
        B.rect(seg[0], seg[1], 0.5, 0.6, 1.1, 2.8, mullions=0)
        B.rect(seg[0], seg[1], 0.5, 0.6, 4.0, 5.5, mullions=0)
    # inset dormer door+vent in pyramidal cap
    B.rect(bf[0], bf[1], 0.5, 0.8, 6.15, 7.35, mullions=0)
    # ---- porch spanning facade: stone base, flat roof, 6 Ionic columns ----
    cap(-5.7, 5.7, -2.1, 0.15, 3.55, "roof")
    for seg in [S(-5.7, -2.1, 5.7, -2.1), S(5.7, -2.1, 5.7, 0.15), S(-5.7, 0.15, -5.7, -2.1)]:
        B.strip(seg[0], seg[1], 3.25, 3.58, "trim", 0.05)
    walls(-5.6, 5.6, -2.0, -1.85, 0.65, "trim")  # porch stone foundation front
    for u in (-5.25, -4.55, -1.15, 1.15, 4.55, 5.25):  # pairs at corners + entry
        p = T(u, -1.9); B.column(p[0], p[1], 0.65, 3.3, r=0.14, mat="trim")
    # glass bay-vestibule centre interrupting porch
    walls(-0.95, 0.95, -1.15, 0.05, 3.3, "wall")
    vf = S(-0.95, -1.15, 0.95, -1.15)
    B.door(vf[0], vf[1], 0.5, w=1.0, h0=0.65, h1=2.75, transom=True)
    for t in (0.14, 0.86):
        B.rect(vf[0], vf[1], t, 0.42, 0.8, 2.75, mullions=2)  # sidelights
    for seg in [S(-0.95, -1.15, -0.95, 0.05), S(0.95, 0.05, 0.95, -1.15)]:
        B.rect(seg[0], seg[1], 0.5, 0.85, 0.9, 2.8, mullions=3)
    B.steps(vf[0], vf[1], 0.5, w=1.8, top=0.65, n=3)
    # ---- south elevation: exterior brick chimney + paired windows ----
    chimney(5.75, 2.2, 8.9, w=0.65)
    sf = S(5.5, 9, 5.5, 0)  # v decreasing; t from rear
    for v in (4.6, 5.9):
        B.rect(sf[0], sf[1], 1 - v/9, 0.95, 4.3, 6.9, mullions=0)   # pair in south gable
        B.rect(sf[0], sf[1], 1 - (v+0.7)/9, 0.95, 1.05, 2.9, mullions=0)  # offset pair below
    # ---- north elevation: casement in cross gable, enclosed porch ----
    nf = S(-5.5, 0, -5.5, 9)
    B.rect(nf[0], nf[1], 3.2/9, 0.7, 6.6, 7.5, mullions=0)
    walls(-6.6, -5.4, 3.4, 6.8, 3.1)  # enclosed porch projection
    quad((-6.85, 3.15, 3.35), (-5.3, 3.15, 3.35), (-5.3, 7.05, 3.35), (-6.85, 7.05, 3.35))
    pf = S(-6.6, 3.4, -6.6, 6.8)
    for t in (0.3, 0.65):
        B.rect(pf[0], pf[1], t, 0.85, 1.0, 2.6, mullions=1)
    B.door(S(-6.6, 6.8, -5.4, 6.8)[0], S(-6.6, 6.8, -5.4, 6.8)[1], 0.5, w=0.9, h0=0.25, h1=2.4, transom=False)
    B.rect(nf[0], nf[1], 1.6/9, 0.95, 1.05, 2.9, mullions=0)
    B.rect(nf[0], nf[1], 7.9/9, 0.95, 4.0, 5.7, mullions=0)
    # ---- east/rear of main: gable vent, door, window, slope chimney ----
    ef = S(5.5, 9, -5.5, 9)
    B.disc(ef[0], ef[1], 0.62, 0.55, 7.9, mat="accent", ring=True)
    B.door(ef[0], ef[1], 0.42, w=0.9, h0=3.4, h1=5.5, transom=False)
    B.rect(ef[0], ef[1], 0.88, 0.95, 1.05, 2.9, mullions=0)
    chimney(-0.2, 8.2, 10.15, w=0.7)
    # ---- one-story rear addition, saltbox roof ridge E-W ----
    walls(-3.6, 4.2, 9, 17, 3.3)
    for seg in [S(-3.6, 9, -3.6, 17), S(4.2, 17, 4.2, 9), S(4.2, 17, -3.6, 17)]:
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.06)
    quad((-3.95, 8.8, 3.3), (0.3, 8.8, 5.6), (0.3, 17.35, 5.6), (-3.95, 17.35, 3.3))   # long north slope
    quad((4.55, 8.8, 3.3), (4.55, 17.35, 3.3), (0.3, 17.35, 5.6), (0.3, 8.8, 5.6))   # short south slope
    tri((4.2, 17, 3.3), (-3.6, 17, 3.3), (0.3, 17, 5.6))
    anf = S(-3.6, 9, -3.6, 17)
    for v, w in [(10.2, 0.7), (12.0, 0.95), (14.6, 1.05)]:
        B.rect(anf[0], anf[1], (v-9)/8, w, 1.05, 2.75, mullions=0)
    aef = S(4.2, 17, -3.6, 17)
    B.rect(aef[0], aef[1], 0.28, 0.95, 1.05, 2.75, mullions=0)
    B.rect(aef[0], aef[1], 0.72, 0.95, 1.05, 2.75, mullions=0)
    B.disc(aef[0], aef[1], 0.5, 0.45, 4.55, mat="accent", ring=True)  # louvred vent
    asf = S(4.2, 17, 4.2, 9)
    for v in (14.8, 16.2):
        B.rect(asf[0], asf[1], 1-(v-9)/8, 0.95, 1.05, 2.75, mullions=0)
    B.door(asf[0], asf[1], 1-(10.6-9)/8, w=0.95, h0=0.3, h1=2.5, transom=False)
    cap(3.2, 5.1, 9.6, 11.6, 0.35, "trim")  # south deck at junction
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Lyman-Neel Residence", GERS, B,
        [0.82, 0.76, 0.68, 1], [0.23, 0.22, 0.22, 1], [0.16, 0.20, 0.24, 1], EAVE, RIDGE,
        "Manual bespoke from nomination S7 + photos in Text PDF pp.36,41,42,45-48 viewed. "
        "Cream stucco 2-story + attic, intersecting gable + south pyramidal bay cap, "
        "full-width Ionic porch, glass vestibule, saltbox rear addition. Eave 6.1/ridge 9.5m "
        "by photo proportion (ML height 4.94m rejected as 1-story, flagged). Footprint OSM "
        "rotated polygon rooted on west edge. No generator, no photo textures.",
        texture="ashlar")
