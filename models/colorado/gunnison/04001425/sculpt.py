#!/usr/bin/env python3
"""Sculpt Vienna Bakery--Johnson Restaurant (04001425), 122-124 N. Main St., Gunnison.
Evidence (text+photos): The Vienna Bakery is a two-story rectangular, late nineteenth century false front commercial building with a bracketed cornice. The entrance is slightly inset with a paneled and glazed door consisting of two arched vertical lights. Across the top of the false front is a flat wood cornice, with six sculpted brackets, added to the building in the early twentieth century. The small section of the wall that is visible near the front of the building is covered with stucco. However, the wall of the adjacent building is not as tall as the Bakery building and near the roof several feet of original board and batten siding is visible. This single-story addition has brick walls and a metal-clad shed roof.
MATCH: score 90.0 dist 0.0m area 144m2 margin 52.9; chosen GERS 02514f37-74f6-4c28-9def-6a0e40e61dbe v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 9.2m at 89.7deg, v depth 15.7m, front facade at +v (street side inference where not documented).
Form: 2-story flat roof, brick; false front, porch awning on posts. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='04001425'; NAME='Vienna Bakery--Johnson Restaurant'; GERS='02514f37-74f6-4c28-9def-6a0e40e61dbe'
ANG=89.7; EAVE=6.8; TOTAL=7.5; W=9.2; D=15.7
WALL=[0.45, 0.26, 0.2, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-106.926664125,38.54487565)
FOOTPRINTS=[{"gersId":'02514f37-74f6-4c28-9def-6a0e40e61dbe',"version":1,"outline":[[-106.926573, 38.5449167], [-106.9267542, 38.5449165], [-106.9267557, 38.5448362], [-106.9265736, 38.5448332], [-106.926573, 38.5449167]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000d316d7f84cbb5ac0aac596d4bf454340901bd9f04fbb5ac08046e9d2bf4543406cb823f74fbb5ac0a5564e31bd45434091555bfb4cbb5ac034e32318bd454340d316d7f84cbb5ac0aac596d4bf454340',-106.926664125,38.54487565)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat='roof',cap='roof')  # parapet/flat roof
    # Stage 2: openings/features
    s.win(F,0.25,1.5,0.12,2.75,'door')
    s.win(Bk,0.25,1.0,0.9,2.8,'arch')
    s.win(F,0.75,1.5,0.12,2.75,'door')
    s.win(Bk,0.75,1.0,0.9,2.8,'arch')
    s.win(Lf,0.125,1.0,0.9,2.8,'arch'); s.win(Rt,0.125,1.0,0.9,2.8,'arch')
    s.win(Lf,0.375,1.0,0.9,2.8,'arch'); s.win(Rt,0.375,1.0,0.9,2.8,'arch')
    s.win(Lf,0.625,1.0,0.9,2.8,'arch'); s.win(Rt,0.625,1.0,0.9,2.8,'arch')
    s.win(Lf,0.875,1.0,0.9,2.8,'arch'); s.win(Rt,0.875,1.0,0.9,2.8,'arch')
    s.win(F,0.25,1.05,4.05,5.95,'arch')
    s.win(Bk,0.25,1.0,4.05,5.95,'arch')
    s.win(F,0.75,1.05,4.05,5.95,'arch')
    s.win(Bk,0.75,1.0,4.05,5.95,'arch')
    s.win(Lf,0.125,1.0,4.05,5.95,'arch'); s.win(Rt,0.125,1.0,4.05,5.95,'arch')
    s.win(Lf,0.375,1.0,4.05,5.95,'arch'); s.win(Rt,0.375,1.0,4.05,5.95,'arch')
    s.win(Lf,0.625,1.0,4.05,5.95,'arch'); s.win(Rt,0.625,1.0,4.05,5.95,'arch')
    s.win(Lf,0.875,1.0,4.05,5.95,'arch'); s.win(Rt,0.875,1.0,4.05,5.95,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-2.55,D2),(2.55,D2),(2.55,D2+1.9),(-2.55,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-2.55,D2),(2.55,D2),(2.55,D2+1.9),(-2.55,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-2.3,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(2.3,D2+1.65,0.45,2.95,0.12)
    s.chimney(2.6,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 7.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
