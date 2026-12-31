#!/usr/bin/env python3
"""Dorchester Community Church (80000284), Off NH 118, Dorchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README).
1828 South Meeting House moved/rebuilt smaller 1883: simple white clapboard rectangle, steeply pitched roof, entrance in south wall flanked by windows, round window in pediment, one row side windows, plain cornices/pilasters/corner posts, square tower with open belfry+dome+weathervane set well back over roof. Photo confirms: 3 shuttered side windows, shuttered front pair, round pediment window, cupola dome.
MATCH: Chosen top candidate exact name, point-in-footprint, score 115. Rejected a04af796 Dorchester Town House east.
Frame: u at 9deg from east; explicit dimensions in build(); no generator.
Anchor = footprint ring vertex-mean, never NRHP point."""
import math, sys
from pathlib import Path
REF="80000284"; NAME='Dorchester Community Church'; GERS="4f827e81-1e0b-46ec-b7b7-c28b92dd28f8"
ANG=9; EAVE=4.3; TOTAL=12.3
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.18, 0.2, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-71.9497873,43.7572091)
FOOTPRINTS=[
 {'gersId': '4f827e81-1e0b-46ec-b7b7-c28b92dd28f8', 'version': 1, 'outline': [[-71.9498447, 43.7571489], [-71.9497071, 43.7571645], [-71.9497299, 43.7572693], [-71.9498675, 43.7572537], [-71.9498447, 43.7571489]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000dab16c41cafc51c0e7d95141eae04540dbd14900c8fc51c09a982ec4eae045402222eb5fc8fc51c0e5e14e33eee0454021020ea1cafc51c0332372b0ede04540dab16c41cafc51c0e7d95141eae04540",-71.9497873,43.7572091)
T,_th=uv_transform(ANG)
F=((-5.6,-5.9),(5.6,-5.9)); Lf=((-5.6,5.9),(-5.6,-5.9)); Rt=((5.6,-5.9),(5.6,5.9)); Bk=((5.6,5.9),(-5.6,5.9))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.6,5.6,-5.9,5.9,0.0,4.3)
    s.roof_gable(-5.6,5.6,-5.9,5.9,4.3,7.4,axis='v',over=0.4)
    s.walls(-1.6,1.6,-4.6,-1.4,5.6,8.6)
    s.box(-1.85,1.85,-4.85,-1.15,8.6,8.85,mat='trim')
    s.win(F,0.5,1.15,0.05,2.7,'door')
    s.win(F,0.2,0.95,1.15,3.15); s.win(F,0.8,0.95,1.15,3.15)
    s.win(F,0.5,1.15,4.9,6.05,'disc')
    for t in (0.22,0.5,0.78):
        s.win(Lf,t,0.95,1.35,3.45); s.win(Rt,t,0.95,1.35,3.45)
    s.win(Bk,0.35,0.9,1.35,3.3); s.win(Bk,0.65,0.9,1.35,3.3)
    for u in (-1.45,1.45):
        for v in (-4.45,-1.55): s.column(u,v,8.85,10.15,0.09)
    s.box(-1.7,1.7,-4.7,-1.3,10.15,10.35,mat='trim')
    s.cone(0.0,-3.0,1.55,10.35,11.55,mat='roof',seg=12)
    s.column(0.0,-3.0,11.55,12.25,0.035,mat='accent')
    s.chimney(1.8,3.6,6.2,8.0,w=0.55,mat='accent')
    for u in (-5.6,5.6): s.box(u-0.14,u+0.14,-6.02,-5.78,0.0,4.3,mat='trim')
    s.steps(F,0.5,w=1.7,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 12.3m from nomination form, photo proportion and Overture height where present.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
