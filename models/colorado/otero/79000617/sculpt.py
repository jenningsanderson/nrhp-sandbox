#!/usr/bin/env python3
"""Sculpt Hart, Wilson A., House (79000617), 802 Raton Ave., La Junta.
Evidence (text+photos): Hart House is a single detached structure with two stories. The building materials are stone, brick, and wood, used to provide support, sheathing, and decoration. The house plan is a hipped roof center with wings extending in four directions. The north, south, and east wings end in gables, while the west wing has a low, hipped roof. Each gable has a return with plain projecting verges and pierced-board friezes. The stone, brick, and wood are used in an interesting combination.
MATCH: score 37.0 dist 3.0m area 176m2 margin 3.9; chosen GERS 4fecde55-d13d-4d5f-b36b-63346d1c42e3 v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 17.8m at 0.4deg, v depth 9.8m, front facade at +v (street side inference where not documented).
Form: 2-story hip roof, brick/shingle; cross gables, porch mansard. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='79000617'; NAME='Hart, Wilson A., House'; GERS='4fecde55-d13d-4d5f-b36b-63346d1c42e3'
ANG=0.4; EAVE=6.8; TOTAL=9.7; W=17.8; D=9.8
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/shingle'
ANCHOR=(-103.542045225,37.98075245)
FOOTPRINTS=[{"gersId":'4fecde55-d13d-4d5f-b36b-63346d1c42e3',"version":4,"outline":[[-103.541944, 37.9807973], [-103.5421472, 37.9807963], [-103.5421464, 37.9807076], [-103.5419433, 37.9807086], [-103.541944, 37.9807973]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000dc10e335afe259c0a7c013c48afd42408d672b8ab2e259c0d744b0bb8afd42403969d086b2e259c026789ed387fd42405372f332afe259c0f6f301dc87fd4240dc10e335afe259c0a7c013c48afd4240',-103.542045225,37.98075245)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,4.5,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.1,1.05,0.9,2.8,'arch')
    s.win(Bk,0.1,1.0,0.9,2.8,'arch')
    s.win(F,0.3,1.05,0.9,2.8,'arch')
    s.win(Bk,0.3,1.0,0.9,2.8,'arch')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'arch')
    s.win(F,0.7,1.05,0.9,2.8,'arch')
    s.win(Bk,0.7,1.0,0.9,2.8,'arch')
    s.win(F,0.9,1.05,0.9,2.8,'arch')
    s.win(Bk,0.9,1.0,0.9,2.8,'arch')
    s.win(Lf,0.167,1.0,0.9,2.8,'arch'); s.win(Rt,0.167,1.0,0.9,2.8,'arch')
    s.win(Lf,0.5,1.0,0.9,2.8,'arch'); s.win(Rt,0.5,1.0,0.9,2.8,'arch')
    s.win(Lf,0.833,1.0,0.9,2.8,'arch'); s.win(Rt,0.833,1.0,0.9,2.8,'arch')
    s.win(F,0.1,1.05,4.05,5.95,'arch')
    s.win(Bk,0.1,1.0,4.05,5.95,'arch')
    s.win(F,0.3,1.05,4.05,5.95,'arch')
    s.win(Bk,0.3,1.0,4.05,5.95,'arch')
    s.win(F,0.5,1.05,4.05,5.95,'arch')
    s.win(Bk,0.5,1.0,4.05,5.95,'arch')
    s.win(F,0.7,1.05,4.05,5.95,'arch')
    s.win(Bk,0.7,1.0,4.05,5.95,'arch')
    s.win(F,0.9,1.05,4.05,5.95,'arch')
    s.win(Bk,0.9,1.0,4.05,5.95,'arch')
    s.win(Lf,0.167,1.0,4.05,5.95,'arch'); s.win(Rt,0.167,1.0,4.05,5.95,'arch')
    s.win(Lf,0.5,1.0,4.05,5.95,'arch'); s.win(Rt,0.5,1.0,4.05,5.95,'arch')
    s.win(Lf,0.833,1.0,4.05,5.95,'arch'); s.win(Rt,0.833,1.0,4.05,5.95,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-4.9,D2),(4.9,D2),(4.9,D2+1.9),(-4.9,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-4.9,D2),(4.9,D2),(4.9,D2+1.9),(-4.9,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-4.65,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(4.65,D2+1.65,0.45,2.95,0.12)
    s.chimney(5.0,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.7m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
