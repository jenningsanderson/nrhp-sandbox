#!/usr/bin/env python3
"""Sculpt US Post Office--Florence Main (86000174), 121 N. Pikes Peak St., Florence.
Evidence (text+photos): The original site survey (11-23-35) indicates that there were a single-story frame house and a brick commercial building on the subject property. The single-story structure is constructed of hollow tile faced with tan brick. It has a concrete front entrance and concrete foundation. The windows are rectangular, recessed, and NA OMB No. The fluted concrete facing surrounding the front door and two adjacent windows is of note. There is also a cast rectangular panel with a zigzag modern design over the front door.
MATCH: score 33.4 dist 6.6m area 396m2 margin 30.3; chosen GERS 6826efcc-b5e9-4d5c-b8eb-3cd043881739 v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 23.1m at 170.2deg, v depth 17.1m, front facade at +v (street side inference where not documented).
Form: 1-story flat roof, brick; post office parapet. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='86000174'; NAME='US Post Office--Florence Main'; GERS='6826efcc-b5e9-4d5c-b8eb-3cd043881739'
ANG=170.2; EAVE=3.6; TOTAL=4.3; W=23.1; D=17.1
WALL=[0.78, 0.68, 0.54, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-105.11791943333333,38.39078283333333)
FOOTPRINTS=[{"gersId":'6826efcc-b5e9-4d5c-b8eb-3cd043881739',"version":4,"outline":[[-105.1180913, 38.3907093], [-105.1178023, 38.3906699], [-105.1177648, 38.3908393], [-105.1178897, 38.3908563], [-105.1179022, 38.3907999], [-105.1180663, 38.3908223], [-105.1180913, 38.3907093]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000004cdccfce8e475ac01cdf28c3023243403079a8128a475ac00b04a67801324340ae275f7589475ac0ebbead050732434042823d818b475ac0c1f74894073243401848abb58b475ac0d9e32abb053243409f50f4658e475ac015861277063243404cdccfce8e475ac01cdf28c302324340',-105.11791943333333,38.39078283333333)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat='roof',cap='roof')  # parapet/flat roof
    # Stage 2: openings/features
    s.win(F,0.071,1.05,0.9,2.8,'rect')
    s.win(Bk,0.071,1.0,0.9,2.8,'rect')
    s.win(F,0.214,1.05,0.9,2.8,'rect')
    s.win(Bk,0.214,1.0,0.9,2.8,'rect')
    s.win(F,0.357,1.05,0.9,2.8,'rect')
    s.win(Bk,0.357,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.643,1.05,0.9,2.8,'rect')
    s.win(Bk,0.643,1.0,0.9,2.8,'rect')
    s.win(F,0.786,1.05,0.9,2.8,'rect')
    s.win(Bk,0.786,1.0,0.9,2.8,'rect')
    s.win(F,0.929,1.05,0.9,2.8,'rect')
    s.win(Bk,0.929,1.0,0.9,2.8,'rect')
    s.win(Lf,0.1,1.0,0.9,2.8,'rect'); s.win(Rt,0.1,1.0,0.9,2.8,'rect')
    s.win(Lf,0.3,1.0,0.9,2.8,'rect'); s.win(Rt,0.3,1.0,0.9,2.8,'rect')
    s.win(Lf,0.5,1.0,0.9,2.8,'rect'); s.win(Rt,0.5,1.0,0.9,2.8,'rect')
    s.win(Lf,0.7,1.0,0.9,2.8,'rect'); s.win(Rt,0.7,1.0,0.9,2.8,'rect')
    s.win(Lf,0.9,1.0,0.9,2.8,'rect'); s.win(Rt,0.9,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.3m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
