#!/usr/bin/env python3
"""Hester, Patrick J. and Lydia, House (94001365), 1622 Fifteenth Ave., Lewiston, Idaho.
Evidence read/viewed: 2.5-story, stone foundation, asphalt roof, steep hipped roof broken by gables east/west/south/NE corner, slightly flared eaves/gable ends, small north dormer exaggerating flare, one-story porch across north facade curving NE corner to projecting east bay, coupled Roman Doric fluted columns, turned balusters, broad pediment over door, seven steps, enclosed rear south porch, Palladian windows all gable ends, north door transom/sidelights, aluminum clapboard siding, interior chimney east slope. Photo: steep hip, NE gable, porch.
MATCH: Chosen 625b9018 v4 score90 point-in-footprint area276m2. Duplicate-claim note: also 2nd candidate for Asposas 94001366 (28.5) — grouped there as rejected, this ref owns it. Rejected d3070360 (Asposas).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.7deg, W=14.0m D=20.9m center offset CU=-1.6 CV=1.2. Front north +v; main block north/center, rear enclosed porch south demoted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94001365"; NAME='Hester, Patrick J. and Lydia, House'; GERS="625b9018-6666-4b37-8147-bc2542f63e60"
ANG=0.7; EAVE=7.0; TOTAL=10.8; W=14.0; D=20.9; CU=-1.6; CV=1.2
WALL=[0.84, 0.8, 0.7, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.93, 0.9, 0.84, 1]; TEXTURE="clapboard"
ANCHOR=(-117.008402267,46.404793867)
FOOTPRINTS=[
 {'gersId': '625b9018-6666-4b37-8147-bc2542f63e60', 'version': 4, 'outline': [[-117.0083335, 46.4048993], [-117.0085159, 46.4048977], [-117.0085125, 46.4047091], [-117.0083596, 46.4047104], [-117.0083608, 46.4047732], [-117.0083313, 46.4047735], [-117.0083335, 46.4048993]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000857d3b8988405dc02ed681bdd3334740bfff45868b405dc0e1dc15b0d3334740dc4603788b405dc06172fe81cd334740e426b4f688405dc0f02ce68ccd33474061a4bcfb88405dc00d26b49bcf3347401f42018088405dc0cb64389ecf334740857d3b8988405dc02ed681bdd3334740",-117.008402267,46.404793867)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(u0,u1,CV-3.0,v1,0,EAVE)
    s.roof_hip(u0,u1,CV-3.0,v1,EAVE,TOTAL,3.2,over=0.5)
    s.roof_gable(CU+1.0,u1,CV+2.5,v1,EAVE-0.8,TOTAL-1.0,axis='v',over=0.35)
    s.roof_gable(u0,CU-1.0,CV+2.5,v1,EAVE-0.8,TOTAL-1.4,axis='v',over=0.35)
    s.walls(u0+0.6,u1-0.6,v0,CV-2.7,0,3.4)
    s.roof_shed_v(u0+0.6,u1-0.6,v0,CV-2.7,3.2,3.9,over=0.3)
    s.win(FN,0.42,1.2,0.85,3.35,'door')
    for t in (0.15,0.68,0.88): s.win(FN,t,1.05,1.5,3.4); s.win(FN,t,1.05,4.5,6.3)
    s.win(FN,0.78,1.55,7.2,8.9,'arch'); s.win(FN,0.2,1.4,7.0,8.5,'arch')
    for t in (0.4,0.7): s.win(FE,t,1.05,1.5,3.4); s.win(FE,t,1.05,4.5,6.3); s.win(FW,t,1.05,1.5,3.4); s.win(FW,t,1.05,4.5,6.3)
    s.roof_shed_v(u0-0.1,u1+1.6,v1,v1+2.1,4.0,3.6,over=0.2)
    for uu in (u0+0.4,CU-2.6,CU+0.4,CU+3.2,u1+1.35):
     s.column(uu-0.18,v1+1.9,0.75,3.65,0.1); s.column(uu+0.18,v1+1.9,0.75,3.65,0.1)
    s.rail(((u0,v1+2.05),(u1+1.5,v1+2.05)),0.8,1.65,n=13)
    s.pyramid(CU-1.15,v1+1.05,1.9,1.05,4.0,5.0,mat='roof')
    s.dormer(CU-3.6,v1-0.4,'S',7.6,w=1.1,h=1.3,depth=1.2)
    s.steps(FN,0.42,w=2.0,top=0.8,n=5)
    s.chimney(CU+4.2,CV+0.5,8.0,11.2,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
