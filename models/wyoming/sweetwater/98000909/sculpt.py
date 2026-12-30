#!/usr/bin/env python3
"""Stage 5 fix. Evidence: Section 7 + Photos (front N, rear S, west, 1998).
c.1907-12 2.5-storey rusticated sandstone house 43'8 x 33'10, facade
north, banded stone courses to belt course then rusticated/smooth
alternation, bracketed hipped roof wide flared eaves, low hipped dormers
N (3x 12-light fixed) + S (3x 8-over-8), brick chimneys east hip + NW
ridge, west bay 4 one-over-one, east bow 12 one-over-one fixed lights,
north oriel (3 windows) over flat-roof porch, triple + engaged Doric
columns on low stone walls, dentil entablature, beveled-glass door +
sidelights/transom, keystone flat arches, belt course as sill, lug
sills south, basement 2 windows/side, south stair triple w/ diamond
leaded flanks, SE back extension.
Carriage house (2nd contributing, 37'6x21', sandstone, steep gable,
large N/S dormers, metal shed enclosing south side): NO defensible
footprint/position in match candidates (nearest SE candidate
15.0x12.4 m/187 m2 vs 73 m2 carriage house, identity unverified --
could be neighbour or carriage+shed merged). NOT modelled; complex-
partial / one-of-several HELD flag retained explicitly.
u along facade, v inward, front v=-5.15. No arguments; candidate.gltf.
No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '180bc421-963b-4d30-9a22-4efeac44df3d', 'version': 2, 'outline': [[-109.2194413, 41.5814841], [-109.2196012, 41.5814103], [-109.2195207, 41.5813127], [-109.2193609, 41.5813864], [-109.2194413, 41.5814841]]},
]
import math, sys
from pathlib import Path
REF = "98000909"; NAME = "Taliaferro House"; GERS = "180bc421-963b-4d30-9a22-4efeac44df3d"
ANG = 31; EAVE = 7.0; TOTAL = 9.8
WALL = [0.62, 0.52, 0.42, 1]; ROOF = [0.3, 0.28, 0.26, 1]; ACCENT = [0.85, 0.8, 0.7, 1]; TEXTURE = "stone"
ANCHOR = (-109.21948102, 41.58139837)
WKB = "0103000000010000000500000012b985530b4e5bc06e522c126eca4440640a31f20d4e5bc05e0718a76bca4440e2d28ca00c4e5bc0ee9f5d7468ca44405ae14c020a4e5bc06a2b9bde6aca444012b985530b4e5bc06e522c126eca4440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder, [True, 2.4])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def t_of(seg, coord, axis=0):
    a, b = seg; return (coord - a[axis]) / (b[axis] - a[axis])
def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    U, V = 6.65, 5.15            # 13.3 x 10.3 m nomination dims
    s.walls(-U, U, -V, V, 0, EAVE)
    s.roof_hip(-U, U, -V, V, EAVE, TOTAL, inset=3.6, over=0.75)  # wide eaves
    s.band(-U, U, -V, V, EAVE-0.16, EAVE, "roof", 0.42)          # flared eave
    # banded stone: rusticated base, wide/narrow to belt, rusticated/smooth above
    s.band(-U, U, -V, V, 0, 0.95, "wall", 0.10)
    for h in (1.35, 2.15, 2.95, 3.75):
        s.band(-U, U, -V, V, h, h+0.13, "accent", 0.045)
    s.band(-U, U, -V, V, 4.18, 4.48, "accent", 0.11)             # belt course/sill
    for h in (5.15, 5.85, 6.5):
        s.band(-U, U, -V, V, h, h+0.10, "accent", 0.04)
    # porch: low stone side walls only (open front), flat roof, dentils,
    # triple Doric columns each side + engaged columns at wall
    s.walls(-2.7, -2.35, -6.45, -V, 0, 0.95); s.walls(2.35, 2.7, -6.45, -V, 0, 0.95)
    s.box(-2.95, 2.95, -6.7, -4.95, 3.62, 3.98, "accent")         # entablature
    for i in range(17):                                           # dentils
        u = -2.72 + i*0.34
        s.box(u-0.07, u+0.07, -6.78, -6.62, 3.38, 3.62, "accent")
    for u in (-2.5, -2.14, -1.78, 1.78, 2.14, 2.5):               # triple columns
        s.column(u, -6.38, 0.95, 3.62, r=0.145, mat="accent")
    for u in (-2.5, 2.5):                                         # engaged columns
        s.column(u, -5.28, 0.95, 3.62, r=0.145, mat="accent")
    front = ((-U, -V), (U, -V))
    s.win(front, 0.5, 1.25, 0.95, 3.15, "door")                   # beveled door
    for u in (-0.95, 0.95):                                       # sidelights
        s.win(front, (u+U)/(2*U), 0.42, 1.15, 3.15)
    s.win(front, 0.5, 2.1, 3.22, 3.55)                            # transom
    for u in (-4.55, 4.55):                                       # 1st floor + keystones
        s.win(front, (u+U)/(2*U), 1.25, 1.3, 3.35)
        s.box(u-0.20, u+0.20, -V-0.16, -V-0.02, 3.38, 3.78, "accent")
        s.box(u-0.78, u+0.78, -V-0.13, -V-0.02, 3.35, 3.52, "accent")
        s.win(front, (u+U)/(2*U), 1.1, 4.55, 6.4)                 # 2nd floor
    # shallow oriel over porch, corbelled
    s.box(-1.65, 1.65, -5.78, -5.05, 4.35, 6.45, "wall")
    s.box(-1.8, 1.8, -5.9, -4.98, 6.45, 6.68, "accent")
    for u in (-1.3, 0.0, 1.3):
        s.box(u-0.16, u+0.16, -5.72, -5.1, 3.98, 4.35, "accent")  # corbels
    for t in (0.22, 0.5, 0.78):
        s.win(((-1.65, -5.78), (1.65, -5.78)), t, 0.82, 4.7, 6.3)
    # low hipped dormers N+S, 3 windows each, flared eave slab
    for v_face, sgn in ((-4.15, -1), (4.15, 1)):
        lo, hi = min(v_face, v_face-sgn*1.55), max(v_face, v_face-sgn*1.55)
        s.walls(-1.85, 1.85, lo, hi, 7.3, 8.45, sides="EW")
        s.seg((-1.85, v_face), (1.85, v_face), 7.3, 8.45, "wall")
        s.box(-2.05, 2.05, lo-0.12, hi+0.12, 8.45, 8.6, "roof")
        s.roof_hip(-1.85, 1.85, lo, hi, 8.6, 9.05, inset=1.25, over=0.22)
        for t in (0.22, 0.5, 0.78):
            s.win(((-1.85, v_face), (1.85, v_face)), t, 0.78, 7.55, 8.3)
        for i in range(9):                                        # dormer brackets
            u = -1.7 + i*0.425
            s.box(u-0.06, u+0.06, v_face-0.1, v_face+0.1, 8.18, 8.45, "accent")
    # west bay: trapezoid, 4 one-over-one windows (1 angled + 2 front + 1 angled)
    bay = [(-U, -2.3), (-7.75, -1.55), (-7.75, 1.05), (-U, 1.8)]
    s.prism(bay, 0.35, 3.65, "wall")
    s.prism([(u-0.14 if u < -7 else u, v) for u, v in bay], 3.65, 3.92, "roof", cap="roof")
    s.win((bay[0], bay[1]), 0.5, 0.68, 1.15, 3.3)
    s.win((bay[3], bay[2]), 0.5, 0.68, 1.15, 3.3)
    for t in (0.27, 0.73):
        s.win((bay[1], bay[2]), t, 0.82, 1.15, 3.3)
    # east bow: 12 fixed lights on a faceted arc (6 facets x 2 lights)
    import math as _m
    pts = [(U + 1.2*_m.sqrt(max(0.0, 1-(v/2.35)**2)), v)
           for v in (-2.05, -1.37, -0.68, 0.0, 0.68, 1.37, 2.05)]
    # pts run south->north along bow; close against east wall
    s.prism(pts + [(U, 2.05), (U, -2.05)], 0.35, 3.65, "wall")
    s.prism([(u+0.12, v) for u, v in pts] + [(U, 2.05), (U, -2.05)], 3.65, 3.9, "roof", cap="roof")
    for i in range(len(pts)-1):
        for t in (0.27, 0.73):
            s.win((pts[i], pts[i+1]), t, 0.42, 1.15, 3.3)
    # side/rear fenestration from photos+text (no regularised grid)
    east = ((U, -V), (U, V)); west = ((-U, V), (-U, -V)); rear = ((U, V), (-U, V))
    for v in (-2.6, 2.4):                                         # east upper
        s.win(east, (v+V)/(2*V), 1.05, 4.55, 6.4)
    s.win(east, (-4.15+V)/(2*V), 0.75, 1.6, 3.1)                  # small keystone win
    s.box(U-0.02, U+0.14, -4.35, -3.95, 3.14, 3.5, "accent")
    for v in (-2.4, 2.2):                                         # west upper
        s.win(west, (V-v)/(2*V), 1.05, 4.55, 6.4)
    for u in (-4.4, 4.4):                                         # rear upper + lug sills
        s.win(rear, (U-u)/(2*U), 1.1, 4.55, 6.4)
        s.box(u-0.68, u+0.68, V+0.02, V+0.16, 4.38, 4.55, "accent")
    # south stair triple: centre + diamond-leaded flanks (cross mullions)
    s.win(rear, 0.5, 0.95, 3.9, 6.1)
    for u in (-1.05, 1.05):
        s.win(rear, (U-u)/(2*U), 0.62, 4.15, 5.85)
        s.box(u-0.05, u+0.05, V+0.05, V+0.14, 4.15, 5.85, "accent")
    s.win(rear, (U+3.6)/(2*U), 1.05, 1.35, 3.3)                   # rear 1st floor
    # basement windows, two per side
    for seg, ts in ((front, (0.18, 0.82)), (rear, (0.18, 0.82)),
                    (east, (0.25, 0.75)), (west, (0.25, 0.75))):
        for t in ts:
            s.win(seg, t, 0.85, 0.18, 0.78)
    # SE back extension: stone, shed roof, door + window + stoop
    s.walls(3.5, U, V, 6.45, 0, 3.25)
    s.roof_shed_v(3.5, U, V, 6.45, 3.75, 3.3, over=0.18)
    s.win(((U, 6.45), (3.5, 6.45)), 0.35, 1.0, 0.45, 2.6, "door")
    s.win(((U, 6.45), (3.5, 6.45)), 0.78, 0.85, 1.3, 2.7)
    s.steps(((U, 6.45), (3.5, 6.45)), 0.35, w=1.5, top=0.45, n=3)
    s.steps(front, 0.5, w=2.0, top=0.95, n=5)                     # porch steps
    # brick chimneys, correctly scaled (dark roof mat = brick)
    s.chimney(4.7, 0, 8.4, 10.35, w=0.82, mat="roof")             # east hip, large
    s.chimney(-4.5, -0.7, 8.7, 10.25, w=0.68, mat="roof")         # NW ridge, smaller
    # eave brackets all four sides
    s.brackets(((-U, -V-0.55), (U, -V-0.55)), EAVE-0.02, n=15)
    s.brackets(((-U, V+0.55), (U, V+0.55)), EAVE-0.02, n=15)
    s.brackets(((U+0.55, -V), (U+0.55, V)), EAVE-0.02, n=11)
    s.brackets(((-U-0.55, -V), (-U-0.55, V)), EAVE-0.02, n=11)
    return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, "Stage 5: sandstone house 43'8x33'10 inside 15.6x12.7 m footprint; carriage house unmodelled, complex-partial HELD; eave 7.0 m, hipped ridge 9.8 m by photo proportion.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"stage": 5, "status": "HELD pending-rejudge", "heldReason": "stage-3 mean 2.8 HELD; complex-partial/one-of-several: contributing carriage house unmodelled (no defensible footprint/position); anchor unverified"}))
