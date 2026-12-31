#!/usr/bin/env python3
"""Keanae School (00000665). Evidence: Elevated single-story wood Plantation school (1912 main + later left addition, two steps lower), corrugated-metal gable roof, long front lanai under main roof, post foundation with board-enclosed crawl space, board-and-batten front/right, shingle rear/left, gable louvers. Photo from street viewed.
Local frame u at -30 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "00000665"; NAME = "Keanae School"
GERS = "25f51132-018f-4ba5-82aa-1c150d7d2d9e"
FOOTPRINTS=[
 {'gersId': '25f51132-018f-4ba5-82aa-1c150d7d2d9e', 'version': 1, 'outline': [[-156.1387922, 20.8525795], [-156.1389526, 20.8526683], [-156.1390225, 20.8525581], [-156.1388621, 20.8524693], [-156.1387922, 20.8525795]]},
]
ANG = -30; EAVE = 4.6; TOTAL = 6.0
WALL = [0.84,0.82,0.74,1]; ROOF = [0.72,0.73,0.70,1]
ACCENT = [0.15,0.19,0.18,1]; TEXTURE = "clapboard"
ANCHOR = (-156.13890735, 20.8525688)
WKB = "0103000000010000000500000014fe56fc708463c073bd6da642da34403716b94c728463c0ffd53e7848da3440105d50df728463c09d70653f41da3440ed44ee8e718463c01158946d3bda344014fe56fc708463c073bd6da642da3440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

# Panelize large wall planes (<=2.6 m): single-quad walls mis-sort in
# centroid/painter renderers, drawing blank triangular facets over
# openings (judge stage-4 defect, all Maui tranche A).
install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)

    # Massing / roof
    s.walls(-9.7,9.7,-7.1,7.1,0,1.0)  # enclosed crawl space / post base
    s.walls(-1.0,9.7,-4.6,7.1,1.0,EAVE)  # 1912 main rooms, lanai inset at front
    s.walls(-9.7,-1.0,-4.6,7.1,0.55,4.05)  # later addition, two steps lower
    s.box(-9.7,9.7,-7.1,-4.6,0.45,1.0,"trim")  # lanai deck
    # One long low-pitched gable line (photo): main and addition roofs share
    # ridge axis/pitch and meet at u=-1.0 with a plain step, no intersecting
    # twin gables. Explicit quads so no internal gable triangle is drawn.
    from sculpt_lib import P
    for (ua,ub,ea,ra) in ((-10.25,-1.0,4.05,5.45),(-1.0,10.25,EAVE,TOTAL)):
        s.B.roof_quad("roof",(s.T(ua,-7.65),ea),(s.T(ub,-7.65),ea),
                      (s.T(ub,0),ra),(s.T(ua,0),ra))
        s.B.roof_quad("roof",(s.T(ub,7.65),ea),(s.T(ua,7.65),ea),
                      (s.T(ua,0),ra),(s.T(ub,0),ra))
    s.B.g.triangle("wall",P(s.T(-9.7,-7.1),4.05),P(s.T(-9.7,7.1),4.05),P(s.T(-9.7,0),5.45))
    s.B.g.triangle("wall",P(s.T(9.7,7.1),EAVE),P(s.T(9.7,-7.1),EAVE),P(s.T(9.7,0),TOTAL))
    # step infill where the lower addition roof meets the main roof
    s.B.g.triangle("wall",P(s.T(-1.0,-7.1),4.05),P(s.T(-1.0,7.1),4.05),P(s.T(-1.0,0),5.45))


    # Openings / features
    front=((-9.7,-4.6),(9.7,-4.6)); back=((9.7,7.1),(-9.7,7.1))
    for u in (8.7,3.2,1.4):  # lanai doors: right room (one) + second room (two)
        s.win(front,(u+9.7)/19.4,1.05,1.0,3.35,"door")
    # small makai windows: three in right room, two in second room (Section 7)
    for u in (5.0,6.2,7.4,0.0,4.35):
        s.win(front,(u+9.7)/19.4,0.8,2.1,3.35)
    for i in range(4):  # four pairs of double windows facing mauka (second room)
        u=0.6+i*1.55
        s.win(back,(9.7-u)/19.4,1.15,1.75,3.85)
    for u in (7.4,8.7):  # right room mauka small windows
        s.win(back,(9.7-u)/19.4,0.8,2.2,3.5)
    for i in range(5):  # shop bank of five mauka windows (addition)
        u=-9.0+i*0.92
        s.win(back,(9.7-u)/19.4,0.8,1.45,3.35)
    s.win(back,(9.7-(-4.15))/19.4,1.0,0.55,2.9,"door")  # shop door faces mauka
    for cu in (-3.0,-1.8):  # lavatory high mauka window bands
        s.win(back,(9.7-cu)/19.4,1.05,2.75,3.55)
    end=((9.7,-4.6),(9.7,7.1))
    for t in (0.18,0.4,0.62,0.84):  # four large side windows, right room
        s.win(end,t,1.25,1.75,3.9)
    for u in range(-9,10,2):  # lanai posts, tops stepping with the roof
        s.column(float(u),-6.85,0.95,3.9 if u < -1 else 4.45,r=0.09,mat="trim")

    # Materials / refinement
    for u,h0 in ((-9.82,4.55),(9.82,5.05)):  # small gable louvers under ridge
        s.box(u-0.09,u+0.09,-0.55,0.55,h0,h0+0.55,"trim")
        for k in range(3):
            h=h0+0.08+k*0.16
            s.box(u-0.14,u+0.14,-0.45,0.45,h,h+0.07,"accent")
    s.band(-9.7,9.7,-7.1,7.1,0.82,1.02,mat="trim",off=0.06)  # floor / crawl-space cap
    s.steps(((-2.0,-7.1),(2.0,-7.1)),0.5,w=1.8,top=0.95,n=4)

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 4.6 m / total 6.0 m (stage-5 low gable per photo); see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; nearest-footprint match, addition merged in one rectangle"}))
