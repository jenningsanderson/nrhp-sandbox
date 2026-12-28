#!/usr/bin/env python3
"""MANUAL bespoke model: Wick-Seiler Residence, Helena (00000873).

Read nomination Section 7 (.cache-nrhp-text/00000873.txt) + viewed Photos
PDF pp.1,3,5,7,9 (east, east, north, rear SW, garage SE) and captions
pp.2,4,6,8,10. NOT the generic generator; no photo textures.
Evidence: 1888-89 Italianate, "two-story, stucco-clad brick residence
with a low, hipped, shake-shingled roof", one-story kitchen on south
with enclosed shed-roofed rear porch, brick porched entrances east and
north, "plain cornice band below the wide boxed eaves. Dentils accent
the cornice", "primary windows are tall, arched one-over-one" paired
and single with decorative brick crowns/sills in contrasting paint,
"basic square plan ... offset by a square one-story bay with four
windows on the north facade and a two-story projection of the south
half of the east facade", two hip-roof porches with "solid brick
balustrades and heavy square wooden support posts" filling NW and east
recesses, each with "small pediment with king's post Stick-style
detailing", gray-green with sand and dark green trim, ten-foot
ceilings. North: two second-story windows, square bay, offset NW
entry. East: paired windows on projection both stories, single window
onto porch, small casement + shortened window above porch, kitchen
casement. South two-story wall windowless; west chimney bisecting,
pair upper + single lower on south half, pantry window high.
1932 garage: clapboard, gable roof, trifold doors east, contributing.
FOOTPRINT MISMATCH (flagged): manifest GERS 9ea0efbd-3ad6-4412-86c1-
479ae23f4e7f is a 9.18x8.62 m rectangle classed "garage" at the
516 N. Raleigh address point, 22 m south of the 729 11th Ave address
point. The house footprint in the same Overture 2026-11-18.0 cache is
GERS 1adbf887-387f-498d-a7df-2631feae4226 (OSM w833401334), an L of
main block + east projection/porch steps north and kitchen/garage
south; that footprint roots this model. Coordinator to rematch.
Heights: Overture ML heights 4.58/4.90 m cannot be two stories with
ten-foot ceilings; eave 7.0 m, low hip top 8.6 m (photo ratio).
Zone split main/kitchen/enclosed porch/garage along the south leg is
inferred from text + photos pp.7,9 (labeled).
Palette: wall=gray-green stucco, trim=sand, accent=dark green,
roof=dark shake (also brick balustrade approximation).
Plan coords x=east, y=north, candidate-footprint centroid origin.
"""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_lib import Builder, footprint, write_model

