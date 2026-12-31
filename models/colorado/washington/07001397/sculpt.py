#!/usr/bin/env python3
"""Akron Gymnasium (07001397), W. 4th St. & Custer Ave., Akron.
Evidence (text+photos): Red brick gym complex: 2-story classroom east, central gym domed concrete roof skylights, 2-story backstage west, 1-story garage/shop, other flat roofs, main east entrance setback. Photo1 viewed (side).
MATCH: candidate#0 score90.0 dist0.0m area934m2 name=None evidence=['point-in-footprint', 'dist 0.0m']; problem: none; demolished high school not modelled. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 49.7m at 177.6deg, v depth 21.9m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='07001397'; NAME='Akron Gymnasium'; GERS='08230915-efaa-4cca-baeb-7d129b1b4db5'
ANG=177.6; EAVE=8.8; TOTAL=10.8; W=49.7; D=21.9
WALL=[0.55, 0.28, 0.21, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/concrete'
ANCHOR=(-103.2175974, 40.16181307142857)
FOOTPRINTS=[{"gersId":'08230915-efaa-4cca-baeb-7d129b1b4db5',"version":4,"outline":[[-103.2174052, 40.1617805], [-103.217407, 40.161928], [-103.2179827, 40.1619239], [-103.2179805, 40.1617477], [-103.2175004, 40.1617511], [-103.2175008, 40.1617798], [-103.2174052, 40.1617805]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000befe7ff7e9cd59c0b5503239b5144440f9ba0cffe9cd59c04227840eba14444000e6b56df3cd59c06b781fecb91444409baa7b64f3cd59c003da0c26b41444407c37cc86ebcd59c0c74b9242b4144440a5b67988ebcd59c0a3135333b5144440befe7ff7e9cd59c0b5503239b5144440',-103.2175974,40.16181307142857)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # Stage 2: openings/features
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.44,'rect')
        s.win(Bk,t,1.05,0.9,3.44,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,0.9,3.44,'rect'); s.win(Rt,t,1.0,0.9,3.44,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:
        if not (t==0.5 and 1==0): s.win(F,t,1.15,5.0,7.54,'rect')
        s.win(Bk,t,1.05,5.0,7.54,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(Lf,t,1.0,5.0,7.54,'rect'); s.win(Rt,t,1.0,5.0,7.54,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,4.1,4.32,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.chimney(13.9,0,EAVE-0.4,TOTAL+0.9,0.85)
    s.cyl(0,0,4.8,EAVE,TOTAL-0.6,mat='trim',seg=14)  # drum
    s.cone(0,0,5.3,TOTAL-0.6,TOTAL+1.4,mat='roof',seg=14)  # dome (conical approx)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.8m/total 10.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
