#!/usr/bin/env python3
"""Montezuma Schoolhouse (06001239), 5375 Webster St., Montezuma.
Evidence (text+photos): 1884 one-story clapboard school 24x30ft stone rubble foundation metal front-gable roof, three 4/4 windows north+south, west entry door/transom front-gabled vestibule centered three steps single window south side vestibule, rear shed appendage storage/coal + attached privies, sheet-metal flue center, small open bell tower pyramidal roof four posts straddling ridge west end. Photo 1 viewed white siding, metal roof, vestibule, bell tower, three side windows.
MATCH: REJECTED top candidate 38m2 8.2x4.5m too small for 24x30ft school; chosen candidate2 score16.6 dist23.4m 111m2 13.2x8.4m E-W axis converges school+vestibule+rear appendages. Assumptive size/orientation reassignment flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=13.2m at 19.6deg, v=8.4m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="06001239"; NAME='Montezuma Schoolhouse'; GERS="a8251b06-ccc4-49db-bfe3-2bd488fec54d"
ANG=19.6; EAVE=3.4; TOTAL=5.8; W=13.2; D=8.4
WALL=[0.9, 0.88, 0.84, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="wood"
ANCHOR=(-105.866531725,39.581585625)
FOOTPRINTS=[
 {'gersId': 'a8251b06-ccc4-49db-bfe3-2bd488fec54d', 'version': 4, 'outline': [[-105.8666208, 39.5816012], [-105.8665875, 39.5815299], [-105.8664426, 39.58157], [-105.866476, 39.5816414], [-105.8666208, 39.5816012]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000238216b776775ac03da87ae871ca4340d5e76a2b76775ac0b5125f926fca43401eb7a9cb73775ac0d82ac1e270ca434036b1c05774775ac0f57fb33973ca4340238216b776775ac03da87ae871ca4340",-105.866531725,39.581585625)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2+2.2,W2-1.8,-D2+0.6,D2-0.6,0,EAVE)
    s.roof_gable(-W2+2.2,W2-1.8,-D2+0.6,D2-0.6,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(W2-1.8,W2,-D2+1,D2-1,0,2.6,mat='wall'); s.roof_shed_u(W2-1.8,W2,-D2+1,D2-1,3.2,2.6,over=0.2)
    #STAGE2
    for t in (0.25,0.5,0.75):
        s.win(((-W2+2.2,D2-0.6),(W2-1.8,D2-0.6)),t,0.85,1.1,2.8)
        s.win(((W2-1.8,-D2+0.6),(-W2+2.2,-D2+0.6)),t,0.85,1.1,2.8)
    #STAGE3
    s.walls(-W2,-W2+2.2,-1.3,1.3,0,2.9,mat='wall'); s.roof_gable(-W2,-W2+2.2,-1.3,1.3,2.9,4.1,axis='u',over=0.25)
    s.win(((-W2,-1.3),(-W2,1.3)),0.5,1.0,0.25,2.45,'door')
    s.steps(((-W2,-1.3),(-W2,1.3)),0.5,w=1.5,top=0.45,n=3)
    for du in (-0.55,0.55):
        for dv in (-0.55,0.55): s.column(-W2+2.9+du,dv,5.5,7.1,0.09,mat='accent')
    s.pyramid(-W2+2.9,0,0.95,0.95,7.1,8.2,mat='roof')
    s.cyl(0.5,0,0.14,5.4,6.6,mat='accent',seg=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4/total 5.8m, bell tower 8.2m photo.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
