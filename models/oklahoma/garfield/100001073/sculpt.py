#!/usr/bin/env python3
"""Harrison School (100001073), , Enid.
Evidence: 1919-37 two-story red-brick Collegiate Gothic school, flat roof, limestone trim, large bands of classroom windows, two articulated south entries with Tudor-arch stone surrounds and raised steps, parapet with Gothic stone panels. Photos viewed (south elevation, entry, parapet detail). Gymnasium (1979, non-contributing) not modelled.
MATCH: score 90 point-in-footprint, 627m2, margin over gym footprint west; identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (33.9m at 179.6deg), v depth 18.5m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100001073"; NAME='Harrison School'; GERS="eb043424-bcc6-463d-b06b-1061b66d26bc"
ANG=179.59; EAVE=8.6; TOTAL=9.4; W=33.9; D=18.5
WALL=[0.55, 0.26, 0.2, 1]; ROOF=[0.35, 0.35, 0.36, 1]; ACCENT=[0.75, 0.72, 0.66, 1]; TEXTURE="brick"
ANCHOR=(-97.88078945000001, 36.4096229)
FOOTPRINTS=[{'gersId': "eb043424-bcc6-463d-b06b-1061b66d26bc", 'version': 1, 'outline': [[-97.8805996, 36.4097055], [-97.8809778, 36.4097077], [-97.8809793, 36.4095403], [-97.8806011, 36.4095381], [-97.8805996, 36.4097055]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b9b76cbe5b7858c0e4bed53a7134424021e0b5f0617858c0ae354a4d71344240fe7c00f7617858c0707209d16b3442409654b7c45b7858c0a5fb94be6b344240b9b76cbe5b7858c0e4bed53a71344240",-97.88078945000001,36.4096229)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0,u1,v0,v1,0,EAVE)
    s.box(u0,u1,v0,v1,EAVE,EAVE+0.5,mat='wall')
    # Stage 2: openings/features
    s.win(F,0.14,4.2,1.6,4.0,'rect')
    s.win(F,0.32,4.2,1.6,4.0,'rect')
    s.win(F,0.68,4.2,1.6,4.0,'rect')
    s.win(F,0.86,4.2,1.6,4.0,'rect')
    s.win(F,0.14,4.2,5.0,7.9,'rect')
    s.win(F,0.32,4.2,5.0,7.9,'rect')
    s.win(F,0.68,4.2,5.0,7.9,'rect')
    s.win(F,0.86,4.2,5.0,7.9,'rect')
    s.win(F,0.42,1.8,0.9,3.6,'door')
    s.win(F,0.58,1.8,0.9,3.6,'door')
    s.win(Bk,0.15,3.4,1.6,4.0,'rect')
    s.win(Bk,0.35,3.4,1.6,4.0,'rect')
    s.win(Bk,0.55,3.4,1.6,4.0,'rect')
    s.win(Bk,0.75,3.4,1.6,4.0,'rect')
    s.win(Bk,0.9,3.4,1.6,4.0,'rect')
    s.win(Bk,0.15,3.4,5.0,7.9,'rect')
    s.win(Bk,0.35,3.4,5.0,7.9,'rect')
    s.win(Bk,0.55,3.4,5.0,7.9,'rect')
    s.win(Bk,0.75,3.4,5.0,7.9,'rect')
    s.win(Bk,0.9,3.4,5.0,7.9,'rect')
    s.win(Lf,0.3,2.6,1.6,4.0,'rect')
    s.win(Lf,0.7,2.6,1.6,4.0,'rect')
    s.win(Rt,0.3,2.6,5.0,7.9,'rect')
    s.win(Rt,0.7,2.6,5.0,7.9,'rect')
    # Stage 3: materials/refinement
    s.band(u0,u1,v0,v1,8.2,8.6,mat='trim',off=0.09)
    for t in (0.42,0.58):
     s.box(u0+(u1-u0)*t-1.5,u0+(u1-u0)*t+1.5,D2,D2+0.35,0,4.6,mat='trim')
     s.steps(F,t,w=2.6,top=0.9,n=5)
    for t in (0.14,0.5,0.86): s.box(u0+(u1-u0)*t-1.8,u0+(u1-u0)*t+1.8,D2-0.2,D2+0.25,8.6,9.4,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 9.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
