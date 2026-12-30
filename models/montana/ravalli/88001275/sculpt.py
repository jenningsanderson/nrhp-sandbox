#!/usr/bin/env python3
"""MANUAL bespoke model: Erick Trosdahl House (88001275), 206 S. 7th St.,
Hamilton. Read PHYSICAL DESCRIPTION in cache .cache-nrhp-text/88001275.txt
(1987 inventory form, the nomination's Section 7 equivalent) and viewed
Photos PDF all 4 pp. (p.1 house looking east, zoomed; p.3 barn).
1.5-story wood-frame Queen Anne cottage, cross-axial plan with additions,
rubble stone foundation, broad water table, 2.5-inch clapboard, vertical
corner trim, Victorian porch full front (west) width wrapping south with
chamfered columns + scrolled brackets, square-pattern railing, 3 wood
steps, beadboard porch ceiling; two front doors (north in porch, south
in cross bay); two angle bays (front/west below porch, south with square
full gable return 12/12 + angle brackets), bays = fixed plate + transom
center, 1/1 double-hungs sides; steep gables, imbricated shingle gable
ends, Victorian bracket motif + semicircular vent in front gable (photo),
bargeboard; shed dormer on south cross angle bay; corbeled brick chimney
center; flipped-roof + gable additions east; asphalt shingles.
Footprint (OSM w1233661171, 11.3 x 12.5 m) roots massing incl. east
wing; porch built to footprint west/south edges. Contributing barn
(photo p.3) is a separate building, NOT in this footprint (flagged).
Heights: Overture ML 4.38 m is below ridge; eave 3.9 m / ridge 6.1 m
from 1.5-story massing + photo proportions (labeled inference).
Wall hue not stated, B/W photo light: pale warm grey inferred.
No photo textures.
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
from manual_common import Builder, footprint, P
import footprints
FOOTPRINTS=[
 {'gersId':'695f95b0-5fab-4015-a2bc-786771674dce','version':2,
  'outline':[[-114.1641661,46.2451484],[-114.1641514,46.2450446],[-114.1640418,46.245052],[-114.1640484,46.245099],[-114.1640187,46.245101],[-114.1640267,46.2451578],[-114.1641661,46.2451484]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "88001275", "695f95b0-5fab-4015-a2bc-786771674dce"
EAVE, RIDGE = 3.9, 6.1

class B(Builder):
    def block(self, x0, x1, y0, y1, h0, h1, mat="wall"):
        c = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]; ref = ((x0 + x1) / 2, (y0 + y1) / 2)
        for i in range(4):
            self.wall(c[i], c[(i + 1) % 4], h1, mat, h0, 0.0, ref)
        return c, ref
    def roof_quad(self, p1, p2, p3, p4, mat="roof"):
        self.g.quad(mat, P(p1[:2], p1[2]), P(p2[:2], p2[2]), P(p3[:2], p3[2]), P(p4[:2], p4[2]), u=3, v=2)
    def gable_roof(self, x0, x1, y0, y1, eave, ridge, axis, over=0.35):
        if axis == "y":  # ridge N-S, gables N/S
            cx = (x0 + x1) / 2
            self.roof_quad((x0 - over, y0 - over, eave), (x0 - over, y1 + over, eave), (cx, y1 + over, ridge), (cx, y0 - over, ridge))
            self.roof_quad((cx, y0 - over, ridge), (cx, y1 + over, ridge), (x1 + over, y1 + over, eave), (x1 + over, y0 - over, eave))
            for y in (y0, y1):
                self.g.triangle("wall", P([x0, y], eave), P([x1, y], eave), P([cx, y], ridge))
        else:  # ridge E-W, gables E/W
            cy = (y0 + y1) / 2
            self.roof_quad((x0 - over, y0 - over, eave), (x1 + over, y0 - over, eave), (x1 + over, cy, ridge), (x0 - over, cy, ridge))
            self.roof_quad((x1 + over, cy, ridge), (x0 - over, cy, ridge), (x0 - over, y1 + over, eave), (x1 + over, y1 + over, eave))
            for x in (x0, x1):
                self.g.triangle("wall", P([x, y0], eave), P([x, y1], eave), P([x, cy], ridge))
    def railing(self, a, b, ref):
        n, L = self.outward(a, b, ref)
        for h0, h1 in ((0.55, 1.45), (1.38, 1.5)):
            pass
        self.rect(a, b, 0.5, L, 1.32, 1.44, "trim", 0.02, ref)
        self.rect(a, b, 0.5, L, 0.62, 0.72, "trim", 0.02, ref)
        count = max(2, int(L / 0.28))
        for i in range(count + 1):
            self.rect(a, b, i / count, 0.055, 0.62, 1.44, "trim", 0.02, ref)
    def porch_column(self, x, y):
        self.box_at((x, y), [0.16, 2.35, 0.16], 0.62 + 2.35 / 2, "trim")
        self.box_at((x, y), [0.3, 0.18, 0.3], 3.02, "trim")  # capital / bracket block
        self.box_at((x, y), [0.26, 0.16, 0.26], 0.7, "trim")

def build():
    pts, _ = footprint(GERS)
    b = B(pts)
    # foundation + water table (main + east wing footprint approx)
    b.block(-3.0, 5.65, -5.5, 5.35, 0.0, 0.65, "roof")
    b.box_at((1.3, -0.07), [8.85, 0.16, 11.05], 0.72, "trim")
    # main block + east additions
    b.block(-2.9, 3.4, -5.4, 5.25, 0.65, EAVE)
    b.block(3.4, 5.6, -0.45, 5.3, 0.65, 3.25)          # east flipped/gable wing
    b.roof_quad((3.25, -0.6, 3.85), (5.85, -0.6, 3.25), (5.85, 5.55, 3.25), (3.25, 5.55, 3.85))  # flipped shed
    b.gable_roof(3.4, 5.6, 1.6, 5.3, 3.25, 4.55, "y", 0.25)  # east gable addition (north part)
    # main roof ridge N-S + front cross gable west
    b.gable_roof(-2.9, 3.4, -5.4, 5.25, EAVE, RIDGE, "y")
    b.gable_roof(-3.75, 0.6, -3.2, 1.2, EAVE, 6.15, "x")       # front cross gable
    # front angle bay (west, below porch): chamfered protrusion
    bay = [(-2.9, -2.55), (-3.65, -1.85), (-3.65, -0.15), (-2.9, 0.55)]
    for i in range(3):
        b.wall(bay[i], bay[i + 1], 3.05, "wall", 0.65, 0.0, (-1.0, -1.0))
    # south angle bay + its square gable return
    sbay = [(-0.6, -5.4), (-0.1, -6.05), (1.7, -6.05), (2.2, -5.4)]
    for i in range(3):
        b.wall(sbay[i], sbay[i + 1], 3.05, "wall", 0.65, 0.0, (0.8, -3.0))
    b.gable_roof(-0.1, 1.7, -6.05, -4.2, 3.05, 4.35, "y", 0.22)
    # shed dormer on south cross bay roof
    b.block(0.15, 1.45, -4.55, -3.7, 3.55, 4.35)
    b.roof_quad((0.0, -4.7, 4.5), (1.6, -4.7, 4.5), (1.6, -3.55, 4.85), (0.0, -3.55, 4.85))
    b.window((0.15, -4.55), (1.45, -4.55), 0.5, 0.95, 3.75, 4.28, mullions=1, ref=(0.8, -3.0))
    # porch: west full width + south wrap, low hip-ish roof, deck
    b.box_at((-4.15, -0.07), [2.6, 0.18, 11.0], 0.56, "trim")          # west deck
    b.box_at((-1.9, -5.95), [7.1, 0.18, 1.15], 0.56, "trim")           # south deck
    # porch roof slopes (west + south, mitered corner)
    b.roof_quad((-5.55, -6.55, 3.08), (-5.55, 5.45, 3.08), (-2.85, 5.45, 3.62), (-2.85, -5.35, 3.62))
    b.roof_quad((-5.55, -6.55, 3.08), (1.75, -6.55, 3.08), (1.75, -5.35, 3.62), (-2.85, -5.35, 3.62))
    cols_w = [-5.05, -3.35, -1.65, 0.05, 1.75, 3.45, 5.05]
    for y in cols_w:
        b.porch_column(-5.3, y)
    for x in (-3.6, -1.9, -0.2, 1.5):
        b.porch_column(x, -6.3)
    # railings west (gap at north door steps y~3.4-4.4) + south
    b.railing((-5.3, -5.05), (-5.3, 3.35), (0, 0))
    b.railing((-5.3, 4.45), (-5.3, 5.05), (0, 0))
    b.railing((-5.3, -6.3), (1.5, -6.3), (0, 0))
    b.steps((-5.3, 3.35), (-5.3, 4.45), 0.5, w=1.1, top=0.62, nsteps=3, ref=(0, 0))
    # enclosed north porch portion (drop-lap, text integrity note)
    b.wall((-5.3, 3.45), (-2.9, 3.45), 3.08, "wall", 0.65, 0.0, (0, 0))
    # front doors: north in porch, south in cross bay wall
    west = ((-2.9, -5.4), (-2.9, 5.25))
    b.door(west[0], west[1], 0.82, w=1.0, h0=0.65, h1=2.85, ref=(0.25, 0), transom_h=0.4)
    b.door(west[0], west[1], 0.30, w=1.0, h0=0.65, h1=2.85, ref=(0.25, 0), transom_h=0.4)
    # angle bay windows: fixed plate + transom center, 1/1 sides
    b.window(bay[1], bay[2], 0.5, 1.05, 1.15, 2.75, mullions=1, transom=True, ref=(-1.0, -1.0))
    b.window(bay[0], bay[1], 0.5, 0.62, 1.15, 2.75, ref=(-1.0, -1.0))
    b.window(bay[2], bay[3], 0.5, 0.62, 1.15, 2.75, ref=(-1.0, -1.0))
    b.window(sbay[1], sbay[2], 0.5, 1.05, 1.15, 2.75, mullions=1, transom=True, ref=(0.8, -3.0))
    b.window(sbay[0], sbay[1], 0.5, 0.55, 1.15, 2.75, ref=(0.8, -3.0))
    b.window(sbay[2], sbay[3], 0.5, 0.55, 1.15, 2.75, ref=(0.8, -3.0))
    # north + south + east windows
    north = ((-2.9, 5.25), (3.4, 5.25))
    for t in (0.25, 0.62):
        b.window(north[0], north[1], t, 0.85, 1.3, 2.85, ref=(0.25, 0))
    b.window(north[0], north[1], 0.44, 0.7, 4.35, 5.35, ref=(0.25, 0))  # gable window
    south = ((3.4, -5.4), (-2.9, -5.4))
    b.window(south[0], south[1], 0.18, 0.85, 1.3, 2.85, ref=(0.25, 0))
    east = ((5.6, -0.45), (5.6, 5.3))
    for t in (0.3, 0.68):
        b.window(east[0], east[1], t, 0.85, 1.3, 2.7, ref=(4.5, 2.4))
    b.window((3.4, -0.45), (5.6, -0.45), 0.5, 0.85, 1.3, 2.7, ref=(4.5, 2.4))
    # front gable semicircular vent + bargeboard hint
    b.disc((-3.75, -3.2), (-3.75, 1.2), 0.5, 0.85, 5.2, "accent", 0.09, ref=(0, -1.0))
    b.disc((-3.75, -3.2), (-3.75, 1.2), 0.5, 0.6, 5.2, "trim", 0.11, ref=(0, -1.0))
    # corbeled brick chimney, center
    b.box_at((-0.4, 2.6), [0.62, 2.6, 0.62], 5.35, "accent")
    b.box_at((-0.4, 2.6), [0.85, 0.26, 0.85], 6.72, "accent")
    b.box_at((-0.4, 2.6), [0.7, 0.14, 0.7], 6.92, "trim")
    return b

def main():
    b = build()
    write_model(REF, "Trosdahl, Erick, House", GERS, b,
                [0.82, 0.80, 0.74, 1], [0.40, 0.40, 0.42, 1], [0.30, 0.20, 0.16, 1],
                EAVE, RIDGE,
                "Manual model from nomination description + photos; Overture footprint roots it, "
                "eave 3.9m/ridge 6.1m inferred (ML height 4.38m below ridge), barn not in footprint.",
                texture="clapboard")

if __name__ == "__main__":
    main()
