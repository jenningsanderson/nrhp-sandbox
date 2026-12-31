#!/usr/bin/env python3
"""Bethel Baptist Church (100007013), 401 North 5th Ave., Pocatello, Idaho.
Evidence read/viewed: SHPO substitute (NPS Text/Photos not digitized; placeholder PNG returned): 1922 raised basement, 1950 first story; rectangular one-story concrete-block on raised poured-concrete basement, moderately pitched front gable asphalt roof ridge NE-SW, vinyl gable ends/soffits, wood-frame vinyl steeple near front with steep pyramidal roof + fiberglass cross, brick chimney rear NW slope, rounded block corners, red-brick sills, glass-block transom, fixed + 1/1 windows, basement horizontal sliding windows, primary NE elevation double door + large fixed window + octagonal vent, two 9-riser concrete stairs to platform, SE side four 1/1 + small fixed, basement four horizontal. SHPO photos viewed: white church, steeple, corner stairs.
MATCH: Chosen 4552a226 v3 score90 point-in-footprint area263m2 20.4x13.0m. Rejected e33c7945 large block 31m NW.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 39.9deg, W=20.4m D=13.0m center offset CU=0 CV=0. Front NE = +u gable end; ridge along u. Materials link is Idaho SHPO nomination PDF (substitute, noted).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100007013"; NAME='Bethel Baptist Church'; GERS="4552a226-13ff-4d83-b4de-8b7887e8976b"
ANG=39.9; EAVE=6.6; TOTAL=11.0; W=20.4; D=13.0; CU=0; CV=0
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.62, 0.3, 0.24, 1]; TEXTURE="concrete"
ANCHOR=(-112.446516650,42.868766250)
FOOTPRINTS=[
 {'gersId': '4552a226-13ff-4d83-b4de-8b7887e8976b', 'version': 3, 'outline': [[-112.4466634, 42.868752], [-112.4465614, 42.868663], [-112.4463694, 42.86878], [-112.4464724, 42.86887], [-112.4466634, 42.868752]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007ed41522961c5cc0d42afa43336f4540fb294476941c5cc0641f6459306f4540d9bbf550911c5cc09eb5db2e346f45404424f900931c5cc0de3cd521376f45407ed41522961c5cc0d42afa43336f4540",-112.446516650,42.868766250)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,9.3,axis='u',over=0.45)
    s.win(FE,0.5,1.6,2.0,4.35,'door')
    s.win(FE,0.5,1.7,4.65,6.1)
    for t in (0.2,0.38,0.56,0.74,0.9): s.win(FS,t,1.0,3.5,5.7); s.win(FS,t,1.25,0.9,1.75)
    for t in (0.25,0.45,0.65,0.85): s.win(FN,t,1.0,3.5,5.7); s.win(FN,t,1.25,0.9,1.75)
    s.win(FW,0.5,1.2,3.5,5.7)
    s.box(CU+6.2,CU+8.0,CV-0.9,CV+0.9,8.2,9.9,mat='wall')
    s.pyramid(CU+7.1,CV,1.15,1.15,9.9,TOTAL,mat='roof')
    s.box(CU+7.02,CU+7.18,CV-0.07,CV+0.07,TOTAL,TOTAL+0.85,mat='trim')
    s.box(CU+6.8,CU+7.4,CV-0.07,CV+0.07,TOTAL+0.45,TOTAL+0.6,mat='trim')
    s.win(FE,0.5,0.7,7.5,8.2,'disc')
    s.band(u0,u1,v0,v1,2.55,2.8,mat='accent',off=0.07)
    s.steps(FE,0.5,w=2.6,top=2.0,n=6)
    s.chimney(CU-7.5,CV+2.2,7.8,9.9,0.75,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 11.0m from nomination form, documented dimensions and photo proportion.",photo_credit="SHPO substitute nomination PDF (NPS not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
