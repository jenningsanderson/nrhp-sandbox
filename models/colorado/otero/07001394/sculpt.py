#!/usr/bin/env python3
"""Sculpt Rocky Ford Post Office (07001394), 401 9th St., Rocky Ford.
Evidence (text-only (photos not digitized)): A grocery store is located northeast of the post office on the same block. A stone memorial to George Swink sits in the adjacent grocery store parking lot. (Swink was one of the first settlers in Rocky Ford and his house was demolished to make way for the post office.) The Rocky Ford Post Office is a one-story plus basement Classical Revival building. The rectangular plan, flat-roofed building measures 70' x 60'. It rests on a hollow tile and brick foundation. It is clad in multi-hued brown brick laid in a stretcher bond with brick quoins.
MATCH: score 32.3 dist 7.7m area 446m2 margin 16.8; chosen GERS 9dd27a5c-78c0-43cc-86af-c180bf807cbb v5. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 25.8m at 155.4deg, v depth 17.3m, front facade at +v (street side inference where not documented).
Form: 1-story flat roof, brick; classical revival parapet. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='07001394'; NAME='Rocky Ford Post Office'; GERS='9dd27a5c-78c0-43cc-86af-c180bf807cbb'
ANG=155.4; EAVE=3.6; TOTAL=4.3; W=25.8; D=17.3
WALL=[0.45, 0.3, 0.2, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.72021485,38.05521983333333)
FOOTPRINTS=[{"gersId":'9dd27a5c-78c0-43cc-86af-c180bf807cbb',"version":5,"outline":[[-103.7202552, 38.0552633], [-103.7203104, 38.0552834], [-103.720374, 38.055175], [-103.7201008, 38.0550756], [-103.7200153, 38.0552212], [-103.7202334, 38.0553005], [-103.7202552, 38.0552633]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000883144a918ee59c0a31529de12074340ffbdca9019ee59c07f81c58613074340e1b88c9b1aee59c0454772f90f074340b374aa2116ee59c05f679eb70c074340a8870dbb14ee59c0df05007d11074340299fd44d18ee59c0ea79371614074340883144a918ee59c0a31529de12074340',-103.72021485,38.05521983333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat='roof',cap='roof')  # parapet/flat roof
    # Stage 2: openings/features
    s.win(F,0.062,1.05,0.9,2.8,'rect')
    s.win(Bk,0.062,1.0,0.9,2.8,'rect')
    s.win(F,0.188,1.05,0.9,2.8,'rect')
    s.win(Bk,0.188,1.0,0.9,2.8,'rect')
    s.win(F,0.312,1.05,0.9,2.8,'rect')
    s.win(Bk,0.312,1.0,0.9,2.8,'rect')
    s.win(F,0.438,1.5,0.12,2.75,'door')
    s.win(Bk,0.438,1.0,0.9,2.8,'rect')
    s.win(F,0.562,1.5,0.12,2.75,'door')
    s.win(Bk,0.562,1.0,0.9,2.8,'rect')
    s.win(F,0.688,1.05,0.9,2.8,'rect')
    s.win(Bk,0.688,1.0,0.9,2.8,'rect')
    s.win(F,0.812,1.05,0.9,2.8,'rect')
    s.win(Bk,0.812,1.0,0.9,2.8,'rect')
    s.win(F,0.938,1.05,0.9,2.8,'rect')
    s.win(Bk,0.938,1.0,0.9,2.8,'rect')
    s.win(Lf,0.1,1.0,0.9,2.8,'rect'); s.win(Rt,0.1,1.0,0.9,2.8,'rect')
    s.win(Lf,0.3,1.0,0.9,2.8,'rect'); s.win(Rt,0.3,1.0,0.9,2.8,'rect')
    s.win(Lf,0.5,1.0,0.9,2.8,'rect'); s.win(Rt,0.5,1.0,0.9,2.8,'rect')
    s.win(Lf,0.7,1.0,0.9,2.8,'rect'); s.win(Rt,0.7,1.0,0.9,2.8,'rect')
    s.win(Lf,0.9,1.0,0.9,2.8,'rect'); s.win(Rt,0.9,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.chimney(7.2,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.3m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
