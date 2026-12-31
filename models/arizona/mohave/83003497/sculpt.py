#!/usr/bin/env python3
"""Big House (83003497), Main Rd., Moccasin.
Evidence: c.1875 vernacular 1.5-story wood-frame double-pen house 38x33ft, three upper flush-wall 'Dixie' gabled dormers, five-bay screened porch east (hip corrugated-metal roof, screened sections over tongue-and-groove band) wrapping north, shed addition rear, wood-shingle roof, central corbelled brick chimney, 1/1 sash, batten doors, clapboard east/shiplap south, bedroom ell board-and-batten. Photos 1+3 viewed.
MATCH: Nearest candidate 128.3m2 (12.8x10m vs 38x33ft=11.6x10.1m) dist21.7m score18.3: size convergence, assumptive nearest<=25m, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.8m at 88.7deg, v depth 10.0m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83003497"; NAME="Big House"; GERS="3759a3d2-18a7-4b39-8608-cbff5777d02f"
ANG=88.7; EAVE=3.6; TOTAL=6.4; W=12.8; D=10.0
WALL=[0.85, 0.83, 0.78, 1]; ROOF=[0.5, 0.46, 0.42, 1]; ACCENT=[0.35, 0.3, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-112.76053600,36.90954333)
FOOTPRINTS=[
 {'gersId': '3759a3d2-18a7-4b39-8608-cbff5777d02f', 'version': 4, 'outline': [[-112.7604813, 36.9094845], [-112.7604781, 36.9096002], [-112.7605907, 36.9096022], [-112.7605939, 36.9094864], [-112.7604813, 36.9094845]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000d2ec2b9ab305cc005dcf3fc69744240c03456acab305cc0b0b783c76d74424012899d84ad305cc051af4ad86d74424060820992ad305cc01114e40c6a7442400d2ec2b9ab305cc005dcf3fc69744240",-112.76053600,36.90954333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.22,1.0,1.0,2.7,'rect')
    s.win(F,0.5,1.0,1.0,2.7,'rect')
    s.win(F,0.78,1.0,1.0,2.7,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.33,1.0,1.0,2.7,'rect')
    s.win(Lf,0.67,1.0,1.0,2.7,'rect')
    s.win(Rt,0.33,1.0,1.0,2.7,'rect')
    s.win(Rt,0.67,1.0,1.0,2.7,'rect')
    s.win(Bk,0.33,1.0,1.0,2.7,'rect')
    s.win(Bk,0.67,1.0,1.0,2.7,'rect')
    # Stage 3: materials/refinement + documented features
    for u in (-3.8,0,3.8): s.dormer(u,D2-0.15,'N',3.5,w=1.25,h=1.7,depth=1.1)  # Dixie dormers
    s.box(-W2,W2,D2,D2+1.9,0.15,0.95,mat='wall')  # porch lower boarding band
    s.roof_hip(-W2,W2,D2-0.2,D2+2.0,3.15,3.95,1.6,over=0.2)  # porch hip roof
    for i in range(6): s.column(-W2+0.3+i*(W-0.6)/5,D2+1.85,0.15,3.15,0.08,mat='accent')
    s.chimney(0,0,5.2,7.0,0.75)
    s.box(-W2,W2,-D2-1.8,-D2,0,2.7,mat='wall'); s.roof_shed_v(-W2,W2,-D2-1.9,-D2,2.7,3.4,over=0.15)  # rear shed addition
    # Stage 5 fix: five-bay screened porch wraps east+north; Dixie dormers flush
    for i in range(5):  # screened sections over tongue-and-groove band, front
        u=-W2+0.7+i*(W-1.4)/4
        s.box(u-1.05,u+1.05,D2+1.82,D2+1.94,0.95,3.05,mat='accent')
    s.box(W2,W2+1.9,-D2,D2+1.9,0.15,0.95,mat='wall')  # north wrap boarding band
    s.roof_hip(W2-0.2,W2+2.0,-D2,D2+2.0,3.15,3.9,1.5,over=0.18)
    for i in range(5):
        v=-D2+0.6+i*(D-0.4)/4
        s.column(W2+1.8,v,0.15,3.15,0.09,mat='accent')
        if i<4: s.box(W2+1.82,W2+1.94,v+0.25,v+1.95,0.95,3.05,mat='accent')  # north screens
    for u in (-3.8,0,3.8):  # flush-wall dormer fronts proud of roof slope
        s.box(u-0.68,u+0.68,D2-0.12,D2+0.14,3.5,5.25,mat='wall'); s.win(F,0.5+u/W,0.85,3.85,5.0)
        s.roof_gable(u-0.75,u+0.75,D2-0.35,D2+0.2,5.25,5.85,axis='v',over=0.08)
    for h in (1.2,2.0,2.8): s.band(-W2,W2,-D2,D2,h,h+0.09,mat='accent',off=0.03)  # clapboard/shiplap lines
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from nomination form stories + photo proportion; Overture height 3.538597345352173 not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
