#!/usr/bin/env python3
"""MANUAL bespoke model: Appleton House No. 13 (82000593), Helena.

Sculpted from nomination Section 7 (.cache-nrhp-text/82000593.txt)
and Photos PDF pp.1,3,5,7 viewed (south/east, west, east gable,
north rear), NOT the generic generator. No photo textures.
Evidence: 2.5-story Shingle Style (Colonial Revival/Queen Anne),
principal facades south+east, granite foundation/full basement, 1st
story grooved cedar shakes (orig. clapboard), 2nd/3rd + gable ends
staggerbutt shingles, SW rounded bay (3 windows; 3-sided at 2nd)
with balcony atop corner turret, 3-sided chamfered bays east+west
(large center window flanked by smaller; west roofed, east curved
2nd-story balcony), square 2nd-story dormer above front porch with
3rd-story balcony atop, three gabled dormers below roof apex
(4x6ft double-hung), small east inset 3rd-story balcony in curving
east gable, double front doors + art-glass transom mid-south,
engaged porch tucked 9ft under house, roof overhang on two granite
cut-stone columns, very large plate-glass window + art transom,
rear north porch, beltlines 1st/2nd and 2nd/3rd, asphalt-shingle
roof sweeping down south over porch, three short brick chimneys
(west double-stack straddling ridge), 1930s exterior stair east.
FOOTPRINT: Overture/OSM rotated rectangle 10.18x11.90m; bays/turret/
porches sculpted proud of it (simplified footprint, flagged).
Heights by stories/photos: south porch eave 4.35m, north eave 7.1m,
ridge 11.3m (Overture height 6.02m is neither; manifest total
12.89m).
Local frame: u along south facade, v north; rotated -21.7deg.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_common import Builder, footprint, P
import manual_lib

REF, GERS = "82000593", "4be19ac7-b0fa-476a-8d40-9d6b9a27ad06"
RIDGE = 11.3
TH = math.radians(-21.7)
U = [math.cos(TH), math.sin(TH)]
V = [-math.sin(TH), math.cos(TH)]
def R(p): return [p[0] * U[0] + p[1] * V[0], p[0] * U[1] + p[1] * V[1]]
X0, X1, Y0, Y1 = -5.09, 5.09, -5.95, 5.95

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g
    def seg(a, b): return R(a), R(b)
    def quad(mat, a, b, c, d):
        g.quad(mat, P(R(a[0]), a[1]), P(R(b[0]), b[1]), P(R(c[0]), c[1]), P(R(d[0]), d[1]), u=4, v=2)
    def tri(mat, a, b, c):
        g.triangle(mat, P(R(a[0]), a[1]), P(R(b[0]), b[1]), P(R(c[0]), c[1]))
    def box(mat, cu, cv, su, sv, h0, h1):
        c = R([cu, cv]); g.box(mat, [c[0], (h0 + h1) / 2, -c[1]], [su, h1 - h0, sv], yaw=-TH)
    def balustrade(a, b, hbase, ref=(0, 0)):
        aa, bb = seg(a, b)
        B.strip(aa, bb, hbase + 0.72, hbase + 0.84, "trim", 0.04, ref=R(list(ref)))
        B.strip(aa, bb, hbase + 0.05, hbase + 0.16, "trim", 0.04, ref=R(list(ref)))
        count = max(3, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 0.32))
        for i in range(count):
            B.rect(aa, bb, (i + 0.5) / count, 0.08, hbase + 0.14, hbase + 0.72, "trim", 0.04, ref=R(list(ref)))

    # main walls: south to porch-roof line, east/west to north eave, north full
    walls = [([X0, Y0], [X1, Y0], 6.4), ([X1, Y0], [X1, Y1], 7.1),
             ([X1, Y1], [X0, Y1], 7.1), ([X0, Y1], [X0, Y0], 7.1)]
    for a, b, h in walls:
        aa, bb = seg(a, b)
        B.wall(aa, bb, h, "wall", 0.0, 0.0, ref=R([0, 0]))
        B.strip(aa, bb, 0.0, 0.85, "roof", 0.06, ref=R([0, 0]))       # granite foundation
        B.strip(aa, bb, 3.92, 4.12, "trim", 0.10, ref=R([0, 0]))      # beltline 1/2
    # roof: ridge E-W at v=1.0; south two-pitch sweep over porch
    quad("roof", ([X0 - .4, -2.6], 8.0), ([X1 + .4, -2.6], 8.0),
         ([X1 + .4, 1.0], RIDGE), ([X0 - .4, 1.0], RIDGE))
    quad("roof", ([X0 - .4, Y0 - .45], 4.35), ([X1 + .4, Y0 - .45], 4.35),
         ([X1 + .4, -2.6], 8.0), ([X0 - .4, -2.6], 8.0))
    quad("roof", ([X1 + .4, Y1 + .4], 7.1), ([X0 - .4, Y1 + .4], 7.1),
         ([X0 - .4, 1.0], RIDGE), ([X1 + .4, 1.0], RIDGE))
    for x in (X0, X1):  # shingled gable ends
        tri("wall", ([x, -3.2], 7.1), ([x, Y1], 7.1), ([x, 1.0], RIDGE))
        quad("wall", ([x, Y0], 6.4), ([x, -3.2], 6.4), ([x, -3.2], 7.1), ([x, Y0], 7.1))

    south = seg([X0, Y0], [X1, Y0])
    # double doors + art transom, plate-glass window, south windows
    B.door(south[0], south[1], 0.40, w=1.7, h0=0.95, h1=3.25, transom_h=0.5, ref=R([0, 0]))
    B.window(south[0], south[1], 0.66, 2.0, 1.25, 3.25, ref=R([0, 0]), transom=True)
    B.window(south[0], south[1], 0.88, 1.0, 1.35, 3.1, ref=R([0, 0]))
    for t in (0.62, 0.86):
        B.window(south[0], south[1], t, 1.05, 4.55, 6.15, ref=R([0, 0]))
    # engaged porch: granite columns + floor + steps
    for x in (-2.5, 2.5):
        c = R([x, Y0 - 0.25])
        g.cylinder("roof", [c[0], 0.55, -c[1]], 0.30, 3.75, segments=12)
        box("roof", x, Y0 - 0.25, 0.85, 0.85, 0.0, 0.55)
    box("trim", 0, Y0 + 0.9, 8.6, 2.6, 0.72, 0.92)
    B.steps(south[0], south[1], 0.40, w=2.2, top=0.92, nsteps=4, ref=R([0, 0]))

    # SW rounded turret bay + balcony atop
    c = R([-4.55, -5.35])
    g.cylinder("wall", [c[0], 0.0, -c[1]], 1.42, 7.35, segments=18)
    g.cylinder("roof", [c[0], 0.0, -c[1]], 1.48, 0.85, segments=18)
    g.cylinder("trim", [c[0], 3.92, -c[1]], 1.50, 0.2, segments=18)
    g.cylinder("trim", [c[0], 7.35, -c[1]], 1.55, 0.18, segments=18)
    for ang_deg, h0, h1 in [(180, 1.35, 3.1), (225, 1.35, 3.1), (270, 1.35, 3.1),
                            (180, 4.55, 6.15), (225, 4.55, 6.15), (270, 4.55, 6.15)]:
        a = math.radians(ang_deg)
        # tangent segment on turret surface, local frame
        cx, cy = -4.55 + 1.44 * math.cos(a), -5.35 + 1.44 * math.sin(a)
        d = [-math.sin(a), math.cos(a)]
        aa, bb = seg([cx - d[0] * .5, cy - d[1] * .5], [cx + d[0] * .5, cy + d[1] * .5])
        B.window(aa, bb, 0.5, 0.85, h0, h1, ref=R([-4.55, -5.35]))
    for i in range(14):  # turret balcony balusters
        a = math.radians(150 + i * 14)
        p = R([-4.55 + 1.38 * math.cos(a), -5.35 + 1.38 * math.sin(a)])
        g.box("trim", [p[0], 7.95, -p[1]], [0.09, 0.85, 0.09], yaw=-TH)
    g.cylinder("trim", [c[0], 8.32, -c[1]], 0.18, 0.1, segments=8)

    # chamfered east/west bays
    for side in (1, -1):
        sx = X1 if side > 0 else X0
        bx = sx + side * 0.6
        faces = [([sx, -1.5], [bx, -0.75]), ([bx, -0.75], [bx, 1.35]), ([bx, 1.35], [sx, 2.1])]
        for a, b in faces:
            aa, bb = seg(a, b)
            B.wall(aa, bb, 4.0, "wall", 0.0, 0.0, ref=R([0, 0]))
            w = 1.45 if a[0] == bx and b[0] == bx else 0.6
            B.window(aa, bb, 0.5, w, 1.3, 3.25, ref=R([0, 0]))
        if side > 0:  # east curved balcony above bay
            box("trim", bx - 0.25, 0.3, 0.95, 3.3, 4.0, 4.16)
            balustrade([bx + 0.12, -0.85], [bx + 0.12, 1.45], 4.16)
            balustrade([sx, -1.55], [bx + 0.12, -0.85], 4.16)
            balustrade([bx + 0.12, 1.45], [sx, 2.15], 4.16)
        else:         # west bay roofed
            box("roof", bx + 0.25, 0.3, 1.0, 3.5, 4.0, 4.45)

    # east gable: inset balcony, arched window, 2nd windows, exterior stair door
    east = seg([X1, Y0], [X1, Y1])
    B.rect(east[0], east[1], 0.52, 1.5, 8.55, 10.15, "accent", 0.06, ref=R([0, 0]))
    balustrade([X1 + 0.18, -0.55], [X1 + 0.18, 1.15], 8.45)
    B.arch(east[0], east[1], 0.68, 0.7, 6.3, 7.6, ref=R([0, 0]))
    B.window(east[0], east[1], 0.30, 1.05, 4.55, 6.15, ref=R([0, 0]))
    B.window(east[0], east[1], 0.82, 1.0, 1.35, 3.1, ref=R([0, 0]))
    B.window(east[0], east[1], 0.82, 1.0, 4.55, 6.15, ref=R([0, 0]))
    B.door(east[0], east[1], 0.16, w=1.0, h0=4.15, h1=6.25, ref=R([0, 0]))
    aa, bb = seg([X1, -4.6], [X1, -2.2])
    B.steps(aa, bb, 0.85, w=1.05, top=4.15, nsteps=9, ref=R([0, 0]))
    west = seg([X0, Y1], [X0, Y0])
    for t in (0.18, 0.42, 0.85):
        B.window(west[0], west[1], t, 1.0, 4.55, 6.15, ref=R([0, 0]))
    B.window(west[0], west[1], 0.18, 1.0, 1.35, 3.1, ref=R([0, 0]))
    north = seg([X1, Y1], [X0, Y1])
    for t in (0.18, 0.5, 0.82):
        B.window(north[0], north[1], t, 1.0, 4.55, 6.15, ref=R([0, 0]))
    B.window(north[0], north[1], 0.82, 1.0, 1.35, 3.1, ref=R([0, 0]))

    # three gabled dormers below apex, south slope
    for cx in (-3.35, -0.15, 3.05):
        fa, fb = [cx - 0.95, -2.05], [cx + 0.95, -2.05]
        aa, bb = seg(fa, fb)
        B.wall(aa, bb, 10.05, "wall", 8.15, 0.0, ref=R([0, 0]))
        tri("wall", (fa, 10.05), (fb, 10.05), ([cx, -2.05], 10.95))
        quad("roof", ([cx + 1.05, -2.2], 10.05), ([cx + 1.05, 0.4], 10.05),
             ([cx, 0.4], 10.95), ([cx, -2.2], 10.95))
        quad("roof", ([cx - 1.05, 0.4], 10.05), ([cx - 1.05, -2.2], 10.05),
             ([cx, -2.2], 10.95), ([cx, 0.4], 10.95))
        for s in (-1, 1):
            quad("wall", ([cx + s * 0.95, -2.05], 8.15), ([cx + s * 0.95, 0.3], 8.9),
                 ([cx + s * 0.95, 0.3], 10.05), ([cx + s * 0.95, -2.05], 10.05))
        B.window(aa, bb, 0.5, 1.15, 8.4, 9.95, ref=R([0, 0]))
    # square dormer above porch + balcony atop
    fa, fb = [-1.05, -4.35], [1.05, -4.35]
    aa, bb = seg(fa, fb)
    B.wall(aa, bb, 7.75, "wall", 5.45, 0.0, ref=R([0, 0]))
    for s in (-1, 1):
        quad("wall", ([s * 1.05, -4.35], 5.45), ([s * 1.05, -2.5], 6.4),
             ([s * 1.05, -2.5], 7.75), ([s * 1.05, -4.35], 7.75))
    B.window(aa, bb, 0.5, 1.25, 5.8, 7.45, ref=R([0, 0]))
    box("trim", 0, -3.45, 2.5, 2.1, 7.75, 7.92)
    balustrade([-1.2, -4.5], [1.2, -4.5], 7.92)
    balustrade([-1.2, -4.5], [-1.2, -2.6], 7.92)
    balustrade([1.2, -4.5], [1.2, -2.6], 7.92)

    # rear north porch (photo p.7): hip roof, columns, steps
    box("trim", 1.6, Y1 + 0.85, 6.4, 1.9, 0.55, 0.75)
    quad("roof", ([-1.9, Y1 + 1.95], 3.65), ([5.1, Y1 + 1.95], 3.65),
         ([4.4, Y1 - 0.1], 4.55), ([-1.2, Y1 - 0.1], 4.55))
    for x in (-1.55, 0.6, 2.75, 4.85):
        B.column(R([x, Y1 + 1.7]), 0.11, 0.75, 3.65)
    balustrade([-1.55, Y1 + 1.72], [0.4, Y1 + 1.72], 0.75)
    balustrade([2.9, Y1 + 1.72], [4.85, Y1 + 1.72], 0.75)
    B.door(north[0], north[1], 0.42, w=1.05, h0=0.75, h1=2.95, ref=R([0, 0]))
    aa, bb = seg([-1.9, Y1 + 1.95], [5.1, Y1 + 1.95])
    B.steps(aa, bb, 0.58, w=1.8, top=0.75, nsteps=3, ref=R([0, 0]))
    # chimneys: west double-stack on ridge + two single
    box("wall", -4.15, 1.0, 0.95, 0.65, 10.2, 12.05)
    box("trim", -4.15, 1.0, 1.1, 0.8, 12.05, 12.18)
    for x, y, h in [(1.9, 1.0, 11.95), (4.1, -0.4, 11.45)]:
        box("wall", x, y, 0.7, 0.7, 9.6, h)
        box("trim", x, y, 0.9, 0.9, h, h + 0.15)
    return B

def main():
    B = build()
    result = manual_lib.write_model(
        REF, "Appleton House No. 13", GERS, B,
        [0.76, 0.71, 0.62, 1], [0.33, 0.31, 0.29, 1], [0.20, 0.18, 0.16, 1],
        7.1, RIDGE,
        "Manual model from nomination Section 7 + Photos PDF pp.1,3,5,7; Shingle Style, south cat-slide roof to 4.35m porch eave, north eave 7.1m, ridge 11.3m by stories/photos. Rectangular footprint simplified - bays/turret/porches proud, flagged. No generic generator, no photo textures.",
        texture="brick")
    print(result)

if __name__ == "__main__":
    main()
