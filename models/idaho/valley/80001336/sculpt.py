#!/usr/bin/env python3
"""Long Valley Finnish Church (80001336), SE of Lake Fork, Lake Fork, Idaho.
Evidence read/viewed: NPS nomination Section 7 + photos (see README).
1917 Long Valley Finnish Church: white frame, 8x8 ft enclosed entry north, 26x48 ft main hall four bays deep, tall transomed double-hung sash under molded heads, double entry doors with same molding, steep bracket-supported front-facing gable, tall slightly inset enclosed belfry with bell, shiplap siding, tin over shake roof, concrete stoop/iron rails, small shed storeroom east of entry, sanctuary south. Photo viewed from northeast: white church, belfry at north front, cemetery foreground (not modelled). NumCBldg 2 includes outhouse south, not modelled.
MATCH: Top candidate score 38.6 at 1.4 m, 175.6 m2 16.6x10.6 m vs documented hall 14.6x7.9 m plus entry/storeroom; margin over two 63-67 m2 outbuildings NE/E rejected as ancillary. Chosen.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 91deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80001336"; NAME='Long Valley Finnish Church'; GERS="8336374f-5582-4296-93e6-f370f55bca64"
ANG=91; EAVE=3.9; TOTAL=9.6; W=16.6; D=10.6
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.42, 0.38, 0.34, 1]; TEXTURE="wood"
ANCHOR=(-116.0470877,44.8178201)
FOOTPRINTS=[
 {'gersId': '8336374f-5582-4296-93e6-f370f55bca64', 'version': 1, 'outline': [[-116.0470325, 44.8177607], [-116.0470364, 44.8179108], [-116.0471704, 44.8179091], [-116.0471665, 44.817759], [-116.0470325, 44.8177607]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000058569a9402035dc01f3af361ac6846402eeef5a402035dc0c985144db1684640b655ffd604035dc0e7ccd13eb1684640e0bda3c604035dc03d81b053ac68464058569a9402035dc01f3af361ac684640",-116.0470877,44.8178201)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2+2.4,W2,-3.95,3.95,0,EAVE)
    s.roof_gable(-W2+2.4,W2,-3.95,3.95,EAVE,7.15,axis='u',over=0.5)
    s.walls(W2-2.45,W2+0.1,-1.25,1.25,0,3.5)
    s.roof_gable(W2-2.45,W2+0.1,-1.25,1.25,3.5,5.15,axis='u',over=0.3)
    # openings/features
    for i in range(4):
        u=-4.9+i*3.55
        s.win(((-10,-3.95),(10,-3.95)),(u+10)/20,1.05,1.35,3.45,'rect')
        s.win(((-10,3.95),(10,3.95)),(u+10)/20,1.05,1.35,3.45,'rect')
    s.win(((W2+0.1,-1.25),(W2+0.1,1.25)),0.5,1.7,0.25,2.85,'door')
    s.win(((-W2+2.4,3.95),(-W2+2.4,-3.95)),0.5,1.0,1.6,3.5,'rect')
    # refinement
    s.walls(W2-2.1,W2+0.05,-1.05,1.05,4.7,7.35)
    s.roof_gable(W2-2.1,W2+0.05,-1.05,1.05,7.35,8.55,axis='u',over=0.28)
    s.win(((W2+0.05,-1.05),(W2+0.05,1.05)),0.5,0.85,5.7,7.05,'arch')
    s.box(W2-1.08,W2-0.92,-0.07,0.07,8.55,9.25,mat='accent')
    s.walls(W2-2.4,W2-0.2,1.25,3.35,0,2.55)
    s.roof_shed_u(W2-2.4,W2-0.2,1.25,3.35,3.0,2.55,over=0.18)
    s.brackets(((W2+0.15,-1.6),(W2+0.15,1.6)),3.5,n=5)
    s.steps(((W2+0.1,-1.25),(W2+0.1,1.25)),0.5,w=2.2,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 9.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
