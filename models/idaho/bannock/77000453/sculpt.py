#!/usr/bin/env python3
"""Sullivan-Kinney House (77000453), 441 S. Garfield, Pocatello, Idaho.
Evidence read/viewed: Stone house dominated by fish-scale shingle mansard roof, tower-like entrance block at 45 degrees in left facade corner, double doors transom flanked pilasters, square one-story bay window right side balancing tower, dormers two street facade + three each other side, iron cresting. Photo: steep mansard entry tower, dormers, stone bay.
MATCH: Chosen 49af56f4 v2 score90 point-in-footprint area186m2. Rejected 9250cc61 neighbor 11m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 129.5deg, W=13.5m D=13.8m center offset CU=0 CV=0. Front -v; entry tower -u/-v corner rotated block approximated axis-aligned + steep pyramid mansard cap; main mansard as steep hip.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000453"; NAME='Sullivan-Kinney House'; GERS="49af56f4-d04d-449a-ac01-cababf7da42d"
ANG=129.5; EAVE=4.1; TOTAL=9.2; W=13.5; D=13.8; CU=0; CV=0
WALL=[0.6, 0.54, 0.46, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.86, 0.81, 0.71, 1]; TEXTURE="ashlar"
ANCHOR=(-112.449556000,42.857792500)
FOOTPRINTS=[
 {'gersId': '49af56f4-d04d-449a-ac01-cababf7da42d', 'version': 2, 'outline': [[-112.449569, 42.857706], [-112.449438, 42.857785], [-112.449543, 42.857879], [-112.449674, 42.8578], [-112.449569, 42.857706]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e8120ebdc51c5cc09fca694fc96d454019e59997c31c5cc0ebff1ce6cb6d454054c90050c51c5cc06c76a4face6d454023f77475c71c5cc02041f163cc6d4540e8120ebdc51c5cc09fca694fc96d4540",-112.449556000,42.857792500)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(u0+1.6,u1,v0+1.2,v1,0,EAVE)
    s.roof_hip(u0+1.6,u1,v0+1.2,v1,EAVE,8.3,2.6,over=0.4)
    s.walls(u0,u0+3.6,v0,v0+3.8,0,5.2)
    s.pyramid(u0+1.8,v0+1.9,2.15,2.25,5.2,TOTAL,mat='roof')
    F=((u0,v0),(u0+3.6,v0)); s.win(F,0.5,1.55,0.35,3.15,'door')
    s.win(((u0+4.6,v0+1.2),(u1,v0+1.2)),0.45,1.15,1.2,3.3)
    for t in (0.35,0.7): s.win(FE,t,1.05,1.2,3.3); s.win(FW,t,1.05,1.2,3.3); s.win(FN,t,1.05,1.2,3.3)
    s.box(u1-3.4,u1-0.4,v0-0.5,v0+1.7,0.35,3.6,mat='wall')
    s.box(u1-3.6,u1-0.2,v0-0.7,v0+1.9,3.6,3.95,mat='roof')
    s.win(((u1-3.4,v0-0.5),(u1-0.4,v0-0.5)),0.5,1.7,1.1,3.2)
    s.dormer(CU+0.6,v0+1.35,'S',4.9,w=1.15,h=1.55,depth=1.25)
    s.dormer(CU+4.2,v0+1.35,'S',4.9,w=1.15,h=1.55,depth=1.25)
    s.dormer(CU-0.5,v1-0.3,'N',4.9,w=1.15,h=1.55,depth=1.25)
    s.dormer(CU+3.4,v1-0.3,'N',4.9,w=1.15,h=1.55,depth=1.25)
    for uu in (u0+0.35,u0+3.25): s.box(uu-0.24,uu+0.24,v0-0.3,v0+0.1,0.3,4.4,mat='trim')
    s.rail(((u0+2.2,CV+0.4),(u1-2.2,CV+0.4)),8.3,8.85,n=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.1m/total 9.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
