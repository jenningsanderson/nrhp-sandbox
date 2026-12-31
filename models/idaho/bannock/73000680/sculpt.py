#!/usr/bin/env python3
"""Standrod House (73000680), 648 N. Garfield Ave., Pocatello, Idaho.
Evidence read/viewed: Rusticated gray/pink sandstone mansion, impressive size/rich decoration, letter S central block high above front porch (lettering not modelled), large tower one facade corner, small tower opposite corner with open-work metal cone repeating large tower steeple, cast-iron roof-comb cresting, long wooden verandah west+south sides following facade, turned balusters/brackets, twelve rooms 3252sqft. Photo: round corner tower conical roof, gabled center, small turret, wraparound porch.
MATCH: Chosen 5584c14a v4 score35.0 dist5.0m area168m2 margin over 28.4. Rejected neighboring houses 11m+.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 43.6deg, W=15.7m D=10.8m center offset CU=0 CV=0. Front -v long face; round tower at -u/-v corner via s.cyl, small turret opposite.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000680"; NAME='Standrod House'; GERS="5584c14a-a8a2-4990-8cb5-70c65091a587"
ANG=43.6; EAVE=8.2; TOTAL=16.5; W=15.7; D=10.8; CU=0; CV=0
WALL=[0.62, 0.55, 0.48, 1]; ROOF=[0.3, 0.28, 0.3, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="ashlar"
ANCHOR=(-112.457247250,42.865099500)
FOOTPRINTS=[
 {'gersId': '5584c14a-a8a2-4990-8cb5-70c65091a587', 'version': 4, 'outline': [[-112.457132, 42.865113], [-112.457224, 42.865183], [-112.457363, 42.865086], [-112.45727, 42.865016], [-112.457132, 42.865113]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000207d93a6411d5cc0172cd505bc6e454090bc7328431d5cc010070951be6e4540a1d9756f451d5cc01d1d5723bb6e454048dc63e9431d5cc0244223d8b86e4540207d93a6411d5cc0172cd505bc6e4540",-112.457247250,42.865099500)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(u0+1.8,u1,v0+1.6,v1,0,EAVE)
    s.roof_gable(u0+1.8,u1,v0+1.6,v1,EAVE,11.6,axis='u',over=0.45)
    s.roof_gable(CU-1.5,CU+3.5,v0+1.6,v1,EAVE-0.6,11.0,axis='v',over=0.35)
    s.cyl(u0+1.9,v0+1.9,2.05,0,10.6,mat='wall',seg=14)
    s.cone(u0+1.9,v0+1.9,2.45,10.6,15.2,mat='roof',seg=14)
    F=((u0+3.9,v0+1.6),(u1,v0+1.6))
    s.win(F,0.42,1.25,0.7,3.4,'door')
    for t in (0.12,0.68,0.9): s.win(F,t,1.05,1.6,3.6); s.win(F,t,1.05,4.8,6.9)
    s.win(F,0.42,1.1,5.2,7.4); s.win(F,0.42,0.9,8.6,10.0,'arch')
    for t in (0.35,0.7): s.win(FE,t,1.05,1.6,3.6); s.win(FE,t,1.05,4.8,6.9); s.win(FW,t,1.0,1.6,3.6)
    s.cyl(u1-0.6,v0+1.7,1.05,0,8.8,mat='wall',seg=12)
    s.cone(u1-0.6,v0+1.7,1.35,8.8,12.4,mat='roof',seg=12)
    s.box(CU+0.92,CU+1.08,CV-0.08,CV+0.08,15.2,16.5,mat='trim')
    s.roof_shed_v(CU-1.0,u1+0.4,v0-0.6,v0+1.7,4.35,4.0,over=0.15)
    for uu in (CU-0.6,CU+1.8,CU+4.2,u1+0.1): s.column(uu,v0-0.4,0.55,4.05,0.1)
    s.rail(((CU-1.0,v0-0.5),(u1+0.35,v0-0.5)),0.6,1.5,n=12)
    s.brackets(((CU-1.0,v0-0.55),(u1+0.35,v0-0.55)),4.0,n=12)
    s.rail(((u0+3.0,CV+0.2),(u1-1.0,CV+0.2)),11.15,11.75,n=14)
    s.chimney(CU+4.6,CV+2.4,9.5,12.3,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 16.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
