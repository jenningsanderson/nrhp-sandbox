#!/usr/bin/env python3
"""MANUAL bespoke model: Mill House (92001764), Lewistown / Spring Creek.

Sculpted from nomination Section 7 (.cache-nrhp-text/92001764.txt) and
Photos PDF pp.1,3,5,7 viewed from cache, NOT the generic generator.
No photo textures, no NPS fetch.
Evidence: coursed ashlar locally-quarried sandstone, pitched exposed
stone faces, raised wide flat mortar; dominant two-story steeply
gabled rectangular mass parallel to/bridging creek; one-story medium
gable stone wing perpendicular, about half width, into bank, concrete
foundation; central stair at wing intersection under projection of
two-story roof, wood-frame vertical cedar siding above one-story roof;
one-story flat tar/gravel elements across streamside front (deck only)
turning downstream corner full length of combined wings (rooms, recessed
entry/carport in deeper part); full-width one-story shed addition across
upstream end; wood-shake gable roofs, shake ridges, plumb fascia, boxed
soffit; jack-arch lintels with voussoirs/keystones flush, single stone
sills; upper stone windows original 6/6 double-hung with decorative
shutters; streamside symmetrical three upper openings, centered French
doors below with large opening each side; brick chimney from one-story
wing ridge, larger pair of metal chimneys in wood enclosures from
two-story roof near wing intersection. Photos: p.1 streamside front,
flat canopy over railed deck, dark vertical-siding flat addition at
left with large windows; p.3 downstream gable end, two shuttered upper
windows + small attic window, dark flat-roof addition across; p.5
upstream/back, shake roofs, brick wing chimney, stair projection;
p.7 gable end + shed addition left, one-story stone wing right with
stone basement.
FOOTPRINT MISMATCH FLAGGED: Microsoft ML footprint (28.3x22.6m bbox,
local theta=23deg) merges main, wing, deck canopy and flat additions
into one stepped polygon; masses below are placed inside it (main
along local X, streamside +Y, wing projecting -Y, flat side addition
+Y/-Y east block) and are approximate where ML edges merge roofs.
Overture height 3.77m rejected (below two-story eave); main eave
5.7m/ridge 8.4m, wing eave 3.3m/ridge 5.5m by photo proportion.
Outbuildings (garages) are separate, not in footprint, not modeled.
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
 {'gersId':'3161c23c-15a5-45af-92e4-ab6ab89d94ff','version':4,
  'outline':[[-109.3582299,47.0192814],[-109.3581502,47.0193043],[-109.3581837,47.0193586],[-109.3580402,47.0193998],[-109.3580789,47.0194625],[-109.3581791,47.0194338],[-109.3582114,47.019486],[-109.3584132,47.0194281],[-109.3583512,47.0193277],[-109.3582725,47.0193503],[-109.3582299,47.0192814]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import write_model

REF, GERS = "92001764", "3161c23c-15a5-45af-92e4-ab6ab89d94ff"
THETA = math.radians(23)
# local masses: main, wing, flat-east, shed-west (see docstring)
MX0, MX1, MY0, MY1 = -9.6, 5.5, -1.8, 6.6      # two-story stone main
MEAVE, MRIDGE = 5.7, 8.4
WX0, WX1, WY0, WY1 = -4.6, 2.0, -11.7, -1.8    # one-story stone wing
WEAVE, WRIDGE = 3.3, 5.5

def rotate(B):
    c, s = math.cos(THETA), math.sin(THETA)
    for bucket in B.g.materials.values():
        pos, nor = bucket["positions"], bucket["normals"]
        for i in range(0, len(pos), 3):
            px, py = pos[i], -pos[i + 2]
            pos[i], pos[i + 2] = px * c - py * s, -(px * s + py * c)
            px, py = nor[i], -nor[i + 2]
            nor[i], nor[i + 2] = px * c - py * s, -(px * s + py * c)

def build():
    pts, _ = footprint(GERS)
    B = Builder(pts); g = B.g

    def quad(mat, a, b, c, d):
        g.quad(mat, P(a[0], a[1]), P(b[0], b[1]), P(c[0], c[1]), P(d[0], d[1]), u=4, v=2)
    def block(x0, x1, y0, y1, h, mat="wall", h0=0.0):
        ctr = [(x0 + x1) / 2, (y0 + y1) / 2]
        for a, b in [([x0, y1], [x1, y1]), ([x1, y1], [x1, y0]),
                     ([x1, y0], [x0, y0]), ([x0, y0], [x0, y1])]:
            B.wall(a, b, h, mat, h0, 0.0, ref=ctr)
        return ctr
    def gable_x(x0, x1, y0, y1, eave, ridge, gable_mat="wall", over=0.35):
        """Ridge along X; stone gable triangles at ends."""
        ry = (y0 + y1) / 2
        quad("roof", ([x0 - over, y0 - over], eave), ([x1 + over, y0 - over], eave),
             ([x1 + over, ry], ridge), ([x0 - over, ry], ridge))
        quad("roof", ([x1 + over, y1 + over], eave), ([x0 - over, y1 + over], eave),
             ([x0 - over, ry], ridge), ([x1 + over, ry], ridge))
        for x in (x0, x1):
            g.triangle(gable_mat, P([x, y0], eave), P([x, y1], eave), P([x, ry], ridge))
        B.box_at([(x0 + x1) / 2, ry], [x1 - x0 + 2 * over, 0.16, 0.4], ridge + 0.05, "roof")
    def gable_y(x0, x1, y0, y1, eave, ridge, gable_mat="wall", over=0.35):
        rx = (x0 + x1) / 2
        quad("roof", ([x1 + over, y0 - over], eave), ([x1 + over, y1 + over], eave),
             ([rx, y1 + over], ridge), ([rx, y0 - over], ridge))
        quad("roof", ([x0 - over, y1 + over], eave), ([x0 - over, y0 - over], eave),
             ([rx, y0 - over], ridge), ([rx, y1 + over], ridge))
        for y in (y0, y1):
            g.triangle(gable_mat, P([x0, y], eave), P([x1, y], eave), P([rx, y], ridge))
        B.box_at([rx, (y0 + y1) / 2], [0.4, 0.16, y1 - y0 + 2 * over], ridge + 0.05, "roof")
    def win66(a, b, t, w, h0, h1, ref, shutters=False):
        """6/6 double-hung, jack-arch lintel + keystone, stone sill."""
        B.rect(a, b, t, w + 0.34, h1, h1 + 0.24, "trim", 0.06, ref=ref)   # jack arch
        B.rect(a, b, t, 0.2, h1, h1 + 0.34, "trim", 0.09, ref=ref)        # keystone
        B.window(a, b, t, w, h0, h1, mullions=2, transom=True, ref=ref)
        if shutters:
            n, L = B.outward(a, b, ref)
            for sgn in (-1, 1):
                tt = t + sgn * (w / 2 + 0.28) / L
                B.rect(a, b, tt, 0.42, h0, h1, "accent", 0.05, ref=ref)

    # ---------- two-story stone main ----------
    mctr = block(MX0, MX1, MY0, MY1, MEAVE)
    block(MX0 - 0.06, MX1 + 0.06, MY0 - 0.06, MY1 + 0.06, 0.85, "roof")  # stone found.
    gable_x(MX0, MX1, MY0, MY1, MEAVE, MRIDGE)
    front = ([MX0, MY1], [MX1, MY1]); back = ([MX1, MY0], [MX0, MY0])
    east_g = ([MX1, MY1], [MX1, MY0]); west_g = ([MX0, MY0], [MX0, MY1])
    for t in (0.22, 0.5, 0.78):                      # 3 symmetrical upper, shutters
        win66(front[0], front[1], t, 1.05, 3.85, 5.35, mctr, shutters=True)
    for t in (0.3, 0.7):                             # back upper (photo p.5)
        win66(back[0], back[1], t, 1.05, 3.85, 5.35, mctr)
    for a, b in (east_g, west_g):                    # gable ends: 2 upper + attic
        for t in (0.3, 0.7):
            win66(a, b, t, 1.0, 3.85, 5.35, mctr, shutters=True)
        B.window(a, b, 0.5, 0.45, 6.7, 7.6, ref=mctr)
    # streamside ground: centered French doors + large opening each side
    B.door(front[0], front[1], 0.5, w=1.7, h0=0.85, h1=3.0, ref=mctr)
    for t in (0.22, 0.78):
        B.window(front[0], front[1], t, 1.6, 1.15, 3.0, mullions=1, ref=mctr)
    # pair of metal chimneys in wood enclosures near wing intersection
    for dx in (-1.6, 0.4):
        B.box_at([dx, 2.4], [0.85, 1.9, 0.85], MRIDGE + 0.35, "accent")
        B.box_at([dx, 2.4], [1.0, 0.18, 1.0], MRIDGE + 1.32, "trim")

    # ---------- one-story stone wing (perpendicular, -Y) ----------
    wctr = block(WX0, WX1, WY0, WY1, WEAVE)
    block(WX0 - 0.06, WX1 + 0.06, WY0 - 0.06, WY1 + 0.06, 0.7, "roof")
    gable_y(WX0, WX1, WY0, WY1, WEAVE, WRIDGE)
    w_east = ([WX1, WY1], [WX1, WY0]); w_west = ([WX0, WY0], [WX0, WY1])
    w_end = ([WX0, WY0], [WX1, WY0])
    for a, b in (w_east, w_west):
        for t in (0.25, 0.55, 0.85):
            win66(a, b, t, 0.95, 1.25, 2.75, wctr)
        B.window(a, b, 0.4, 0.7, 0.25, 0.95, ref=wctr)   # basement (p.7)
    win66(w_end[0], w_end[1], 0.5, 0.95, 1.25, 2.75, wctr)
    B.window(w_end[0], w_end[1], 0.5, 0.45, 3.9, 4.6, ref=wctr)
    # brick chimney from wing ridge
    B.box_at([-1.3, -6.5], [0.8, 2.0, 0.8], WRIDGE + 0.5, "wall")
    B.box_at([-1.3, -6.5], [0.98, 0.2, 0.98], WRIDGE + 1.5, "trim")
    # central stair projection, vertical cedar siding, under main roof proj.
    sctr = block(2.0, 4.3, -3.6, MY0, 6.1, "roof")
    quad("roof", ([1.8, -3.8], 6.1), ([4.5, -3.8], 6.1),
         ([4.5, MY0], 6.9), ([1.8, MY0], 6.9))
    B.window([2.0, -3.6], [4.3, -3.6], 0.5, 0.7, 4.2, 5.4, ref=sctr)

    # ---------- flat streamside deck canopy + railed deck ----------
    B.box_at([(-11.06 + 5.5) / 2, 7.65], [16.56, 0.22, 2.1], 3.15, "accent")
    B.box_at([(-11.06 + 5.5) / 2, 7.65], [16.56, 0.18, 2.1], 0.95, "roof")  # deck
    for x in range(-10, 6, 2):                        # canopy posts + railing
        B.column([x + 0.5, 8.55], 0.07, 1.0, 3.05, "accent")
    B.box_at([(-11.06 + 5.5) / 2, 8.62], [16.4, 0.09, 0.09], 1.95, "trim")
    B.box_at([(-11.06 + 5.5) / 2, 8.62], [16.4, 0.07, 0.07], 1.45, "trim")
    for x in [i * 0.9 - 10.6 for i in range(18)]:
        B.box_at([x, 8.62], [0.06, 0.95, 0.06], 1.5, "trim")
    B.steps(front[0], front[1], 0.18, w=1.6, top=0.95, nsteps=4, ref=mctr)

    # ---------- flat-roof side addition (east block, dark siding) ----------
    ectr = block(5.5, 13.78, -5.24, 2.29, 3.0, "accent")
    B.box_at([(5.5 + 13.78) / 2, (-5.24 + 2.29) / 2], [8.7, 0.24, 7.95], 3.12, "roof")
    e_east = ([13.78, 2.29], [13.78, -5.24]); e_north = ([5.5, 2.29], [13.78, 2.29])
    e_south = ([13.78, -5.24], [5.5, -5.24])
    for t in (0.25, 0.55, 0.85):
        B.window(e_east[0], e_east[1], t, 1.4, 1.1, 2.6, mullions=1, ref=ectr)
    B.window(e_north[0], e_north[1], 0.35, 1.8, 1.0, 2.6, mullions=1, ref=ectr)
    B.door(e_north[0], e_north[1], 0.75, w=1.0, h0=0.2, h1=2.4, ref=ectr)
    B.rect(e_south[0], e_south[1], 0.5, 3.2, 0.1, 2.55, "roof", 0.06, ref=ectr)  # carport
    B.window(e_south[0], e_south[1], 0.12, 1.2, 1.1, 2.6, ref=ectr)

    # ---------- shed addition across upstream (west) end ----------
    uctr = block(-11.06, MX0, -3.35, MY1, 2.9, "accent")
    quad("roof", ([-11.3, -3.6], 2.9), ([MX0 + 0.2, -3.6], 3.7),
         ([MX0 + 0.2, 6.8], 3.7), ([-11.3, 6.8], 2.9))
    u_west = ([-11.06, -3.35], [-11.06, MY1])
    for t in (0.3, 0.55, 0.8):
        B.window(u_west[0], u_west[1], t, 1.3, 1.05, 2.5, mullions=1, ref=uctr)
    rotate(B)
    return B

def main():
    B = build()
    write_model(REF, "Mill House", GERS, B,
                [0.72, 0.64, 0.52, 1],    # coursed ashlar sandstone
                [0.45, 0.40, 0.34, 1],    # wood shake / tar-gravel flat
                [0.30, 0.24, 0.18, 1],    # dark vertical siding / shutters
                MEAVE, MRIDGE + 1.4,
                "Manual model from nomination Section 7 + Photos PDF "
                "pp.1,3,5,7; main eave 5.7m/ridge 8.4m by photo (Overture "
                "3.77m rejected). FOOTPRINT MISMATCH: ML polygon merges "
                "main/wing/deck/additions; masses placed inside it. No "
                "generic generator, no photo textures.",
                texture="ashlar")

if __name__ == "__main__":
    main()
