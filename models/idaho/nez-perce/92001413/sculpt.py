#!/usr/bin/env python3
"""McLaren, William and Elizabeth, House (92001413), 1602 15th Ave., Lewiston, Idaho.
Evidence read/viewed: Two-story main cube on high basement, cross-gable, two one-story hipped ells south, coursed ashlar stone foundation, wood clapboards, asphalt roof, Palladian window center broad north gable second story, wrap-around porch NW corner on six Tuscan columns, turned balusters, triangular pediment over door, bay windows first story, 1/1 sash, small lights upper windows. Photo: north/west corner, porch, cross gables.
MATCH: Chosen 0f6386d5 v4 score90 point-in-footprint area231m2. Rejected d3070360 (Asposas house east, separate ref) and a16688e9 rear neighbor.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.8deg, W=13.2m D=19.8m center offset CU=-1.2 CV=0.5. Front north +v; main block north portion, hipped ells demoted south within footprint.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001413"; NAME='McLaren, William and Elizabeth, House'; GERS="0f6386d5-a9c5-40e6-9563-42c570ceb20e"
ANG=0.8; EAVE=6.6; TOTAL=9.6; W=13.2; D=19.8; CU=-1.2; CV=0.5
WALL=[0.84, 0.8, 0.7, 1]; ROOF=[0.38, 0.33, 0.3, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="clapboard"
ANCHOR=(-117.009129610,46.404808280)
FOOTPRINTS=[
 {'gersId': '0f6386d5-a9c5-40e6-9563-42c570ceb20e', 'version': 4, 'outline': [[-117.0091171, 46.4049027], [-117.0092324, 46.4049016], [-117.0092292, 46.4047463], [-117.0091648, 46.4047469], [-117.0091643, 46.4047229], [-117.0090758, 46.4047237], [-117.0090771, 46.4047829], [-117.0090583, 46.4047831], [-117.0090604, 46.4048866], [-117.0091167, 46.4048861], [-117.0091171, 46.4049027]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000006695e35f95405dc0f34707dad333474012047e4397405dc08e0ccdd0d3334740c40a123697405dc0a8d60cbace3347408f11f52796405dc0255415bfce3347409b32dc2596405dc09db8c1f5cd334740d80baab294405dc043b577fccd3347401fe91db894405dc072bd12edcf3347407990436994405dc09c3cc0eecf334740136c127294405dc058cbf852d33347403d16365e95405dc0700dc74ed33347406695e35f95405dc0f34707dad3334740",-117.009129610,46.404808280)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(u0,u1,CV-2.5,v1,0,EAVE)
    s.roof_gable(u0,u1,CV-2.5,v1,EAVE,TOTAL,axis='v',over=0.4)
    s.roof_gable(CU-3.6,CU+3.6,CV+1.5,v1,EAVE-0.6,TOTAL-0.7,axis='u',over=0.35)
    for a,b in ((u0+0.5,CU-0.4),(CU+0.4,u1-0.5)):
     s.walls(a,b,v0,CV-2.2,0,3.4); s.roof_hip(a,b,v0,CV-2.2,3.4,5.0,1.6,over=0.3)
    s.win(FN,0.42,1.15,0.9,3.2,'door')
    for t in (0.15,0.68,0.88): s.win(FN,t,1.0,1.5,3.3); s.win(FN,t,1.0,4.4,6.1)
    s.win(FN,0.42,1.6,6.9,8.6,'arch')
    for t in (0.35,0.65): s.win(FW,t,1.0,1.5,3.3); s.win(FW,t,1.0,4.4,6.1)
    for t in (0.4,0.7): s.win(FE,t,1.0,1.5,3.3); s.win(FE,t,1.0,4.4,6.1)
    s.roof_shed_v(u0-0.1,CU+2.6,v1,v1+2.0,3.95,3.55,over=0.18)
    s.roof_shed_u(u0-2.0,u0,CV+2.0,v1+2.0,3.55,3.95,over=0.18)
    for uu in (u0+0.3,CU-2.2,CU+0.2,CU+2.4): s.column(uu,v1+1.8,0.55,3.6,0.11)
    for vv in (CV+3.0,CV+6.0): s.column(u0-1.8,vv,0.55,3.6,0.11)
    s.rail(((u0,v1+1.95),(CU+2.55,v1+1.95)),0.6,1.45,n=11)
    s.pyramid(CU-1.05,v1+1.0,1.5,1.0,3.95,4.85,mat='roof')
    s.band(u0,u1,CV-2.5,v1,0,0.85,mat='accent',off=0.06)
    s.chimney(CU+3.2,CV+0.5,6.5,10.1,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
