#!/usr/bin/env python3
"""A. V. Quinn House / Pine Gables (84003712), 1049 Center St, Evanston.
Evidence: nomination Section 7 + Photos (front/side, rear/side) viewed.
1883, 1.5/2-story frame Queen Anne, rectangular plan, small stucco rear
addition, coursed sandstone foundation stuccoed, shiplap siding painted
cobalt blue, tiered two-story oriel window on primary facade (2/2
double-hung), one-story enclosed porch (1930s, ex-verandah) flat roof
with large multi-light stationary windows, entry with sidelights/transom,
two french doors to porch, two pedimented gable dormers on primary
facade, six dormers total, basically hipped roof with four cross gables
on three facades, asphalt shingles, two corbeled brick chimneys
straddling gables, decorative bargeboard/window-surround moldings,
elevated lot with steep concrete stair.
Match: top candidate 88e3aa8c point-in + name 'A. V. Quinn House',
score 108.3, 370 m2, 24.9x16.1 m in grid coords (house+porch+rear
addition merged). Local u NE, v NW; primary facade = -v (SE) side,
oriel at -u end. Origin = footprint ring vertex-mean."""
FOOTPRINTS=[
 {'gersId': '88e3aa8c-392e-4f71-a677-15fd35184385', 'version': 2, 'outline': [[-110.9676652, 41.2674654], [-110.9677942, 41.2675601], [-110.9679982, 41.267403], [-110.9678692, 41.2673083], [-110.9676652, 41.2674654]]},
]
import math, sys
from pathlib import Path
REF="84003712"; NAME="Quinn, A. V., House"
GERS="88e3aa8c-392e-4f71-a677-15fd35184385"
ANG=48.0; EAVE=6.4; TOTAL=9.85
WALL=[0.31, 0.41, 0.59, 1]; ROOF=[0.35, 0.34, 0.36, 1]; ACCENT=[0.12, 0.16, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-110.96779839999999,41.26744044)
WKB="010300000001000000050000008cde043aeebd5bc0e1e7644e3ca244408b901557f0bd5bc0749bcb683fa244408fe5b8aef3bd5bc018edf1423aa244409033a891f1bd5bc085398b2837a244408cde043aeebd5bc0e1e7644e3ca24440"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(-4.0, 2.5)

    # Stage 5 (judge fixes 1-4): four cross gables penetrating a lowered
    # hip on three facades (front/oriel, rear, east, west), dormers kept
    # subordinate; rear addition reduced to a low stucco (trim-mat) volume
    # with its own windows, not a blank blue block; desaturated cobalt
    # (WALL) with white surrounds/bargeboard moldings.
    s.walls(-14.8, 6.5, -4.6, 9.7, 0, 6.4)
    s.roof_hip(-14.8, 6.5, -4.6, 9.7, 6.4, 8.9, inset=5.5, over=0.4)
    s.roof_gable(-14.8, -7.0, -5.2, 2.5, 6.4, 9.35, axis="v", over=0.3)  # front
    s.roof_gable(-3.0, 3.5, 3.5, 9.7, 6.4, 9.25, axis="v", over=0.3)    # rear
    s.roof_gable(1.0, 6.5, 2.0, 9.7, 6.4, 9.25, axis="u", over=0.3)     # east
    s.roof_gable(-14.8, -9.0, 0.5, 7.5, 6.4, 9.15, axis="u", over=0.3)  # west
    s.walls(-7.0, 6.5, -6.4, -4.6, 0, 3.2)                  # enclosed porch
    s.box(-7.2, 6.7, -6.6, -4.4, 3.2, 3.42, "roof")
    s.prism([(-14.8, -4.6), (-11.2, -6.4), (-7.6, -6.4), (-7.6, -4.6)],
            0, 6.4, mat="wall", cap="roof")                  # tiered oriel bay
    s.walls(6.5, 10.1, -1.0, 6.0, 0, 3.4, mat="trim")       # stucco rear addition
    s.roof_shed_u(6.5, 10.1, -1.0, 6.0, 3.75, 3.4, over=0.25)

    # Openings: porch multi-light windows + entry with sidelights, oriel
    # 2/2 sashes both floors, side/rear windows, six subordinate dormers,
    # addition windows, steep entry stair.
    for u in (-3.4, -0.2, 3.0, 5.6):
        s.win(((u - 1.3, -6.4), (u + 1.3, -6.4)), 0.5, 2.3, 0.75, 2.95)
    s.win(((-6.55, -6.4), (-5.35, -6.4)), 0.5, 1.05, 0.25, 2.6, "door")
    for u in (-6.95, -4.95):                                # sidelights
        s.win(((u - 0.22, -6.4), (u + 0.22, -6.4)), 0.5, 0.36, 0.6, 2.6)
    for h0, h1 in ((0.9, 3.0), (3.9, 6.0)):
        s.win(((-11.2, -6.4), (-8.2, -6.4)), 0.5, 2.2, h0, h1)
        s.win(((-14.8, -4.6), (-11.2, -6.4)), 0.5, 1.3, h0, h1)
        s.win(((-7.6, -6.4), (-7.6, -4.6)), 0.5, 1.0, h0, h1)
    s.box(-11.35, -7.45, -6.55, -4.45, 3.28, 3.55, "trim")  # oriel tier band
    for v in (-1.5, 2.5, 6.5):
        s.win(((6.5, v - 0.7), (6.5, v + 0.7)), 0.5, 1.1, 4.0, 5.9)
        s.win(((-14.8, v + 0.7), (-14.8, v - 0.7)), 0.5, 1.1, 1.1, 3.1)
        s.win(((-14.8, v + 0.7), (-14.8, v - 0.7)), 0.5, 1.1, 4.0, 5.9)
    for u in (-11.0, -6.0, -1.0, 4.0):
        s.win(((u + 0.7, 9.7), (u - 0.7, 9.7)), 0.5, 1.1, 1.1, 3.1)
        s.win(((u + 0.7, 9.7), (u - 0.7, 9.7)), 0.5, 1.1, 4.0, 5.9)
    for v in (0.8, 3.2, 5.0):                               # addition windows
        s.win(((10.1, v - 0.65), (10.1, v + 0.65)), 0.5, 1.05, 1.0, 2.7)
    s.win(((7.4, -1.0), (9.2, -1.0)), 0.5, 1.4, 0.9, 2.7)
    s.dormer(-3.4, -4.9, "S", 5.7, w=1.1, h=1.4)
    s.dormer(2.6, -4.9, "S", 5.7, w=1.1, h=1.4)
    s.dormer(6.2, 1.0, "E", 5.7, w=1.05, h=1.35)
    s.dormer(6.2, 6.0, "E", 5.7, w=1.05, h=1.35)
    s.dormer(-8.0, 9.4, "N", 5.7, w=1.05, h=1.35)
    s.dormer(0.5, 9.4, "N", 5.7, w=1.05, h=1.35)
    s.steps(((-6.55, -6.4), (-5.35, -6.4)), 0.5, w=1.9, top=0.65, n=5)

    # Refinement: white trim bands/corner boards, bargeboard moldings on
    # the front cross gable, corbelled chimneys straddling gables.
    s.band(-14.8, 6.5, -4.6, 9.7, 0, 0.6, mat="trim", off=0.07)
    s.band(-14.8, 6.5, -4.6, 9.7, 3.35, 3.58, mat="trim", off=0.08)
    s.band(-14.8, 6.5, -4.6, 9.7, 6.12, 6.4, mat="trim", off=0.11)
    s.band(-7.0, 6.5, -6.4, -4.6, 0, 0.65, mat="trim", off=0.06)
    for ua, ub in ((-14.65, -10.9), (-7.15, -10.9)):        # bargeboard molding
        s.B.g.quad("trim", P(s.T(ua, -5.42), 6.12), P(s.T(ub, -5.42), 9.07),
                   P(s.T(ub, -5.42), 9.37), P(s.T(ua, -5.42), 6.42))
    s.chimney(-10.9, 2.5, 8.2, 9.85, w=0.85, mat="accent")
    s.chimney(3.8, 5.8, 8.2, 9.85, w=0.85, mat="accent")
    for (u, v) in ((-10.9, 2.5), (3.8, 5.8)):               # corbelled caps
        s.box(u - 0.55, u + 0.55, v - 0.55, v + 0.55, 9.35, 9.55, "accent")
    for (u, v) in ((-14.8, -4.6), (6.5, -4.6), (6.5, 9.7), (-14.8, 9.7)):
        s.box(u - 0.14, u + 0.14, v - 0.14, v + 0.14, 0, 6.4, "trim")
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Two-story eave 6.4 m, lowered hip 8.9 m with four cross gables to 9.35 m, chimneys 9.85 m; enclosed porch 3.2 m, stucco addition 3.4 m (photo proportions).")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,
        extras={"held":True,"stage":5,"status":"pending-rejudge",
                 "heldReason":"stage-3 judge HELD; stage-5 fix round pending rejudge; anchor unverified (see README/JUDGE)"}))
