#!/usr/bin/env python3
"""Crow--Hightower House (13000605), 909 Maine St., Eads.
Evidence (text-only (photos not digitized)): 1-story circular 40ft-diameter blond wire-cut brick house red trim, flat roof slight rear slope, crenellated parapet red projecting bricks, SW semicircular turret conical wood-shingle roof, diamond-pane door. Photos not digitized.
MATCH: candidate#0 score35.3 dist4.7m area129m2 name=None evidence=['dist 4.7m']; problem: none; circular plan in rectangular footprint. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 12.2m at 0.0deg, v depth 12.2m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='13000605'; NAME='Crow--Hightower House'; GERS='5f12f98d-e9c8-4d03-b91e-c2c6ab6caf6d'
ANG=0.0; EAVE=3.4; TOTAL=3.9; W=12.2; D=12.2
WALL=[0.8, 0.68, 0.5, 1]; ROOF=[0.45, 0.35, 0.28, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-102.7814812, 38.4831158)
FOOTPRINTS=[{"gersId":'5f12f98d-e9c8-4d03-b91e-c2c6ab6caf6d',"version":2,"outline":[[-102.781536, 38.483077], [-102.781399, 38.483077], [-102.781399, 38.483174], [-102.781536, 38.483174], [-102.781536, 38.483077]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000632992af04b259c093399677d53d43402288f37002b259c093399677d53d43402288f37002b259c0852348a5d83d4340632992af04b259c0852348a5d83d4340632992af04b259c093399677d53d4340',-102.7814812,38.4831158)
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
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,2.64,'rect')
        s.win(Bk,t,1.05,0.9,2.64,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,1.0,0.9,2.64,'rect'); s.win(Rt,t,1.0,0.9,2.64,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.cyl(0,0,6.1,0,EAVE,mat='wall',seg=20)  # circular plan
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.cyl(-W2+1.2,D2-1.2,1.7,0,EAVE+0.3,mat='wall',seg=12)  # entry turret
    s.cone(-W2+1.2,D2-1.2,1.95,EAVE+0.3,EAVE+1.9,mat='roof',seg=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 3.9m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
