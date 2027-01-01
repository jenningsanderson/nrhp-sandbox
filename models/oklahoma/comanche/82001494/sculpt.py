#!/usr/bin/env python3
"""Mahoney-Clark House (82001494), 513-515 W. Gore Ave., Lawton.
Evidence: Mahoney-Clark House 1909 up-and-down duplex, buff brick Spanish Colonial/Mediterranean, curvilinear gables with corbelled shoulders capped stone finials, Ohio stone gable parapet caps/towering chimney/window sills, decorative lintels and crowning window with iron grille on south front gable, turned-wood balustrade front porch, three-sided bay second floor, attic+basement. Section 7 read; Photos viewed.
MATCH: score 90 point-in-footprint, margin 68.5; 250.8m2; identity confident. Chosen GERS 6127b483-6794-4c48-8642-b7ec5c3ff198 v4, score 90.0, dist 0.0m, area 250.8m2, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-98.396481925, 34.60943961666667), never NRHP point [-98.39644307599997, 34.609413301000075].
Frame: u width 17.9m at -3.9deg, v depth 18.26m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82001494"; NAME='Mahoney-Clark House'; GERS="6127b483-6794-4c48-8642-b7ec5c3ff198"
ANG=-3.94; EAVE=7.2; TOTAL=9.8; W=17.9; D=18.26
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.5, 0.3, 0.24, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-98.396481925, 34.60943961666667)
FOOTPRINTS=[{'gersId': '6127b483-6794-4c48-8642-b7ec5c3ff198', 'version': 4, 'outline': [[-98.3964301, 34.6094681], [-98.3964075, 34.6094668], [-98.3964036, 34.609513], [-98.3965383, 34.6095206], [-98.3965417, 34.6094811], [-98.3965778, 34.6094831], [-98.3965839, 34.6094106], [-98.3965397, 34.6094081], [-98.3965441, 34.6093554], [-98.3963934, 34.6093468], [-98.3963882, 34.6094096], [-98.3964348, 34.6094122], [-98.3964301, 34.6094681]]}]
PRISM=[(4.67, 4.01), (6.75, 4.01), (6.75, 9.13), (-5.62, 9.12), (-5.63, 4.75), (-8.94, 4.74), (-8.95, -3.3), (-4.89, -3.29), (-4.89, -9.13), (8.95, -9.13), (8.95, -2.17), (4.67, -2.18)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000009aa95a1c5f9958c046bafa0c034e4140e71890bd5e9958c0b7ff1202034e4140118134ad5e9958c051bea085044e414022872de2609958c0819e61c5044e4140044070f0609958c0db03087a034e41407554da87619958c07bfbce8a034e4140b02770a1619958c0f96aa22a014e414034c40ce8609958c071b5a915014e4140fe3a81fa609958c00c52955bff4d41406a566c825e9958c00cf67013ff4d41404de19c6c5e9958c029ef3e22014e4140c33f11305f9958c047640e38014e41409aa95a1c5f9958c046bafa0c034e4140",-98.396481925,34.60943961666667)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=-0.152,-0.547
_T0=T
def T(u,v):
    x,y=_T0(u+_cu,v+_cv); return [x,y]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (exact footprint prism, documented roof)
    s.prism(PRISM,0,EAVE,mat='wall')
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,5.01,over=0.35)
    # Stage 2: openings/features (documented bay rhythm)
    for i in range(3): s.win(F,(i+1)/(3+1),1.1,1.0,3.0,'rect')
    for i in range(3):
        s.win(Lf,(i+1)/(3+1),1.1,1.0,3.0,'rect'); s.win(Rt,(i+1)/(3+1),1.1,1.0,3.0,'rect')
    for i in range(3): s.win(F,(i+1)/(3+1),1.1,4.2,6.4,'rect')
    for i in range(3):
        s.win(Lf,(i+1)/(3+1),1.1,4.2,6.4,'rect'); s.win(Rt,(i+1)/(3+1),1.1,4.2,6.4,'rect')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    s.box(-2.4,2.4,D2-0.3,D2+0.3,7.0,8.6,mat='wall'); s.box(-1.4,1.4,D2-0.3,D2+0.3,8.6,9.5,mat='wall')
    s.win(F,0.5,1.1,7.5,8.9,'arch')
    for u in (-2.6,2.6): s.cone(u,D2,0.32,7.2,8.3,mat='trim',seg=8)
    s.box(-W2,W2,D2,D2+2.4,3.35,3.65,mat='roof')
    for i in range(5): s.column(-W2+0.7+i*(W-1.4)/4,D2+2.15,0,3.35,0.14,mat='trim')
    s.rail(((-W2+0.4,D2+2.15),(W2-0.4,D2+2.15)),0.35,1.05,n=13)
    s.win(F,0.32,1.3,0.25,3.0,'door'); s.chimney(W*0.28,-D*0.15,8.0,11.0,0.95)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.8m from nomination form, story count and photo proportion; Overture height 5.168907642364502 not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
