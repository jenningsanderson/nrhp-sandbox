#!/usr/bin/env python3
"""Sculpt Atwater, Samuel H., House (96000241), 821 Macon Ave., Canon City.
Evidence (text+photos): The sandstone is continued as foundations for the columns on the south and west porches and red sandstone slabs form the column bases. The walls of the structure are constructed of solid fired brick three layers thick. The brick is laid in running bond with flush mortar. Though the exterior brick walls have been painted, the rose sandstone lintels, sills and belt courses have been left natural. The west elevation bay extension contains a balcony on the second story but has since (1944) been enclosed with windows. The east gable end is ornamented with shingles in a variegated pattern and is separated from the brick by a decorative wood frieze of dentils.
MATCH: score 36.7 dist 3.3m area 270m2 margin 20.5; chosen GERS 6290c726-d9ad-4ea1-857f-bee517342f75 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 22.1m at 115.4deg, v depth 12.2m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, wood/brick; house porch tower. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='96000241'; NAME='Atwater, Samuel H., House'; GERS='6290c726-d9ad-4ea1-857f-bee517342f75'
ANG=115.4; EAVE=6.8; TOTAL=11.0; W=22.1; D=12.2
WALL=[0.7, 0.6, 0.48, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood/brick'
ANCHOR=(-105.2374152,38.443467549999994)
FOOTPRINTS=[{"gersId":'6290c726-d9ad-4ea1-857f-bee517342f75',"version":2,"outline":[[-105.2372977, 38.4434006], [-105.2374062, 38.4435812], [-105.2375327, 38.4435345], [-105.2374242, 38.4433539], [-105.2372977, 38.4434006]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000a03ab1e22f4f5ac06d03d259c13843408737c6a9314f5ac06a8fcd44c7384340c28e5abc334f5ac0e8120ebdc5384340db9145f5314f5ac0eb8612d2bf384340a03ab1e22f4f5ac06d03d259c1384340',-105.2374152,38.443467549999994)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.083,1.05,0.9,2.8,'rect')
    s.win(Bk,0.083,1.0,0.9,2.8,'rect')
    s.win(F,0.25,1.05,0.9,2.8,'rect')
    s.win(Bk,0.25,1.0,0.9,2.8,'rect')
    s.win(F,0.417,1.5,0.12,2.75,'door')
    s.win(Bk,0.417,1.0,0.9,2.8,'rect')
    s.win(F,0.583,1.5,0.12,2.75,'door')
    s.win(Bk,0.583,1.0,0.9,2.8,'rect')
    s.win(F,0.75,1.05,0.9,2.8,'rect')
    s.win(Bk,0.75,1.0,0.9,2.8,'rect')
    s.win(F,0.917,1.05,0.9,2.8,'rect')
    s.win(Bk,0.917,1.0,0.9,2.8,'rect')
    s.win(Lf,0.167,1.0,0.9,2.8,'rect'); s.win(Rt,0.167,1.0,0.9,2.8,'rect')
    s.win(Lf,0.5,1.0,0.9,2.8,'rect'); s.win(Rt,0.5,1.0,0.9,2.8,'rect')
    s.win(Lf,0.833,1.0,0.9,2.8,'rect'); s.win(Rt,0.833,1.0,0.9,2.8,'rect')
    s.win(F,0.083,1.05,4.05,5.95,'rect')
    s.win(Bk,0.083,1.0,4.05,5.95,'rect')
    s.win(F,0.25,1.05,4.05,5.95,'rect')
    s.win(Bk,0.25,1.0,4.05,5.95,'rect')
    s.win(F,0.417,1.05,4.05,5.95,'rect')
    s.win(Bk,0.417,1.0,4.05,5.95,'rect')
    s.win(F,0.583,1.05,4.05,5.95,'rect')
    s.win(Bk,0.583,1.0,4.05,5.95,'rect')
    s.win(F,0.75,1.05,4.05,5.95,'rect')
    s.win(Bk,0.75,1.0,4.05,5.95,'rect')
    s.win(F,0.917,1.05,4.05,5.95,'rect')
    s.win(Bk,0.917,1.0,4.05,5.95,'rect')
    s.win(Lf,0.167,1.0,4.05,5.95,'rect'); s.win(Rt,0.167,1.0,4.05,5.95,'rect')
    s.win(Lf,0.5,1.0,4.05,5.95,'rect'); s.win(Rt,0.5,1.0,4.05,5.95,'rect')
    s.win(Lf,0.833,1.0,4.05,5.95,'rect'); s.win(Rt,0.833,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-6.1,D2),(6.1,D2),(6.1,D2+1.9),(-6.1,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-6.1,D2),(6.1,D2),(6.1,D2+1.9),(-6.1,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-5.85,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(5.85,D2+1.65,0.45,2.95,0.12)
    s.chimney(6.2,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.dormer(-5.5,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(5.5,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
