#!/usr/bin/env python3
"""MANUAL bespoke model: Morris Silverman House, Helena (82004636).

Read nomination Section 7 (.cache-nrhp-text/82004636.txt) + viewed Photos
PDF pp.1,3,5,7 (ca.1890 view, SE turret/south+east 1980, east porch
detail, rear SW/west) and captions pp.2,4,6,8. NOT generic; no photo
textures. Present (1980) appearance modeled: tall paneled chimneys,
cresting, finials and turret ornament lost 1935 are NOT restored.
Evidence: 1890-92 "three-storied dwelling of brick and frame",
"approximately thirty feet wide and forty feet long, and faces east",
"three-storied turret occupies the southeast corner", first two stories
brick, third floor steeply pitched gabled roof with wooden dormers
north/east/south, first-floor wooden porch "extends across the front,
or east, side, around the turret and half-way to the back of the house
on the south side", latticed base, "pairs of thick round pillars and
fan-shaped brackets", fan-shaped pediment above front steps, second-
floor porch over entry topped by third-floor porch, stick-and-ball
brackets, thick granite lintels/sills, leaded stained glass east side
incl. ellipse (east) and diamond (south) panels in second-floor turret
room, north side only five windows vs twenty-seven east+south.
Footprint (Overture 2026-11-18.0, GERS 900044ba-8465-4e32-a152-
5e3bde05721c, OSM w756769268): rotated ~30 deg to Rodney St; in house
coords (e=east/front, n=north) it spans e[-7.76,8.27] n[-7.25,6.50]
including wrap porch and turret bumps. Main block inset to
e[-7.6,5.0] n[-3.6,6.4] (12.6 x 10.0 m, vs text approx 40x30 ft;
porch/turret account for the excess, labeled).
Heights: Overture 6.13 m is below the two brick stories; cornice
7.0 m, steep roof ridge 10.9 m, turret cap 11.2 m, third porch gable
11.0 m from photo proportions (estimate).
Palette: wall=red brick, trim=granite/cream, accent=dark porch wood,
roof=dark shingle (also window glass).
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_lib import Builder, footprint, write_model

REF, GERS = "82004636", "900044ba-8465-4e32-a152-5e3bde05721c"
CORNICE, RIDGE, CAP = 7.0, 10.9, 11.2
E = (math.cos(math.radians(-30)), math.sin(math.radians(-30)))  # house east
N = (math.cos(math.radians(60)), math.sin(math.radians(60)))    # house north

def pt(e, n):
    return [e * E[0] + n * N[0], e * E[1] + n * N[1]]

class SB(Builder):
    ref = None
    def outward(self, a, b):
        n, L = super().outward(a, b)
        if self.ref is not None:
            mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]
            if (mid[0] - self.ref[0]) * n[0] + (mid[1] - self.ref[1]) * n[1] < 0:
                n = [-n[0], -n[1]]
        return n, L

def build():
    pts, _ = footprint(GERS)
    B = SB(pts); g = B.g
    # main block corners (e,n)
    SW, SE, NE, NW = (-7.6, -3.6), (5.0, -3.6), (5.0, 6.4), (-7.6, 6.4)
    faces = {"east": (pt(*SE), pt(*NE)), "north": (pt(*NE), pt(*NW)),
             "south": (pt(*SW), pt(*SE)), "west": (pt(*NW), pt(*SW))}
    B.ref = pt(-1.3, 1.4)
    for a, b in faces.values():
        B.wall(a, b, 0.7, "roof", 0.0, 0.05)       # stone foundation
        B.wall(a, b, CORNICE, "wall", 0.7, 0.0)
        B.strip(a, b, CORNICE - 0.38, CORNICE - 0.05, "trim", 0.16)  # cornice
        n_, L = B.outward(a, b)
        for i in range(max(2, int(L / 0.45))):     # dentils
            B.poly(a, b, (i + 0.5) / max(2, int(L / 0.45)), 0.17,
                   [(-.5, CORNICE - 0.60), (.5, CORNICE - 0.60),
                    (.5, CORNICE - 0.40), (-.5, CORNICE - 0.40)], "trim", 0.15)
    # quoins at main corners (photo p.5)
    for (e, n) in (SE, NE, SW, NW):
        for a, b in faces.values():
            pass
    for name, ts in [("east", (0.03, 0.97)), ("south", (0.97,)), ("north", (0.03,))]:
        a, b = faces[name]
        for t in ts:
            for i in range(8):
                hh = 0.85 + i * 0.75
                B.poly(a, b, t, 0.42, [(-.5, hh), (.5, hh), (.5, hh + 0.36),
                                       (-.5, hh + 0.36)], "trim", 0.08)
    # steep third-floor roof: hip in local coords, ridge along e
    def rq(p1, p2, p3, p4):
        B.roof_quad("roof", (pt(*p1[0]), p1[1]), (pt(*p2[0]), p2[1]),
                    (pt(*p3[0]), p3[1]), (pt(*p4[0]), p4[1]))
    e0, e1, n0, n1 = -7.9, 5.3, -3.9, 6.7
    rn, re0, re1 = 1.4, -4.2, 1.8
    rq(((e0, n0), CORNICE), ((e1, n0), CORNICE), ((re1, rn), RIDGE), ((re0, rn), RIDGE))
    rq(((e1, n1), CORNICE), ((e0, n1), CORNICE), ((re0, rn), RIDGE), ((re1, rn), RIDGE))
    g.triangle("roof", [pt(e1, n0)[0], CORNICE, -pt(e1, n0)[1]],
               [pt(e1, n1)[0], CORNICE, -pt(e1, n1)[1]],
               [pt(re1, rn)[0], RIDGE, -pt(re1, rn)[1]])
    g.triangle("roof", [pt(e0, n1)[0], CORNICE, -pt(e0, n1)[1]],
               [pt(e0, n0)[0], CORNICE, -pt(e0, n0)[1]],
               [pt(re0, rn)[0], RIDGE, -pt(re0, rn)[1]])
    # dormers south + north (wooden, gabled; south with railed balcony p.3)
    def dormer(ec, side):
        # side -1 south slope, +1 north slope; front plane at n = side edge
        nf = -3.55 if side < 0 else 6.35
        nb = nf - side * 2.1
        a, b = pt(ec - 1.05, nf), pt(ec + 1.05, nf)
        B.ref = pt(ec, nf - side * 3)
        B.wall(a, b, 9.35, "accent", CORNICE, 0.0)
        B.rect(a, b, 0.5, 1.15, 7.45, 9.05, mat="roof", mullions=1)
        # gable cap over dormer
        apex_f, apex_b = pt(ec, nf + side * 0.25), pt(ec, nb)
        for s in (-1, 1):
            c1 = pt(ec + s * 1.25, nf + side * 0.25)
            c2 = pt(ec + s * 1.25, nb)
            B.roof_quad("roof", (c1, 9.35), (c2, 9.35), (apex_b, 10.25), (apex_f, 10.25))
        g.triangle("accent", [pt(ec - 1.05, nf)[0], 9.35, -pt(ec - 1.05, nf)[1]],
                   [pt(ec + 1.05, nf)[0], 9.35, -pt(ec + 1.05, nf)[1]],
                   [apex_f[0], 10.25, -apex_f[1]])
        if side < 0:  # balcony railing in front of south dormer
            B.poly(a, b, 0.5, 2.0, [(-.5, 7.05), (.5, 7.05), (.5, 7.55), (-.5, 7.55)],
                   "accent", 0.42)
        B.ref = pt(-1.3, 1.4)
    dormer(-0.6, -1)
    dormer(-0.6, +1)
    # chimney west (surviving, p.7) + low east stack
    for (e, n, top) in [(-6.2, 1.4, 11.1), (2.6, 1.4, 11.15)]:
        c = pt(e, n)
        yaw = math.atan2(-E[1], E[0])
        g.box("wall", [c[0], (8.6 + top) / 2, -c[1]], [0.85, top - 8.6, 0.85], yaw=yaw)
        g.box("trim", [c[0], top - 0.09, -c[1]], [1.0, 0.18, 1.0], yaw=yaw)

    # ---- turret at SE corner ----
    tc = pt(5.0, -3.6)
    g.cylinder("wall", [tc[0], 0.0, -tc[1]], 2.05, CORNICE, segments=18)
    g.cylinder("trim", [tc[0], CORNICE - 0.35, -tc[1]], 2.22, 0.35, segments=18)
    g.cylinder("wall", [tc[0], CORNICE, -tc[1]], 1.82, 1.25, segments=18)
    g.cone("roof", [tc[0], CORNICE + 1.25, -tc[1]], 2.12, CAP - CORNICE - 1.25, segments=18)
    # turret windows: ellipse east + diamond south (2nd floor stained glass),
    # tall lights SE/E/S both floors, as tangent face polys
    def tangent(ang_deg, width=1.15):
        # face tangent to turret at house-local direction ang (0=east, 90=north)
        d = (math.cos(math.radians(ang_deg)), math.sin(math.radians(ang_deg)))
        cen_e, cen_n = 5.0 + d[0] * 2.02, -3.6 + d[1] * 2.02
        perp = (-d[1], d[0])
        a = pt(cen_e - perp[0] * width / 2, cen_n - perp[1] * width / 2)
        b = pt(cen_e + perp[0] * width / 2, cen_n + perp[1] * width / 2)
        B.ref = tc
        return a, b
    a, b = tangent(0)
    B.disc(a, b, 0.5, 1.15, 5.35, "trim", 0.10, seg=16)
    B.disc(a, b, 0.5, 0.88, 5.35, "roof", 0.14, seg=16)     # ellipse panel
    B.rect(a, b, 0.5, 0.9, 1.15, 3.15, mat="roof")
    a, b = tangent(-90)
    B.poly(a, b, 0.5, 0.95, [(0, 4.75), (.5, 5.4), (0, 6.05), (-.5, 5.4)], "trim", 0.10)
    B.poly(a, b, 0.5, 0.72, [(0, 4.9), (.5, 5.4), (0, 5.9), (-.5, 5.4)], "roof", 0.14)
    B.rect(a, b, 0.5, 0.9, 1.15, 3.15, mat="roof")
    a, b = tangent(-45)
    B.rect(a, b, 0.5, 0.95, 4.35, 6.35, mat="roof")
    B.rect(a, b, 0.5, 0.95, 1.15, 3.15, mat="roof")
    B.ref = pt(-1.3, 1.4)

    # ---- ground wrap porch: east + around turret + south halfway ----
    # deck + lattice base
    def deck(e0, e1, n0, n1):
        c = pt((e0 + e1) / 2, (n0 + n1) / 2)
        yaw = math.atan2(-E[1], E[0])
        g.box("accent", [c[0], 0.38, -c[1]], [e1 - e0, 0.76, n1 - n0], yaw=yaw)
    deck(5.0, 8.05, -3.6, 4.6)      # east porch
    deck(-1.2, 5.0, -6.25, -3.6)    # south porch halfway back
    # porch roofs (sloped slabs) + fan pediment over entry
    rq(((8.3, -4.4), 3.95), ((8.3, 4.9), 3.95), ((4.85, 4.9), 4.55), ((4.85, -4.4), 4.55))
    rq(((-1.5, -6.55), 3.95), ((5.6, -6.55), 3.95), ((5.6, -3.45), 4.55), ((-1.5, -3.45), 4.55))
    # paired round pillars with fan brackets
    def pillars(e, n):
        for s in (-0.32, 0.32):
            c = pt(e + s * (1 if abs(n) > 5 else 0), n + s * (0 if abs(n) > 5 else 1))
            B.column(c[0], c[1], 0.76, 3.95, r=0.17, mat="accent")
        c = pt(e, n)
        yaw = math.atan2(-E[1], E[0])
        g.box("accent", [c[0], 3.72, -c[1]], [1.05, 0.5, 1.05], yaw=yaw)
    for n in (-2.6, 0.1, 2.8, 4.45):
        pillars(7.85, n)
    for e in (-0.9, 1.8, 4.2):
        pillars(e, -6.05)
    # balustrades
    def rail(e0, e1, n0, n1, h0=0.76, h1=1.55):
        c = pt((e0 + e1) / 2, (n0 + n1) / 2)
        yaw = math.atan2(-E[1], E[0])
        g.box("accent", [c[0], (h0 + h1) / 2, -c[1]],
              [max(e1 - e0, 0.12), h1 - h0, max(n1 - n0, 0.12)], yaw=yaw)
        g.box("trim", [c[0], h1 + 0.05, -c[1]],
              [max(e1 - e0, 0.2), 0.1, max(n1 - n0, 0.2)], yaw=yaw)
    rail(7.92, 8.04, -3.6, -0.7); rail(7.92, 8.04, 1.7, 4.6)
    rail(-1.2, 4.6, -6.18, -6.06)
    # entry steps east, fan pediment in porch roof
    a, b = pt(8.05, -3.6), pt(8.05, 4.6)
    B.ref = pt(0, 0)
    B.steps(a, b, (0.5 + 3.6) / 8.2, w=2.6, top=0.76, n=4)
    B.poly(a, b, (0.5 + 3.6) / 8.2, 2.9, [(-.5, 4.02), (.5, 4.02), (0, 4.95)],
           "accent", 0.28)
    B.disc(a, b, (0.5 + 3.6) / 8.2, 0.72, 4.30, "trim", 0.32, seg=12)
    B.ref = pt(-1.3, 1.4)

    # ---- stacked porches over entry (2nd + 3rd, east center n~0.5) ----
    rail(7.55, 7.67, -1.05, 2.05, h0=4.15, h1=5.0)
    for n in (-0.85, 1.85):
        for s in (-0.3, 0.3):
            c = pt(7.55, n + s)
            B.column(c[0], c[1], 4.15, 7.0, r=0.16, mat="accent")
    rq(((7.95, -1.45), 7.05), ((7.95, 2.45), 7.05), ((4.85, 2.45), 7.45), ((4.85, -1.45), 7.45))
    rail(7.05, 7.17, -0.55, 1.55, h0=7.45, h1=8.15)
    for n in (-0.35, 1.35):
        for s in (-0.26, 0.26):
            c = pt(7.05, n + s)
            B.column(c[0], c[1], 7.45, 9.55, r=0.14, mat="accent")
    # third porch gable pediment facing east
    a, b = pt(7.2, -0.85), pt(7.2, 1.85)
    B.ref = pt(0, 0.5)
    B.poly(a, b, 0.5, 2.7, [(-.5, 9.55), (.5, 9.55), (0, 11.0)], "accent", 0.05)
    B.poly(a, b, 0.5, 2.7, [(-.5, 9.38), (.5, 9.38), (.5, 9.58), (-.5, 9.58)], "trim", 0.08)
    rq(((7.35, -1.0), 9.6), ((4.9, -1.0), 9.6), ((4.9, 0.5), 11.05), ((7.35, 0.5), 11.05))
    rq(((4.9, 2.0), 9.6), ((7.35, 2.0), 9.6), ((7.35, 0.5), 11.05), ((4.9, 0.5), 11.05))
    B.ref = pt(-1.3, 1.4)

    # ---- fenestration ----
    a, b = faces["east"]   # t: 0 south -> 1 north, n=-3.6+t*10
    B.door(a, b, (0.5 + 3.6) / 10, w=1.55, h0=0.76, h1=3.15, double=True, transom=True)
    for n in (-2.2, 3.4, 5.3):
        t = (n + 3.6) / 10
        B.rect(a, b, t, 1.05, 1.2, 3.25, mat="roof")
        B.rect(a, b, t, 1.05, 4.4, 6.4, mat="roof")
    B.rect(a, b, (0.5 + 3.6) / 10, 1.7, 4.4, 6.4, mat="roof", mullions=2)  # behind 2nd porch
    a, b = faces["south"]  # t: 0 west -> 1 east, e=-7.6+t*12.6
    for e in (-6.3, -4.4, -2.5, 0.6, 3.2):
        t = (e + 7.6) / 12.6
        B.rect(a, b, t, 1.05, 4.4, 6.4, mat="roof")
    for e in (-6.3, -4.4, -2.5, 0.6, 3.2):
        t = (e + 7.6) / 12.6
        B.rect(a, b, t, 1.05, 1.2, 3.25, mat="roof")
    # south second-floor balcony + awning (p.3)
    rail(-1.45, 0.25, -4.55, -4.43, h0=4.05, h1=4.85)
    rq(((-1.6, -4.75), 6.55), ((0.4, -4.75), 6.55), ((0.4, -3.5), 6.95), ((-1.6, -3.5), 6.95))
    a, b = faces["north"]  # only five windows (text): 3 upper + 2 lower
    for t in (0.28, 0.52, 0.76):
        B.rect(a, b, t, 1.0, 4.4, 6.35, mat="roof")
    for t in (0.4, 0.64):
        B.rect(a, b, t, 1.0, 1.25, 3.2, mat="roof")
    a, b = faces["west"]   # rear: 3 + 3 (p.7)
    for t in (0.22, 0.5, 0.78):
        B.rect(a, b, t, 0.95, 4.4, 6.35, mat="roof")
        B.rect(a, b, t, 0.95, 1.25, 3.2, mat="roof")
    # rear entry SW corner: shed porch + steps on south wall west end
    a, b = faces["south"]
    B.door(a, b, 0.07, w=0.95, h0=0.55, h1=2.75, transom=False)
    rq(((-7.85, -5.15), 3.05), ((-5.9, -5.15), 3.05), ((-5.9, -3.5), 3.5), ((-7.85, -3.5), 3.5))
    B.steps(a, b, 0.07, w=1.35, top=0.55, n=3)
    B.ref = None
    return B

if __name__ == "__main__":
    write_model(REF, "Silverman, Morris, House", GERS, build(),
                [0.52, 0.30, 0.22, 1],    # brick lower stories (text)
                [0.32, 0.29, 0.27, 1],    # asphalt shingle over original (text)
                [0.40, 0.30, 0.22, 1],    # dark porch woodwork
                CORNICE, CAP,
                "Manual model from nomination Section 7 + Photos pp.1,3,5,7 "
                "(1980 appearance; 1935-lost chimneys/cresting/finials not "
                "restored); cornice 7.0m, ridge 10.9m, turret cap 11.2m by "
                "photo proportion (Overture height 6.13m superseded). Main "
                "block inset from porch/turret footprint outline.",
                texture="brick")
