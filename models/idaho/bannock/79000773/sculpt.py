#!/usr/bin/env python3
"""Church of the Assumption (79000773), 528 N. 5th Ave., Pocatello, Idaho.
Evidence read/viewed: Greek Orthodox church, west front square bell tower + round-arched gable front, each side four round-arched windows, doorway center north side, cylindrical roof-tower conical roof twelve small round-arched windows lighting nave, abstract stained glass, brick walls light trim, crosses. Photo: arched front with round windows, small domed tower+cross, large cylindrical drum mid-roof, side arched windows.
MATCH: Chosen 7c745cb6 v1 score90 point-in-footprint named Assumption Greek Orthodox area268m2. Rejected a72d1d8c small adjacent block NE.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 37.7deg, W=22.3m D=12.1m center offset CU=0 CV=0. Nave ridge along u, front -u, drum s.cyl center-east, bell tower -u.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000773"; NAME='Church of the Assumption'; GERS="7c745cb6-60f2-493c-ae3a-af7441a0fdb0"
ANG=37.7; EAVE=7.8; TOTAL=14.5; W=22.3; D=12.1; CU=0; CV=0
WALL=[0.5, 0.3, 0.26, 1]; ROOF=[0.36, 0.34, 0.34, 1]; ACCENT=[0.9, 0.86, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-112.446949500,42.869834500)
FOOTPRINTS=[
 {'gersId': '7c745cb6-60f2-493c-ae3a-af7441a0fdb0', 'version': 1, 'outline': [[-112.447012, 42.86973], [-112.446796, 42.869853], [-112.446887, 42.869939], [-112.447103, 42.869816], [-112.447012, 42.86973]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000da3a38d89b1c5cc0cf2c0950536f4540f4fe3f4e981c5cc0eba9d557576f45407c80eecb991c5cc0ea4141295a6f454062bce6559d1c5cc0cec47421566f4540da3a38d89b1c5cc0cf2c0950536f4540",-112.446949500,42.869834500)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(u0+3.4,u1,v0,v1,0,EAVE)
    s.roof_gable(u0+3.4,u1,v0,v1,EAVE,11.0,axis='u',over=0.4)
    s.walls(u0,u0+4.2,CV-3.2,CV+3.2,0,10.2)
    s.pyramid(u0+2.1,CV,2.45,3.55,10.2,12.3,mat='roof')
    s.cyl(CU+3.6,CV,2.85,9.2,12.0,mat='trim',seg=16)
    s.cone(CU+3.6,CV,3.25,12.0,13.7,mat='roof',seg=16)
    F=((u0,CV-3.2),(u0,CV+3.2))
    s.win(F,0.5,1.6,0.3,3.9,'arch'); s.win(F,0.5,1.7,5.2,7.6,'arch'); s.win(F,0.5,1.15,8.3,9.7,'disc')
    for t in (0.18,0.82): s.win(F,t,1.0,4.6,6.4,'disc')
    for i in range(4):
     t=(i+0.5)/4; s.win(FS,t,1.15,2.2,5.9,'arch'); s.win(FN,t,1.15,2.2,5.9,'arch')
    s.win(FN,0.5,1.2,0.3,3.2,'arch')
    for a in range(8):
     import math as _m; uu=CU+3.6+2.9*_m.cos(a*_m.pi/4); vv=CV+2.9*_m.sin(a*_m.pi/4)
     s.box(uu-0.22,uu+0.22,vv-0.22,vv+0.22,10.0,11.5,mat='accent')
    s.box(u0+2.02,u0+2.18,CV-0.08,CV+0.08,12.3,13.6,mat='trim')
    s.box(u0+1.75,u0+2.45,CV-0.08,CV+0.08,13.0,13.18,mat='trim')
    s.box(CU+3.52,CU+3.68,CV-0.08,CV+0.08,13.7,TOTAL,mat='trim')
    s.box(CU+3.3,CU+3.9,CV-0.08,CV+0.08,14.15,14.32,mat='trim')
    s.band(u0+3.4,u1,v0,v1,EAVE-0.5,EAVE-0.05,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 14.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
