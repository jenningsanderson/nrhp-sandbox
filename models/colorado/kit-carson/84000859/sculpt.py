#!/usr/bin/env python3
"""Burlington State Armory (84000859), 191 14th St., Burlington.
Evidence (text+photos): 1926 2.5-story brick armory, battlement roofline, central pavilion twin polygonal towers flanking segmental-arch granite entrance STATE ARMORY, corbelled cornice stringcourse, double stairway, thin tower window breaks. Photo1 viewed.
MATCH: candidate#0 score115.0 dist0.0m area591m2 name=Burlington State Armory evidence=['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Burlington State Armory'"]; problem: none. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 33.9m at 179.8deg, v depth 17.3m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='84000859'; NAME='Burlington State Armory'; GERS='5a4a3604-91bd-42b7-aaea-c6c2dd2a9029'
ANG=179.8; EAVE=9.2; TOTAL=10.4; W=33.9; D=17.3
WALL=[0.5, 0.26, 0.2, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-102.26841808, 39.3020835)
FOOTPRINTS=[{"gersId":'5a4a3604-91bd-42b7-aaea-c6c2dd2a9029',"version":5,"outline":[[-102.2682611, 39.3020204], [-102.2682604, 39.3021772], [-102.2686536, 39.3021782], [-102.2686542, 39.3020213], [-102.2682611, 39.3020204]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000007fd29a302b9159c0c85cbe9aa8a64340f633ab2d2b9159c066cc13beada64340f87cde9e319159c0364877c6ada64340b7bb62a1319159c003194ba2a8a643407fd29a302b9159c0c85cbe9aa8a64340',-102.26841808,39.3020835)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')  # flat roof/parapet
    # Stage 2: openings/features
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.57,'rect')
        s.win(Bk,t,1.05,0.9,3.57,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,1.0,0.9,3.57,'rect'); s.win(Rt,t,1.0,0.9,3.57,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 1==0): s.win(F,t,1.15,5.2,7.87,'rect')
        s.win(Bk,t,1.05,5.2,7.87,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(Lf,t,1.0,5.2,7.87,'rect'); s.win(Rt,t,1.0,5.2,7.87,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,4.3,4.52,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.cyl(-1*2.6,D2+0.2,1.15,0,TOTAL+0.7,mat='wall',seg=8)  # flanking tower
    s.box(-1*2.6-1.2,-1*2.6+1.2,D2-0.9,D2+1.3,TOTAL+0.7,TOTAL+1.15,mat='trim')  # battlement cap
    s.cyl(1*2.6,D2+0.2,1.15,0,TOTAL+0.7,mat='wall',seg=8)  # flanking tower
    s.box(1*2.6-1.2,1*2.6+1.2,D2-0.9,D2+1.3,TOTAL+0.7,TOTAL+1.15,mat='trim')  # battlement cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.2m/total 10.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
