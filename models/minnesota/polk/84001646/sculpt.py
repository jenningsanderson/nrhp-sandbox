#!/usr/bin/env python3
"""Crookston Carnegie Public Library (84001646), N. Ash St. at 2nd Ave., Crookston.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1907-08 single-story Neo-Classical library, buff pressed brick on high raised basement of dressed stone, essentially rectangular with shallow rear projection and front entry, pedimented portico with four Ionic columns, round window in garland in tympanum, parapet roof with modest cornice/dart-and-egg molding, central dome removed, large square basement windows, main-floor rectangular windows with stained-glass transoms separated by raised brick pilasters, stone belt course above lintels, double-door entry between narrow windows. Photos viewed: portico front, side four tall windows, raised stone basement, 1907 cornerstone.
MATCH: REJECTED top candidate 6070c963 (score 46.3, name-sim, 1518m2 diamond ML footprint covering block, wrong shape/size for single-story Carnegie). Chosen 62fbbb7b score 38.0, dist 2.0m, area 252.7m2: main 11x18.2m block with NW portico projection and SE rear projection exactly as nominated; margin over remaining candidates large. Identity confident despite rejecting name-sim top. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -29.6deg from east, coordinates in metres about anchor; explicit sub-masses in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84001646"; NAME="Crookston Carnegie Public Library"; GERS="62fbbb7b-13ef-4d87-96b0-ee8077b746f3"
ANG=-29.6; EAVE=6.2; TOTAL=7.6
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-96.60482718,47.77375519)
FOOTPRINTS=[
 {'gersId': '62fbbb7b-13ef-4d87-96b0-ee8077b746f3', 'version': 2, 'outline': [[-96.6049106, 47.773758], [-96.6049535, 47.7737069], [-96.6048242, 47.7736578], [-96.6048018, 47.7736845], [-96.6047689, 47.773672], [-96.6046941, 47.773761], [-96.6047269, 47.7737735], [-96.6047042, 47.7738005], [-96.6048314, 47.7738488], [-96.6048659, 47.7738077], [-96.6049011, 47.7738211], [-96.6049436, 47.7737705], [-96.6049106, 47.773758]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000003d00f3dab62658c05a828c800ae347407286e28eb72658c04318e4d308e3474014b58f70b52658c0cda5023807e34740f7e39b12b52658c00876fc1708e34740d3c89d88b42658c05bea20af07e3474063e5e14eb32658c0cbf5b6990ae34740bca074d8b32658c0778192020be347403fb03e79b32658c0719010e50be3474002a6c28eb52658c041063c7a0de34740ccbd761fb62658c04d7276210ce3474020741ab3b62658c035bade910ce347402b7b5c65b72658c0060e68e90ae347403d00f3dab62658c05a828c800ae34740",-96.60482718,47.77375519)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-5.5,5.5,-9.3,8.9,0,EAVE)
    s.box(-5.8,5.8,-9.6,9.2,EAVE,EAVE+0.55,mat='wall')  # parapet, dome removed
    s.walls(5.5,8.3,-5.8,5.5,0,5.4)  # shallow rear projection
    s.box(5.5,8.55,-6.0,5.7,5.4,5.85,mat='roof')
    # Stage 2: openings/features
    for t in (0.12,0.30,0.70,0.88):
        s.win(((-5.5,-9.3),(-5.5,8.9)),t,1.35,2.5,5.5)
        s.win(((-5.5,-9.3),(-5.5,8.9)),t,1.1,0.5,1.8)
    for t in (0.18,0.42,0.66,0.88):
        s.win(((5.5,8.9),(5.5,-9.3)),t,1.2,2.5,5.5)
    for t in (0.3,0.7):
        s.win(((-5.5,8.9),(5.5,8.9)),t,1.2,2.5,5.5); s.win(((-5.5,-9.3),(5.5,-9.3)),t,1.2,2.5,5.5)
    s.win(((-5.5,-9.3),(-5.5,8.9)),0.5,1.9,1.6,4.9,'door')
    # Stage 3: materials/refinement
    s.box(-8.4,-5.5,-3.4,3.4,5.55,5.95,mat='trim')  # portico entablature
    s.pyramid(-6.95,0,1.55,3.6,5.95,TOTAL,mat='wall')  # pediment mass
    for v in (-2.7,-0.9,0.9,2.7): s.column(-8.05,v,1.5,5.55,0.24,mat='trim')
    s.win(((-8.4,-3.4),(-8.4,3.4)),0.5,0.85,6.15,7.0,'disc')
    s.band(-5.5,5.5,-9.3,8.9,5.65,6.05,mat='trim',off=0.12)
    s.band(-5.5,5.5,-9.3,8.9,2.05,2.35,mat='trim',off=0.10)  # belt course / basement top
    s.steps(((-8.4,-3.4),(-8.4,3.4)),0.5,w=3.2,top=1.5,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 7.6m from nomination form, documented dimensions where given, and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
