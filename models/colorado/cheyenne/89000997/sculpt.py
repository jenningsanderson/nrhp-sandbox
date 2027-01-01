#!/usr/bin/env python3
"""Cheyenne County Courthouse (89000997), 51 S. 1st St., Cheyenne Wells.
Evidence (text+photos): Georgian Revival courthouse, rectangular+rear addition, 2 stories+attic+basement, red brick/concrete brick, hipped wood-shingle roof, central south entrance pilasters, grouped windows, dormer. Photo1 viewed.
MATCH: candidate#0 score115.0 dist0.0m area648m2 name=Cheyenne County Courthouse evidence=['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Cheyenne County Courthouse'"]; problem: none. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 28.9m at 109.6deg, v depth 27.7m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='89000997'; NAME='Cheyenne County Courthouse'; GERS='cfb4d3fc-0735-4ebd-9ac8-2e237ab7c2de'
ANG=109.6; EAVE=8.2; TOTAL=11.0; W=28.9; D=27.7
WALL=[0.52, 0.24, 0.19, 1]; ROOF=[0.3, 0.28, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-102.34923565, 38.82102345)
FOOTPRINTS=[{"gersId":'cfb4d3fc-0735-4ebd-9ac8-2e237ab7c2de',"version":2,"outline":[[-102.3493148, 38.8210455], [-102.3493739, 38.8210345], [-102.3493168, 38.8208484], [-102.3490357, 38.8209008], [-102.3490904, 38.8210791], [-102.3491084, 38.8211376], [-102.3493304, 38.8210962], [-102.3493148, 38.8210455]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000080000009080762c5b9659c09483d90418694340dda458245c9659c0a13193a81769434060fcd9345b9659c0aa7c748f11694340bc28d599569659c04fa10447136943403ed6427f579659c0edf6b41e196943409230c2ca579659c00ac270091b694340e9dfe46d5b9659c058ef26ae196943409080762c5b9659c09483d90418694340',-102.34923565,38.82102345)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,7.8,over=0.45)
    # Stage 2: openings/features
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.26,'rect')
        s.win(Bk,t,1.05,0.9,3.26,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(Lf,t,1.0,0.9,3.26,'rect'); s.win(Rt,t,1.0,0.9,3.26,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 1==0): s.win(F,t,1.15,4.7,7.06,'rect')
        s.win(Bk,t,1.05,4.7,7.06,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(Lf,t,1.0,4.7,7.06,'rect'); s.win(Rt,t,1.0,4.7,7.06,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.8,4.02,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.chimney(8.1,0,EAVE-0.4,TOTAL+0.9,0.85)
    s.dormer(-7.2,D2-1.2,'N',EAVE+0.25,w=1.25,h=1.45,depth=1.5)
    s.dormer(7.2,D2-1.2,'N',EAVE+0.25,w=1.25,h=1.45,depth=1.5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 11.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
