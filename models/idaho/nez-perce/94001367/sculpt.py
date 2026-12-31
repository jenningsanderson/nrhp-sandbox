#!/usr/bin/env python3
"""Booth, Frank, House (94001367), 1608 Seventeenth Ave., Lewiston, Idaho.
Evidence read/viewed: Rectangular block side-gable roof, front porch across front elevation, double door center north facade flanked by two single fixed windows, substantial elaborate central dormer flared gable roof, recessed shingled gable wall, circular window in dormer gable, concrete foundation, asphalt roof, aluminum siding, shingled porch wall, eave brackets, gable overhangs first-story wall ~12in. Photo: symmetric front, central dormer with round window, porch piers.
MATCH: Chosen 9dca0427 v4 score90 point-in-footprint area73m2 (7.6x9.6m fits photo scale). Rejected 383f9d09/fb8d3f1e neighbors 5-10m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, W=7.6m D=9.6m center offset CU=0 CV=0. Front north +v; side-gable ridge along u.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94001367"; NAME='Booth, Frank, House'; GERS="9dca0427-928b-48ac-b781-d52d0d8bb118"
ANG=0; EAVE=4.3; TOTAL=7.2; W=7.6; D=9.6; CU=0; CV=0
WALL=[0.86, 0.82, 0.72, 1]; ROOF=[0.34, 0.3, 0.28, 1]; ACCENT=[0.93, 0.9, 0.84, 1]; TEXTURE="clapboard"
ANCHOR=(-117.009047600,46.402756000)
FOOTPRINTS=[
 {'gersId': '9dca0427-928b-48ac-b781-d52d0d8bb118', 'version': 4, 'outline': [[-117.0090962, 46.402712], [-117.008997, 46.4027131], [-117.008999, 46.4028], [-117.0090982, 46.4027989], [-117.0090962, 46.402712]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000025613a0895405dc077da1a118c334740c630276893405dc0dc15551a8c33474097ac8a7093405dc0166a4df38e334740f5dc9d1095405dc0b12e13ea8e33474025613a0895405dc077da1a118c334740",-117.009047600,46.402756000)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(u0,u1,v0,v1-1.7,0,EAVE)
    s.roof_gable(u0,u1,v0,v1-1.7,EAVE,TOTAL,axis='u',over=0.45)
    F=((u0,v1-1.7),(u1,v1-1.7))
    s.win(F,0.5,1.45,0.45,2.85,'door')
    for t in (0.18,0.82): s.win(F,t,1.05,1.15,2.85)
    for t in (0.35,0.7): s.win(FE,t,0.95,1.15,2.85); s.win(FW,t,0.95,1.15,2.85)
    s.win(FS,0.5,0.95,1.15,2.85)
    s.walls(CU-1.35,CU+1.35,v1-3.4,v1-1.55,EAVE-0.5,EAVE+1.55,sides='EWN')
    s.roof_gable(CU-1.5,CU+1.5,v1-3.5,v1-1.45,EAVE+1.55,TOTAL+0.35,axis='v',over=0.22)
    s.win(((CU-1.35,v1-1.55),(CU+1.35,v1-1.55)),0.5,1.15,EAVE+0.05,EAVE+1.35)
    s.win(((CU-0.7,v1-1.5),(CU+0.7,v1-1.5)),0.5,0.62,EAVE+1.75,EAVE+2.35,'disc')
    s.roof_shed_v(u0-0.15,u1+0.15,v1-1.7,v1+0.15,3.45,3.15,over=0.15)
    for uu in (u0+0.35,CU-1.7,CU+1.7,u1-0.35): s.box(uu-0.22,uu+0.22,v1-0.25,v1+0.05,0.4,3.2,mat='trim')
    s.band(u0,u1,v0,v1-1.7,0,0.45,mat='accent',off=0.06)
    s.steps(((u0,v1+0.15),(u1,v1+0.15)),0.5,w=1.9,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 7.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