REF = "00000873"
GERS_MANIFEST = "9ea0efbd-3ad6-4412-86c1-479ae23f4e7f"
GERS_USED = "1adbf887-387f-498d-a7df-2631feae4226"
EAVE, TOP = 7.0, 8.6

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
    pts, _ = footprint(GERS_USED)
    B = SB(pts); g = B.g
    # zones from footprint steps (see docstring)
    # main block x[-3.3,3.6] y[0.5,10.5]; east projection x[3.6,5.61] y[1.0,5.42]
    # north bay x[0.2,3.6] y[10.5,12.31]; NW porch x[-3.3,0.2] y[10.5,12.31]
    # east porch x[3.6,6.78] y[5.42,10.48]; kitchen x[-5.2,2.58] y[-5.5,0.5]
    # enclosed porch y[-7.0,-5.5]; garage x[-5.2,2.58] y[-13.25,-7.0]
    def walls(x0, x1, y0, y1, h, mat="wall", h0=0.0):
        B.ref = [(x0 + x1) / 2, (y0 + y1) / 2]
        for a, b in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                     ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
            B.wall(a, b, h, mat, h0, 0.0)
        B.ref = None
    def face(a, b, ref):
        B.ref = ref
        return a, b
    # main + projection massing
    walls(-3.3, 3.6, 0.5, 10.5, EAVE)
    walls(3.6, 5.61, 1.0, 5.42, EAVE)
    # foundation band
    for (x0, x1, y0, y1) in [(-3.3, 3.6, 0.5, 10.5), (3.6, 5.61, 1.0, 5.42)]:
        B.ref = [(x0 + x1) / 2, (y0 + y1) / 2]
        for a, b in [([x0, y0], [x1, y0]), ([x1, y0], [x1, y1]),
                     ([x1, y1], [x0, y1]), ([x0, y1], [x0, y0])]:
            B.strip(a, b, 0.0, 0.55, "roof", 0.05)
    B.ref = None
    # low hipped main roof, wide boxed eaves, dentil cornice band
    B.hip(-3.3, 5.61, 0.5, 10.5, EAVE, TOP, inset=2.6, over=0.45)
    for a, b, ref in [([-3.3, 10.5], [3.6, 10.5], [0, 5]),
                      ([5.61, 1.0], [5.61, 5.42], [0, 3]),
                      ([3.6, 5.42], [3.6, 10.5], [0, 8]),
                      ([-3.3, 0.5], [-3.3, 10.5], [0, 5])]:
        B.ref = ref
        B.strip(a, b, EAVE - 0.42, EAVE - 0.08, "trim", 0.14)
        n, L = B.outward(a, b)
        for i in range(max(2, int(L / 0.42))):
            B.poly(a, b, (i + 0.5) / max(2, int(L / 0.42)), 0.16,
                   [(-.5, EAVE - 0.62), (.5, EAVE - 0.62), (.5, EAVE - 0.44),
                    (-.5, EAVE - 0.44)], "trim", 0.15)
    B.ref = None
    B.chimney(-3.45, 5.5, 5.0, 8.7, w=0.6)      # west chimney bisecting wall
    B.chimney(2.8, 8.6, 7.6, 8.8, w=0.45)

    # north bay (1 story, four windows) + NW porch
    walls(0.2, 3.6, 10.5, 12.31, 3.55)
    B.hip(0.2, 3.6, 10.5, 12.31, 3.55, 4.55, inset=0.85, over=0.3)
    B.ref = [1.9, 11.4]
    B.arch([0.2, 12.31], [3.6, 12.31], 0.32, 0.95, 1.05, 3.05, mat="accent")
    B.arch([0.2, 12.31], [3.6, 12.31], 0.68, 0.95, 1.05, 3.05, mat="accent")
    B.arch([3.6, 10.5], [3.6, 12.31], 0.55, 0.85, 1.05, 3.0, mat="accent")
    B.arch([0.2, 12.31], [0.2, 10.5], 0.45, 0.85, 1.05, 3.0, mat="accent")
    # main north upper windows (two, symmetrically placed p.5)
    B.ref = [0, 5]
    B.arch([-3.3, 10.5], [3.6, 10.5], 0.38, 0.95, 4.35, 6.35, mat="accent")
    B.arch([-3.3, 10.5], [3.6, 10.5], 0.72, 0.95, 4.35, 6.35, mat="accent")
    B.ref = None
    # NW porch: hip roof, square posts, brick balustrade, Stick pediment, door+steps
    B.hip(-3.3, 0.2, 10.5, 12.31, 3.55, 4.5, inset=0.8, over=0.28)
    for x in (-3.05, -1.55, -0.05):
        B.column(x, 12.05, 0.55, 3.55, r=0.13, mat="accent", square=True)
    B.box("roof", -3.3, 0.2, 11.95, 12.25, 0.35, 1.05)       # brick balustrade
    B.box("trim", -3.3, 0.2, 11.92, 12.28, 1.05, 1.16)
    B.box("roof", -3.3, -3.0, 10.5, 12.25, 0.35, 1.05)
    B.ref = [0, 5]
    B.door([-3.3, 10.5], [0.2, 10.5], 0.5, w=1.05, h0=0.55, h1=2.95, transom=True)
    B.poly([-3.3, 12.31], [0.2, 12.31], 0.5, 1.7,
           [(-.5, 3.62), (.5, 3.62), (0, 4.35)], "trim", 0.30)   # Stick pediment
    B.poly([-3.3, 12.31], [0.2, 12.31], 0.5, 0.12,
           [(-.5, 3.62), (.5, 3.62), (.5, 4.22), (-.5, 4.22)], "accent", 0.34)
    B.steps([-3.3, 12.31], [0.2, 12.31], 0.5, w=1.7, top=0.55, n=3)
    B.ref = None

    # east porch (recess north of projection): hip roof, posts, balustrade
    B.hip(3.6, 6.78, 5.42, 10.48, 3.55, 4.55, inset=1.15, over=0.28)
    for y in (5.7, 7.9, 10.2):
        B.column(6.5, y, 0.55, 3.55, r=0.13, mat="accent", square=True)
    B.column(6.5, 10.2, 0.55, 3.55, r=0.13, mat="accent", square=True)
    B.box("roof", 6.42, 6.72, 5.42, 10.48, 0.35, 1.05)
    B.box("trim", 6.40, 6.74, 5.42, 10.48, 1.05, 1.16)
    B.box("roof", 3.6, 6.72, 10.18, 10.48, 0.35, 1.05)
    B.ref = [0, 8]
    B.poly([6.78, 5.42], [6.78, 10.48], 0.5, 1.7,
           [(-.5, 3.62), (.5, 3.62), (0, 4.35)], "trim", 0.30)
    B.steps([6.78, 5.42], [6.78, 10.48], 0.22, w=1.6, top=0.55, n=3)
    # east recess wall: single window onto porch, casement + shortened above
    B.arch([3.6, 5.42], [3.6, 10.5], 0.45, 0.95, 1.05, 3.05, mat="accent")
    B.rect([3.6, 5.42], [3.6, 10.5], 0.30, 0.62, 4.7, 5.6, mat="accent")
    B.arch([3.6, 5.42], [3.6, 10.5], 0.62, 0.85, 4.9, 6.15, mat="accent")
    # entry door from porch into projection (faces north, text)
    B.ref = [4.6, 3.2]
    B.door([3.6, 5.42], [5.61, 5.42], 0.5, w=1.0, h0=0.55, h1=2.9, transom=True)
    B.ref = None
    # east projection paired windows, both stories (p.3)
    B.ref = [4.6, 3.2]
    for t in (0.34, 0.66):
        B.arch([5.61, 1.0], [5.61, 5.42], t, 0.95, 4.35, 6.35, mat="accent")
        B.arch([5.61, 1.0], [5.61, 5.42], t, 0.95, 1.05, 3.05, mat="accent")
    B.ref = None
    # south two-story wall: windowless (text); west: pair upper, single lower
    B.ref = [0, 5]
    B.arch([-3.3, 0.5], [-3.3, 10.5], 0.30, 0.9, 4.35, 6.3, mat="accent")
    B.arch([-3.3, 0.5], [-3.3, 10.5], 0.42, 0.9, 4.35, 6.3, mat="accent")
    B.arch([-3.3, 0.5], [-3.3, 10.5], 0.36, 0.9, 1.05, 3.0, mat="accent")
    B.ref = None

    # one-story kitchen (south) + enclosed rear porch band
    walls(-5.2, 2.58, -5.5, 0.5, 3.4)
    B.hip(-5.2, 2.58, -5.5, 0.5, 3.4, 4.4, inset=2.2, over=0.3)
    B.ref = [-1.3, -2.5]
    B.rect([2.58, -5.5], [2.58, 0.5], 0.45, 0.85, 1.35, 2.35, mat="accent")  # kitchen casement E
    B.arch([-5.2, -5.5], [-5.2, 0.5], 0.82, 0.8, 1.9, 3.0, mat="accent")      # pantry, high NW
    B.arch([-5.2, -5.5], [-5.2, 0.5], 0.35, 0.9, 1.05, 2.9, mat="accent")
    B.ref = None
    walls(-5.2, 2.58, -7.0, -5.5, 2.9)
    B.roof_quad("roof", ([-5.45, -7.2], 2.75), ([2.83, -7.2], 2.75),
                ([2.83, -5.3], 3.35), ([-5.45, -5.3], 3.35))  # shed roof
    B.ref = [-1.3, -6.2]
    B.rect([-5.2, -7.0], [2.58, -7.0], 0.5, 5.6, 1.15, 2.35, mat="accent", mullions=5)
    B.door([2.58, -7.0], [2.58, -5.5], 0.5, w=0.9, h0=0.25, h1=2.35, transom=False)
    B.ref = None

    # 1932 garage (contributing): clapboard gable, trifold doors east
    walls(-5.2, 2.58, -13.25, -7.0, 3.15, mat="trim")
    B.gable(-5.2, 2.58, -13.25, -7.0, 3.15, 5.15, axis="x", over=0.3, gable_mat="trim")
    B.ref = [-1.3, -10.1]
    for t in (0.22, 0.5, 0.78):
        B.rect([2.58, -13.25], [2.58, -7.0], t, 1.35, 0.15, 2.55, mat="accent", mullions=1)
    B.rect([-5.2, -13.25], [2.58, -13.25], 0.35, 0.85, 1.25, 2.25, mat="accent")
    B.rect([-5.2, -13.25], [2.58, -13.25], 0.68, 0.85, 1.25, 2.25, mat="accent")
    B.disc([2.58, -13.25], [2.58, -7.0], 0.5, 0.55, 3.95, "accent", 0.10, seg=12)
    B.ref = None
    return B

if __name__ == "__main__":
    write_model(REF, "Wick--Seiler House", GERS_USED, build(),
                [0.56, 0.61, 0.53, 1],    # gray-green stucco (text)
                [0.40, 0.34, 0.28, 1],    # shake roof / brick balustrade
                [0.16, 0.28, 0.22, 1],    # dark green trim (text)
                EAVE, TOP,
                "Manual model from nomination Section 7 + Photos pp.1,3,5,7,9; "
                "FOOTPRINT MISMATCH: manifest GERS 9ea0efbd is 516 N Raleigh "
                "(class garage), model rooted on house footprint GERS "
                "1adbf887 in same Overture 2026-11-18.0 cache, coordinator "
                "to rematch. Eave 7.0m / hip 8.6m from ten-foot ceilings + "
                "photo ratio (Overture ML height 4.58m superseded).",
                texture="stucco")
