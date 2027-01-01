#!/usr/bin/env python3
"""Sculpt Art Building (96001027), Arkansas Valley Fairgrounds, near jct. of Main St. and US 50, Rocky Ford.
Evidence (text+photos): Now commonly referred to as the Arts and Flower Building, the structure is 300 feet in circumference and contains approximately 2,152 square feet. The building sits on a single row of cement blocks that rest on a concrete footer. The low pitched, concave, hipped roof was originally covered with wood shingles. At an unknown date, brick planters were installed on either side of the entry doors. Newspapers were stored in basement of Gazette Building, and most have since been destroyed when basement flooded.
MATCH: score 18.5 dist 21.5m area 149m2 margin 0.2; chosen GERS 76868435-0fe7-46f5-8c40-fb2df15e2f4b v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 15.8m at 178.7deg, v depth 9.4m, front facade at +v (street side inference where not documented).
Form: 1-story hip roof, wood siding; octagonal plan approximated on footprint, concave hip. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='96001027'; NAME='Art Building'; GERS='76868435-0fe7-46f5-8c40-fb2df15e2f4b'
ANG=178.7; EAVE=3.6; TOTAL=6.4; W=15.8; D=9.4
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood siding'
ANCHOR=(-103.7021577625,38.05542375)
FOOTPRINTS=[{"gersId":'76868435-0fe7-46f5-8c40-fb2df15e2f4b',"version":4,"outline":[[-103.7021974, 38.0554133], [-103.7021982, 38.055385], [-103.7021055, 38.0553833], [-103.7021044, 38.0554191], [-103.7020658, 38.0554184], [-103.702064, 38.0554763], [-103.7022624, 38.05548], [-103.7022644, 38.0554146], [-103.7021974, 38.0554133]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000085155dcdf0ec59c0b8a173c817074340d813b8d0f0ec59c030d80ddb16074340df35e84befec59c04e1fcbcc160743402c184b47efec59c071091bf917074340f7a864a5eeec59c05fcc3bf317074340bbecd79deeec59c0ff19efd819074340784dfeddf1ec59c082caf8f71907434049c961e6f1ec59c0475c5bd31707434085155dcdf0ec59c0b8a173c817074340',-103.7021577625,38.05542375)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,4.3,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.125,1.05,0.9,2.8,'rect')
    s.win(Bk,0.125,1.0,0.9,2.8,'rect')
    s.win(F,0.375,1.5,0.12,2.75,'door')
    s.win(Bk,0.375,1.0,0.9,2.8,'rect')
    s.win(F,0.625,1.5,0.12,2.75,'door')
    s.win(Bk,0.625,1.0,0.9,2.8,'rect')
    s.win(F,0.875,1.05,0.9,2.8,'rect')
    s.win(Bk,0.875,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
