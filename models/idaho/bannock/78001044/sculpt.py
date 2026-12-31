#!/usr/bin/env python3
"""St. Joseph's Catholic Church (78001044), 455 N. Hayes, Pocatello, Idaho.
Evidence read/viewed: Stone Gothic Revival parish church, clapboarded wood-frame open belfry capped octagonal copper spire ball+cross finial, second-story round windows: gable Star-of-David motif (not modelled as star geometry; round window only), tower two wheel windows, Gothic lancets, stone nave. Photo: front tower left, steep gable nave right, round window over paired lancets, spire cross.
MATCH: Chosen 999c8210 v2 score103 point-in-footprint named Saint Joseph Chapel area430m2. Rejected 62a0fffe adjacent block 4.8m (parish/school mass).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 39.3deg, W=29.0m D=14.9m center offset CU=0 CV=0. Nave ridge along u, front/tower -u end; spire cone (octagonal approx) + cross, not statue.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001044"; NAME="St. Joseph's Catholic Church"; GERS="999c8210-98f1-4e00-92ca-2fa0a3ce8f6d"
ANG=39.3; EAVE=7.6; TOTAL=24.0; W=29.0; D=14.9; CU=0; CV=0
WALL=[0.58, 0.52, 0.46, 1]; ROOF=[0.3, 0.34, 0.36, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="ashlar"
ANCHOR=(-112.457158600,42.862699100)
FOOTPRINTS=[
 {'gersId': '999c8210-98f1-4e00-92ca-2fa0a3ce8f6d', 'version': 2, 'outline': [[-112.4570802, 42.8628337], [-112.4573538, 42.8626683], [-112.457237, 42.8625645], [-112.4569634, 42.8627299], [-112.4570802, 42.8628337]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008ba94fcd401d5cc07fb1ad55716e4540e36cdf48451d5cc0e1e533ea6b6e45405b61fa5e431d5cc065187783686e4540049e6ae33e1d5cc003e4f0ee6d6e45408ba94fcd401d5cc07fb1ad55716e4540",-112.457158600,42.862699100)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; u0=CU-W2; u1=CU+W2; v0=CV-D2; v1=CV+D2
FN=((u0,v1),(u1,v1)); FS=((u1,v0),(u0,v0)); FE=((u1,v0),(u1,v1)); FW=((u0,v1),(u0,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(u0+5.2,u1,v0+1.2,v1-1.2,0,EAVE)
    s.roof_gable(u0+5.2,u1,v0+1.2,v1-1.2,EAVE,12.4,axis='u',over=0.4)
    s.walls(u0,u0+5.6,v0+2.2,v1-2.2,0,11.5)
    s.walls(u0+0.5,u0+5.1,v0+2.7,v1-2.7,11.5,16.2,mat='trim')
    s.cone(u0+2.8,CV,3.1,16.2,22.6,mat='roof',seg=8)
    F=((u0,v0+2.2),(u0,v1-2.2)); s.win(F,0.5,1.6,0.3,4.2,'gothic')
    s.win(F,0.5,1.5,7.6,9.6,'disc')
    s.win(((u0+0.5,CV-2.3),(u0+0.5,CV+2.3)),0.5,1.5,12.3,15.6,'gothic')
    G=((u1,v0+1.2),(u1,v1-1.2)); s.win(G,0.5,2.0,6.8,9.4,'disc')
    for t in (0.32,0.68): s.win(G,t,1.05,1.6,5.2,'gothic')
    for i in range(5):
     t=(i+0.5)/5; s.win(FS,t,1.05,1.8,5.6,'gothic'); s.win(FN,t,1.05,1.8,5.6,'gothic')
    s.box(u0+2.7,u0+2.9,CV-0.1,CV+0.1,22.6,TOTAL,mat='trim')
    s.box(u0+2.35,u0+3.25,CV-0.1,CV+0.1,23.35,23.55,mat='trim')
    s.cyl(u0+2.8,CV,0.32,22.35,22.85,mat='trim',seg=10)
    for uu,vv in ((u0+5.2,v0+1.2),(u0+5.2,v1-1.2),(u1,v0+1.2),(u1,v1-1.2)):
     s.box(uu-0.4,uu+0.4,vv-0.4,vv+0.4,0,5.5,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 24.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
