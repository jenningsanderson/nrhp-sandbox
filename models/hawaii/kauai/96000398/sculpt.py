#!/usr/bin/env python3
"""Yamase Building, 4493 Moana Rd, Waimea (c.1921, builder Murakama/Murukama).
Nomination Section 7: two-story wood-frame tongue-and-groove on a corner lot;
form follows the curvature of the corner, a rounded two-story block topped
by a rectangular wood-shingle gable roof with small hip ends, cantilevering
approximately 20 feet from the first-floor supporting wall at the corner;
louvered vents in tongue-and-groove gable ends; balcony follows the rounded
form, cantilevered approximately 6 feet, thin wood posts and railing
suspended from the large roof overhang, verandah-like exterior circulation;
six-over-six windows and shoji-like paned sliding doors above; commercial
level two-over-two windows and double doors to two commercial spaces.
Photos (3): rounded corner balcony with white railing, posts to the deep
eave, gable vent, storefront doors/windows below, exterior stair on the side
street, side extension. Footprint: nearest Overture GERS 1dd4c419, 30.2 m
from NRHP point, plain 12.8x9.0 m rectangle, next candidate 284 m+ away -
assumptive match, flagged; rectangle does not capture the rounded corner,
which is sculpted over it per text/photos. Stage 5 (judge fix, JUDGE.md held
3.20): roof pulled back to the photo eave depth - eave rectangle
14.05x10.25 m in plan, ~0.6 m past walls/deck on every side, so the deep
cantilever exists only diagonally at the rounded corner (~4.6 m from the
curved upper wall to the rectangular roof corner) instead of as an oversized
slab; upper walls inset 1.85 m (6 ft) behind the deck edge on both street
faces so the balcony wrap and rounded corner read clearly, with balustrade,
evenly spaced posts and even upper bays on both faces. Side extension
(photo 3 of 3) still not separately modelled - omission noted in README.
Sculpt origin = footprint ring vertex-mean anchor, never the NRHP point."""
import math, sys
from pathlib import Path
REF="96000398"; NAME="Yamase Building"; GERS="1dd4c419-8cdb-4479-9b16-37c70120bbf3"
EAVE=6.6; TOTAL=9.2
WALL=[0.62,0.58,0.50,1]; ROOF=[0.32,0.28,0.24,1]; ACCENT=[0.20,0.24,0.26,1]; TEXTURE="clapboard"
ANCHOR=(-159.66911729999998,21.957437925)
FOOTPRINTS=[
 {'gersId': '1dd4c419-8cdb-4479-9b16-37c70120bbf3', 'version': 1, 'outline': [[-159.6690476, 21.9574655], [-159.6691687, 21.9574895], [-159.669187, 21.9574104], [-159.6690659, 21.9573863], [-159.6690476, 21.9574655]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Frame, footprint_from_wkb, ModelSpec, write_model, polygon_cap
PTS=footprint_from_wkb("01030000000100000005000000f42e83d668f563c05d8c81751cf5354038407ad469f563c06ec328081ef5354011fddafa69f563c0acd914d918f53540cdebe3fc68f563c07123c04417f53540f42e83d668f563c05d8c81751cf53540",ANCHOR[0],ANCHOR[1])
from manual_lib import Builder

def build():
    B = Builder(PTS)
    # Frame u along the 12.8 m footprint axis (-12 deg), v across 9.0 m.
    # Street corner / rounded end at (+u,+v); balcony wraps the +u gable-end
    # face and the +v long face, joining at the rounded corner (photos 1, 2).
    F = Frame(0, 0, -12)
    CU, CV = 1.55, -0.35          # rounded-corner arc centre
    def arc(r, a0, a1, n=8):
        return [(CU + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
                 CV + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    def poly_walls(pts, h, mat="wall", h0=0.0):
        for i in range(len(pts)):
            a, b = F.seg(*pts[i], *pts[(i + 1) % len(pts)])
            B.wall(a, b, h, mat, h0, 0)
    # --- ground commercial block: rounded corner r=4.85 to deck edge ---
    ground = [(-6.4, -4.5), (6.4, -4.5), (6.4, CV)] + arc(4.85, 0, 90) + [(-6.4, 4.5)]
    poly_walls(ground, 3.4)
    # balcony deck: cap over the ground block at upper-floor level, edge
    # strip; deck edge is the ground outline, 1.85 m (6 ft) proud of the
    # inset upper walls on both street faces and around the arc
    polygon_cap(B, [F.T(u, v) for u, v in ground], 3.58, mat="trim")
    for i in range(len(ground)):
        a, b = F.seg(*ground[i], *ground[(i + 1) % len(ground)])
        B.strip(a, b, 3.4, 3.58, "trim", 0.0)
        B.strip(a, b, 3.28, 3.46, "trim", 0.06)     # story band
        B.strip(a, b, 0.0, 0.35, "trim", 0.06)      # concrete footing band
    # --- upper block inset behind the balcony on both street faces ---
    upper = [(-6.4, -4.5), (4.55, -4.5), (4.55, CV)] + arc(3.0, 0, 90) + [(-6.4, 2.65)]
    poly_walls(upper, EAVE, h0=3.4)
    # --- roof at photo eave depth: rectangular gable, small hip ends,
    # ridge offset toward the balcony side over the inset upper block;
    # eave ~0.6 m past deck/walls, deep cantilever only at the corner ---
    RV = -0.925                                    # ridge v (centre of upper block)
    F.quad3(B, [(-7.0, -5.1, EAVE), (7.05, -5.1, EAVE), (6.4, RV, TOTAL), (-6.35, RV, TOTAL)], "roof")
    F.quad3(B, [(7.05, 5.15, EAVE), (-7.0, 5.15, EAVE), (-6.35, RV, TOTAL), (6.4, RV, TOTAL)], "roof")
    F.tri(B, (7.05, -5.1, EAVE), (7.05, 5.15, EAVE), (6.4, RV, TOTAL), "roof")   # small hip end
    F.tri(B, (-7.0, 5.15, EAVE), (-7.0, -5.1, EAVE), (-6.35, RV, TOTAL), "roof")
    # gable-end walls under the hip ends (louvered vents below)
    F.tri(B, (4.55, -4.5, EAVE), (4.55, 2.65, EAVE), (4.55, RV, 8.85), "wall")
    F.tri(B, (-6.4, 2.65, EAVE), (-6.4, -4.5, EAVE), (-6.4, RV, 8.85), "wall")
    # --- balcony railing + balusters + thin posts to the eave, wrapping
    # both street faces and the rounded corner at even post spacing ---
    rail = [(6.28, -4.38), (6.28, CV)] + arc(4.73, 0, 90) + [(-6.28, 4.38)]
    for i in range(len(rail) - 1):
        a, b = F.seg(*rail[i], *rail[i + 1])
        B.strip(a, b, 4.42, 4.58, "trim", 0.03)    # top rail
        B.strip(a, b, 3.66, 3.78, "trim", 0.03)    # bottom rail
        n = max(1, round(math.dist(rail[i], rail[i + 1]) / 0.42))
        for k in range(n + 1):                     # balusters (photo white railing)
            u = rail[i][0] + (rail[i + 1][0] - rail[i][0]) * k / n
            v = rail[i][1] + (rail[i + 1][1] - rail[i][1]) * k / n
            F.box_at(B, u, v, 0.055, 0.055, 3.62, 4.46, mat="trim")
    posts = [(6.28, -4.38), (6.28, -2.4), (6.28, -0.42)]
    posts += arc(4.73, 15, 75, n=4)[::1]           # corner posts on the arc
    posts += [(1.55, 4.38), (-0.6, 4.38), (-2.75, 4.38), (-4.9, 4.38), (-6.28, 4.38)]
    for u, v in posts:
        F.col(B, u, v, 3.58, EAVE - 0.12, r=0.06, mat="trim")
    # --- openings in even bays on both street faces ---
    # ground +v (main highway): window / double door / window / double door
    a, b = F.seg(-6.4, 4.55, CU, 4.55)
    for u in (-5.4, -1.4):
        B.rect(a, b, (u + 6.4) / 7.95, 1.5, 0.85, 2.7, mullions=2)
    for u in (-3.4, 0.6):
        B.door(a, b, (u + 6.4) / 7.95, 1.5, 0.12, 2.7, double=True)
    # ground +u (side street gable end): window + double door, even bays
    a, b = F.seg(6.45, -4.5, 6.45, CV)
    B.rect(a, b, 0.27, 1.4, 0.85, 2.7, mullions=2)
    B.door(a, b, 0.75, 1.5, 0.12, 2.7, double=True)
    # ground rounded corner: storefront door on the arc chord
    p, q = arc(4.85, 32, 58, n=1)
    a, b = F.seg(*p, *q)
    B.door(a, b, 0.5, 1.3, 0.12, 2.65, double=True)
    # ground -v (stair side): even 2/2 windows
    a, b = F.seg(6.4, -4.55, -6.4, -4.55)
    for tt in (0.14, 0.38, 0.62, 0.86):
        B.rect(a, b, tt, 1.4, 0.9, 2.65, mullions=2)
    # upper +v: four even shoji-like sliding doors to the balcony
    a, b = F.seg(-6.4, 2.7, CU, 2.7)
    for u in (-5.4, -3.4, -1.4, 0.6):
        B.door(a, b, (u + 6.4) / 7.95, 1.4, 3.65, 5.95, double=True, transom=False)
    # upper +u: two even sliding doors to the balcony
    a, b = F.seg(4.6, -4.5, 4.6, CV)
    for tt in (0.27, 0.75):
        B.door(a, b, tt, 1.3, 3.65, 5.95, double=True, transom=False)
    # upper rounded corner: 6/6 windows on arc chords
    for a0, a1 in [(14, 40), (50, 76)]:
        p, q = arc(3.0, a0, a1, n=1)
        a, b = F.seg(*p, *q)
        B.rect(a, b, 0.5, 1.0, 4.15, 5.95)
    # upper -v: five even 6/6 windows (stair side, photo 2)
    a, b = F.seg(4.55, -4.55, -6.4, -4.55)
    for tt in (0.1, 0.3, 0.5, 0.7, 0.9):
        B.rect(a, b, tt, 1.15, 4.15, 5.95)
    # louvered gable vents, centred on the ridge
    for u in (4.62, -6.47):
        a, b = F.seg(u, RV - 0.55, u, RV + 0.55)
        B.arch(a, b, 0.5, 0.62, 7.35, 8.35, mat="accent")
    # exterior stair up the side street (-v) toward the balcony (photo 2)
    for i in range(9):
        u = -5.9 + i * 0.62; h = 0.42 * (i + 1)
        F.box_at(B, u, -5.35, 0.66, 1.5, h - 0.42, h, mat="trim")
    F.quad3(B, [(-6.2, -6.05, 1.15), (-0.6, -6.05, 4.75),
                (-0.6, -5.95, 4.75), (-6.2, -5.95, 1.15)], "trim")  # stair rail
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two-story; balcony wraps both street faces around rounded corner; rectangular gable roof at photo eave depth, deep cantilever only at corner.")
def main():
    B=build()
    print(REF,write_model(SPEC,B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
