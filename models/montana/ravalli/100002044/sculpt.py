#!/usr/bin/env python3
"""MANUAL bespoke: Boulder Point Lookout (100002044), 1937 L-4, Bitterroot NF.
Photos PDF absent (NPS returns 'Unknown Asset' PNG, fetched 2026-12-17);
nomination photos are in Text PDF pp.16-17,20-25 viewed (west wall looking
east; east/front wall looking west; catwalk detail). Evidence: 14x14ft
(4.27m) wood-frame cab, pyramidal cedar-shake roof, atop 10ft (3.05m) log
tower, drop siding lower walls (white, weathered), 5 nine-light windows on
N/S/W walls, east wall door at north end + 4 nine-light windows south of it,
board-batten storm door, shutters (closed E in photo, removed W + E half N),
catwalk with safety railing all round, cross-braced log legs on concrete
footings, single-flight stair NW corner base to catwalk (along north face
in photos), log stringers/board treads, stainless stovepipe above north
roof slope, lightning protection. Outhouse 200ft E is contributing but NOT
modeled (matched building only). FOOTPRINT: OSM polygon 7.6x7.2m vs cab
4.27m / catwalk ~6.1m - oversized, model is evidence form centered.
Heights: deck 3.05m (text), eave 5.6m, roof apex 6.7m, stovepipe 7.5m.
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
 {'gersId':'5db72624-a8db-4146-807c-b345fe3437e8','version':2,
  'outline':[[-114.2889474,45.8378301],[-114.2890397,45.8378262],[-114.2890345,45.8377646],[-114.2889422,45.8377684],[-114.2889474,45.8378301]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100002044", "5db72624-a8db-4146-807c-b345fe3437e8"
DECK, EAVE, APEX, TOTAL = 3.05, 5.6, 6.7, 7.5
H = 2.135          # cab half-width (14ft)
D = 3.05           # catwalk half-width
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def beam(p1, p2, w, mat="accent"):
        # square prism between plan/height points (x,y,h)
        a = [p1[0], p1[2], -p1[1]]; bb = [p2[0], p2[2], -p2[1]]
        v = [bb[i]-a[i] for i in range(3)]; L = math.sqrt(sum(x*x for x in v))
        v = [x/L for x in v]
        ref = [0, 1, 0] if abs(v[1]) < 0.9 else [1, 0, 0]
        u = [v[1]*ref[2]-v[2]*ref[1], v[2]*ref[0]-v[0]*ref[2], v[0]*ref[1]-v[1]*ref[0]]
        ul = math.sqrt(sum(x*x for x in u)); u = [x/ul*w/2 for x in u]
        wv = [v[1]*u[2]-v[2]*u[1], v[2]*u[0]-v[0]*u[2], v[0]*u[1]-v[1]*u[0]]
        corners = []
        for base in (a, bb):
            corners.append([[base[i]+s1*u[i]+s2*wv[i] for i in range(3)]
                            for s1, s2 in [(1, 1), (1, -1), (-1, -1), (-1, 1)]])
        for k in range(4):
            g.quad(mat, corners[0][k], corners[0][(k+1) % 4],
                   corners[1][(k+1) % 4], corners[1][k])
    # log tower legs, splayed, concrete footings
    leg_top = [(sx*2.45, sy*2.45) for sx in (-1, 1) for sy in (-1, 1)]
    leg_bot = [(sx*2.95, sy*2.95) for sx in (-1, 1) for sy in (-1, 1)]
    for (tx, ty), (bx, by) in zip(leg_top, leg_bot):
        beam((bx, by, 0.15), (tx, ty, DECK), 0.34)
        B.box("trim", bx-0.35, bx+0.35, by-0.35, by+0.35, 0, 0.3)
    # X cross-bracing each tower face + horizontal girts
    faces_xy = [((-2.95, -2.95), (2.95, -2.95), (-2.45, -2.45), (2.45, -2.45)),
                ((2.95, -2.95), (2.95, 2.95), (2.45, -2.45), (2.45, 2.45)),
                ((2.95, 2.95), (-2.95, 2.95), (2.45, 2.45), (-2.45, 2.45)),
                ((-2.95, 2.95), (-2.95, -2.95), (-2.45, 2.45), (-2.45, -2.45))]
    for b1, b2, t1, t2 in faces_xy:
        beam((b1[0], b1[1], 0.45), (t2[0], t2[1], DECK-0.25), 0.17)
        beam((b2[0], b2[1], 0.45), (t1[0], t1[1], DECK-0.25), 0.17)
        beam((b1[0], b1[1], 0.5), (b2[0], b2[1], 0.5), 0.16)
    # catwalk deck planks + edge beams
    B.box("accent", -D, D, -D, D, DECK-0.22, DECK)
    for i in range(9):
        y = -D + i*(2*D/8)
        B.box("trim", -D, D, y-0.03, y+0.03, DECK, DECK+0.025)
    # cab walls: white drop siding lower, window band above
    cab = {"S": ([-H, -H], [H, -H]), "E": ([H, -H], [H, H]),
           "N": ([H, H], [-H, H]), "W": ([-H, H], [-H, -H])}
    for a, bb in cab.values():
        B.wall(a, bb, EAVE, "wall", DECK, 0)
        B.strip(a, bb, DECK+0.95, DECK+1.08, "trim", 0.06)   # window sill rail
        B.strip(a, bb, EAVE-0.18, EAVE, "trim", 0.06)
    # 5 nine-light windows N/S/W; east: door N end + 4 windows (shutters closed)
    for face in ("S", "N", "W"):
        a, bb = cab[face]
        for i in range(5):
            B.rect(a, bb, (i+0.5)/5, 0.68, DECK+1.12, EAVE-0.28, mullions=2)
    a, bb = cab["E"]
    for i in range(4):  # shuttered white panels south of door (photo p.17)
        B.rect(a, bb, (i+0.5)/5, 0.68, DECK+1.12, EAVE-0.28, mat="trim", mullions=0)
    B.door(a, bb, 0.9, w=0.78, h0=DECK+0.02, h1=EAVE-0.35, transom=False)
    # pyramidal shake roof + stovepipe north slope + lightning rod
    B.hip(-H, H, -H, H, EAVE, APEX, H+0.42, mat="roof", over=0.42)
    g.cylinder("accent", [0.7, APEX-0.55, -1.15], 0.11, 1.25, segments=10)
    g.cylinder("accent", [0, APEX-0.05, 0], 0.025, 0.55, segments=6)
    # catwalk railing: posts, two rails, diagonal braces at corners
    for sx in (-1, 1):
        for sy in (-1, 1):
            beam((sx*D, sy*D, DECK), (sx*D, sy*D, DECK+1.05), 0.11, "trim")
            beam((sx*D, sy*D, DECK+0.1), (sx*(D-0.85), sy*D, DECK+1.0), 0.08, "trim")
            beam((sx*D, sy*D, DECK+0.1), (sx*D, sy*(D-0.85), DECK+1.0), 0.08, "trim")
    rail = [((-D, -D), (D, -D)), ((D, -D), (D, D)), ((D, D), (-D, D)), ((-D, D), (-D, -D))]
    for a, bb in rail:
        for h in (DECK+0.55, DECK+1.05):
            beam((a[0], a[1], h), (bb[0], bb[1], h), 0.09, "trim")
        for t in (0.25, 0.5, 0.75):
            x, y = a[0]+(bb[0]-a[0])*t, a[1]+(bb[1]-a[1])*t
            beam((x, y, DECK), (x, y, DECK+1.05), 0.09, "trim")
    # single-flight stair along north face: NW ground -> NE catwalk
    n = 11
    for i in range(n):
        x = -2.75 + i*0.52; h = 0.28 + i*(DECK-0.28)/n
        B.box("accent", x-0.26, x+0.26, D-0.15, D+0.75, h-0.07, h)
    beam((-3.0, D+0.3, 0.15), (2.6, D+0.3, DECK-0.1), 0.18)       # stringer
    beam((-3.0, D+0.72, 1.0), (2.6, D+0.72, DECK+0.85), 0.08, "trim")  # handrail
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Boulder Point Lookout", GERS, B,
        [0.88, 0.86, 0.80, 1], [0.40, 0.33, 0.27, 1], [0.30, 0.24, 0.18, 1],
        EAVE, TOTAL,
        "Manual bespoke from S7 + Text-PDF photos pp.16-17 viewed (Photos PDF absent/Unknown Asset). 14x14ft cab on 10ft cross-braced log tower, catwalk+railing, 5 nine-light windows/side, east door+shutters, pyramidal shake roof, stovepipe. Eave 5.6m total 7.5m (pipe). OSM footprint 7.6x7.2m oversized vs cab/catwalk - evidence form centered, flagged. Outhouse not modeled. No generator, no photo textures.",
        texture="clapboard")
