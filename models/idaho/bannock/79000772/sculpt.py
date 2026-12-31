#!/usr/bin/env python3
"""Brady Memorial Chapel (79000772), Mountain View Cemetery, Pocatello, Idaho.
Evidence read/viewed: Indiana stone Gothic Revival cemetery chapel, centered entry bay slightly outset corbelled Gothic archway capped finial, finials corner piers + gable ends, iron ridge cresting, circular windows gable ends, lancet side windows with buttress piers. Photo: steep gable, round gable window, side lancets, finials.
MATCH: Chosen 310599a3 v1 score58 dist0.2m named Brady Chapel area125m2. No competing candidate within 440m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 127.7deg, W=8.9m D=14.6m center offset CU=0 CV=0. Ridge along v (long axis), entry centered -u long side, gable ends +/-v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000772"; NAME='Brady Memorial Chapel'; GERS="310599a3-ad79-4f6c-82d1-b95de5276b83"
ANG=127.7; EAVE=5.4; TOTAL=9.0; W=8.9; D=14.6; CU=0; CV=0
WALL=[0.76, 0.7, 0.6, 1]; ROOF=[0.36, 0.34, 0.34, 1]; ACCENT=[0.9, 0.86, 0.78, 1]; TEXTURE="ashlar"
ANCHOR=(-112.429777300,42.855421700)
FOOTPRINTS=[
 {'gersId': '310599a3-ad79-4f6c-82d1-b95de5276b83', 'version': 1, 'outline': [[-112.4298806, 42.8554119], [-112.4298135, 42.8553489], [-112.4296767, 42.8554335], [-112.4297384, 42.8554925], [-112.4298806, 42.8554119]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d58beb29831b5cc0fb8d1b237e6d454046787b10821b5cc0b515a0127c6d45409b96b3d27f1b5cc08f334dd87e6d454077757dd5801b5cc094bc3ac7806d4540d58beb29831b5cc0fb8d1b237e6d4540",-112.429777300,42.855421700)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.roof_gable(u0,u1,v0,v1,EAVE,8.6,axis='v',over=0.4)
    s.win(FW,0.5,1.45,0.3,3.9,'gothic')
    for t in (0.18,0.82): s.win(FW,t,1.0,1.5,4.5,'gothic')
    for t in (0.2,0.5,0.8): s.win(FE,t,1.0,1.5,4.5,'gothic')
    s.win(FN,0.5,1.35,5.9,7.5,'disc'); s.win(FS,0.5,1.35,5.9,7.5,'disc')
    s.win(FN,0.5,1.05,1.5,4.5,'gothic')
    s.box(u0-0.55,u0+0.1,CV-1.15,CV+1.15,0,4.7,mat='wall')
    s.pyramid(u0-0.22,CV,0.55,1.3,4.7,5.9,mat='roof')
    for uu,vv in ((u0,v0),(u0,v1),(u1,v0),(u1,v1)):
     s.box(uu-0.35,uu+0.35,vv-0.35,vv+0.35,0,5.9,mat='wall'); s.cone(uu,vv,0.42,5.9,7.1,mat='trim',seg=8)
    s.rail(((CU,v0+0.4),(CU,v1-0.4)),8.55,9.0,n=12)
    s.box(CU-0.07,CU+0.07,v1-0.07,v1+0.07,8.6,9.45,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 9.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
