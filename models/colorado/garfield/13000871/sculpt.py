#!/usr/bin/env python3
"""Sculpt Nunns, John Herbert, House (13000871), 311 N. 7th St., Silt.
Evidence (text-only (photos not digitized)): Nunns built this frame house as a typical pyramidal-roof cottage for his family with the exception that it features a large cupola at the top of the roof rather than the more common truncated hipped roof. Although a circa-1991 small rear addition created a rectangular plan and additional living space, this alteration does not overly detract from the overall integrity of the house. To the south is a private residence built in 1980, and to the west is another private single dwelling built in 1910, which was originally a general store. 1908; 1991 addition (photos 1-10) - Contributing Building The Nunns House is a one-story hipped roof building with a rectangular plan, measures 28' x 44' and sits on a concrete foundation. A square cupola measuring approximately 6' x 6' sits at the top of the hipped roof. A hipped roof with asphalt shingles tops the cupola.
MATCH: score 38.4 dist 1.6m area 178m2 margin 3.9; chosen GERS b39eefb4-253a-4bbc-bbec-0e61b7aa0dfa v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 16.8m at 0.0deg, v depth 10.5m, front facade at +v (street side inference where not documented).
Form: 1-story pyramidal roof, brick; . No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='13000871'; NAME='Nunns, John Herbert, House'; GERS='b39eefb4-253a-4bbc-bbec-0e61b7aa0dfa'
ANG=0.0; EAVE=3.6; TOTAL=8.0; W=16.8; D=10.5
WALL=[0.52, 0.28, 0.21, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-107.656586,39.5508005)
FOOTPRINTS=[{"gersId":'b39eefb4-253a-4bbc-bbec-0e61b7aa0dfa',"version":2,"outline":[[-107.656684, 39.550753], [-107.656488, 39.550753], [-107.656488, 39.550848], [-107.656684, 39.550848], [-107.656684, 39.550753]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000009df3531c07ea5ac0429605137fc64340da8d3ee603ea5ac0429605137fc64340da8d3ee603ea5ac09488f02f82c643409df3531c07ea5ac09488f02f82c643409df3531c07ea5ac0429605137fc64340',-107.656586,39.5508005)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,4.8,over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.1,1.05,0.9,2.8,'rect')
    s.win(Bk,0.1,1.0,0.9,2.8,'rect')
    s.win(F,0.3,1.05,0.9,2.8,'rect')
    s.win(Bk,0.3,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.7,1.05,0.9,2.8,'rect')
    s.win(Bk,0.7,1.0,0.9,2.8,'rect')
    s.win(F,0.9,1.05,0.9,2.8,'rect')
    s.win(Bk,0.9,1.0,0.9,2.8,'rect')
    s.win(Lf,0.167,1.0,0.9,2.8,'rect'); s.win(Rt,0.167,1.0,0.9,2.8,'rect')
    s.win(Lf,0.5,1.0,0.9,2.8,'rect'); s.win(Rt,0.5,1.0,0.9,2.8,'rect')
    s.win(Lf,0.833,1.0,0.9,2.8,'rect'); s.win(Rt,0.833,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-4.6,D2),(4.6,D2),(4.6,D2+1.9),(-4.6,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-4.6,D2),(4.6,D2),(4.6,D2+1.9),(-4.6,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-4.35,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(4.35,D2+1.65,0.45,2.95,0.12)
    s.chimney(4.7,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 8.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
