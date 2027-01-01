#!/usr/bin/env python3
"""Harris, W. C., House (84000864), 102 Taylor St., Sterling.
Evidence (text+photos): 2.5-story Foursquare buff common-bond brick red sandstone foundation, pyramidal asphalt roof gabled dormer each elevation Palladian front dormer, wide soffit entablature, stone lintels/sills, wraparound porch square brick piers. Photo1 viewed.
MATCH: candidate#0 score34.8 dist5.2m area157m2 name=None evidence=['dist 5.2m']; problem: none. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 15.7m at 151.0deg, v depth 10.1m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='84000864'; NAME='Harris, W. C., House'; GERS='bc3d3030-e60a-4e47-9fc8-b766bb784b71'
ANG=151.0; EAVE=7.4; TOTAL=10.2; W=15.7; D=10.1
WALL=[0.78, 0.65, 0.45, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.21092322, 40.619034240000005)
FOOTPRINTS=[{"gersId":'bc3d3030-e60a-4e47-9fc8-b766bb784b71',"version":4,"outline":[[-103.2108355, 40.6190383], [-103.2109963, 40.619107], [-103.2110548, 40.6190282], [-103.210894, 40.6189594], [-103.2108355, 40.6190383]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000007e552e547ecd59c058bca2a53c4f4440ee04a0f680cd59c0c2dceee53e4f44407ceafdeb81cd59c0a026e9503c4f44400c3b8c497fcd59c0a146c60f3a4f44407e552e547ecd59c058bca2a53c4f4440',-103.21092322,40.619034240000005)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,2.8,over=0.45)
    # Stage 2: openings/features
    for t in [0.167, 0.5, 0.833]:
        if not (t==0.5 and 0==0): s.win(F,t,1.35,0.9,3.01,'rect')
        s.win(Bk,t,1.05,0.9,3.01,'rect')
    for t in [0.25, 0.75]: s.win(Lf,t,1.0,0.9,3.01,'rect'); s.win(Rt,t,1.0,0.9,3.01,'rect')
    for t in [0.167, 0.5, 0.833]:
        if not (t==0.5 and 1==0): s.win(F,t,1.35,4.3,6.41,'rect')
        s.win(Bk,t,1.05,4.3,6.41,'rect')
    for t in [0.25, 0.75]: s.win(Lf,t,1.0,4.3,6.41,'rect'); s.win(Rt,t,1.0,4.3,6.41,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.4,3.62,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.box(-W2,W2,D2,D2+2.1,2.95,3.18,mat='roof')  # porch roof
    s.box(-W2,W2,D2,D2+2.1,0.28,0.5,mat='trim')  # porch deck
    s.column(-6.5,D2+1.85,0.5,2.95,0.12)
    s.column(-3.9,D2+1.85,0.5,2.95,0.12)
    s.column(-1.3,D2+1.85,0.5,2.95,0.12)
    s.column(1.3,D2+1.85,0.5,2.95,0.12)
    s.column(3.9,D2+1.85,0.5,2.95,0.12)
    s.column(6.5,D2+1.85,0.5,2.95,0.12)
    s.dormer(-3.9,D2-1.2,'N',EAVE+0.25,w=1.25,h=1.45,depth=1.5)
    s.dormer(3.9,D2-1.2,'N',EAVE+0.25,w=1.25,h=1.45,depth=1.5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 10.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
