#!/usr/bin/env python3
"""Sculpt Mint Saloon (92001845), 13 E. Park Ave. (US 40), Empire.
Evidence (text+photos): The building is one story faced with clapboard on the front and rear and stamped metal on the east side. It has a rectangular plan, flat roof and false front on the south facade. The building measures approximately 17 by 48 feet on a 36 by 120 foot lot. It is similar in design to the two story, false front, clapboard buildings on either side. large rectangular transom above and a narrow display window set in the recess at an angle between the large display window and the doors. The east side of the building is covered by tin stamped with a brick design.
MATCH: score 38.3 dist 1.7m area 151m2 margin 4.7; chosen GERS 803ff656-3d68-4e34-b97e-7b63fdd16149 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 13.4m at 75.4deg, v depth 11.2m, front facade at +v (street side inference where not documented).
Form: 1-story flat roof, wood; false front saloon, porch. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='92001845'; NAME='Mint Saloon'; GERS='803ff656-3d68-4e34-b97e-7b63fdd16149'
ANG=75.4; EAVE=3.6; TOTAL=4.3; W=13.4; D=11.2
WALL=[0.7, 0.6, 0.48, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-105.68260186666667,39.76115483333333)
FOOTPRINTS=[{"gersId":'803ff656-3d68-4e34-b97e-7b63fdd16149',"version":2,"outline":[[-105.6826999, 39.7611029], [-105.6825418, 39.7610714], [-105.6825233, 39.761126], [-105.6826133, 39.7611439], [-105.6825824, 39.7612356], [-105.6826505, 39.7612492], [-105.6826999, 39.7611029]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000e1deeb5ab16b5ac00432e0d16be14340ca49cdc3ae6b5ac0e175a2c96ae1434083103576ae6b5ac05111a7936ce1434023d4b1efaf6b5ac06306cf296de14340d034176eaf6b5ac085460b2b70e143404606b98bb06b5ac0970d219d70e14340e1deeb5ab16b5ac00432e0d16be14340',-105.68260186666667,39.76115483333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat='roof',cap='roof')  # parapet/flat roof
    # Stage 2: openings/features
    s.win(F,0.125,1.05,0.9,2.8,'rect')
    s.win(Bk,0.125,1.0,0.9,2.8,'rect')
    s.win(F,0.375,1.5,0.12,2.75,'door')
    s.win(Bk,0.375,1.0,0.9,2.8,'rect')
    s.win(F,0.625,1.5,0.12,2.75,'door')
    s.win(Bk,0.625,1.0,0.9,2.8,'rect')
    s.win(F,0.875,1.05,0.9,2.8,'rect')
    s.win(Bk,0.875,1.0,0.9,2.8,'rect')
    s.win(Lf,0.167,1.0,0.9,2.8,'rect'); s.win(Rt,0.167,1.0,0.9,2.8,'rect')
    s.win(Lf,0.5,1.0,0.9,2.8,'rect'); s.win(Rt,0.5,1.0,0.9,2.8,'rect')
    s.win(Lf,0.833,1.0,0.9,2.8,'rect'); s.win(Rt,0.833,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-3.7,D2),(3.7,D2),(3.7,D2+1.9),(-3.7,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-3.7,D2),(3.7,D2),(3.7,D2+1.9),(-3.7,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-3.45,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(3.45,D2+1.65,0.45,2.95,0.12)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.3m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
