#!/usr/bin/env python3
"""Sculpt Citizens National Bank Building (99000824), 801 Grand Ave., Glenwood Springs.
Evidence (text+photos): Oriented lengthwise on an east to west axis with the main entrance facing to the east and a secondary entrance along the north elevation, the three-story 15,000-square-foot building is prominently located on the southwest corner of Grand Ave. Three stories tall, it is one of the most prominent buildings in downtown Glenwood Springs (all but a few of the downtown commercial buildings are one or two stories in height). However, it also exhibits strong secondary elements of the 20th Century Commercial Style in the form of its size (which is large within the context of its surroundings), flat roof and projecting cornice, Chicago-style windows on the upper floors, and its history of use as an office building. Rising from a heavy concrete foundation, the tan brick walls of the Citizens National Bank Building are laid in stretcher bond coursing, with granite base plates and richly-applied terra cotta and brick ornamentation highlighting the primary north and east elevations. The roof is flat and finished on the east and north elevations with a brick parapet wall. One brick chimney, heavily 
MATCH: score 33.5 dist 6.5m area 522m2 margin 16.4; chosen GERS 25c36608-0c14-4e32-8455-24d07af2871d v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 32.6m at 178.8deg, v depth 15.9m, front facade at +v (street side inference where not documented).
Form: 3-story flat roof, brick/stone; corner bank block, cornice. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='99000824'; NAME='Citizens National Bank Building'; GERS='25c36608-0c14-4e32-8455-24d07af2871d'
ANG=178.8; EAVE=11.3; TOTAL=12.0; W=32.6; D=15.9
WALL=[0.62, 0.5, 0.4, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick/stone'
ANCHOR=(-107.325136,39.546533999999994)
FOOTPRINTS=[{"gersId":'25c36608-0c14-4e32-8455-24d07af2871d',"version":2,"outline":[[-107.3253279, 39.546465], [-107.3249479, 39.546459], [-107.3249441, 39.546603], [-107.3253241, 39.546609], [-107.3253279, 39.546465]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000007dbe1c2cd2d45ac04eb4ab90f2c54340d9d946f2cbd45ac06ccd565ef2c54340cda156e2cbd45ac09f724c16f7c5434071862c1cd2d45ac08159a148f7c543407dbe1c2cd2d45ac04eb4ab90f2c54340',-107.325136,39.546533999999994)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat='roof',cap='roof')  # parapet/flat roof
    # Stage 2: openings/features
    s.win(F,0.056,1.05,0.9,2.8,'rect')
    s.win(Bk,0.056,1.0,0.9,2.8,'rect')
    s.win(F,0.167,1.05,0.9,2.8,'rect')
    s.win(Bk,0.167,1.0,0.9,2.8,'rect')
    s.win(F,0.278,1.05,0.9,2.8,'rect')
    s.win(Bk,0.278,1.0,0.9,2.8,'rect')
    s.win(F,0.389,1.05,0.9,2.8,'rect')
    s.win(Bk,0.389,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.611,1.05,0.9,2.8,'rect')
    s.win(Bk,0.611,1.0,0.9,2.8,'rect')
    s.win(F,0.722,1.05,0.9,2.8,'rect')
    s.win(Bk,0.722,1.0,0.9,2.8,'rect')
    s.win(F,0.833,1.05,0.9,2.8,'rect')
    s.win(Bk,0.833,1.0,0.9,2.8,'rect')
    s.win(F,0.944,1.05,0.9,2.8,'rect')
    s.win(Bk,0.944,1.0,0.9,2.8,'rect')
    s.win(Lf,0.125,1.0,0.9,2.8,'rect'); s.win(Rt,0.125,1.0,0.9,2.8,'rect')
    s.win(Lf,0.375,1.0,0.9,2.8,'rect'); s.win(Rt,0.375,1.0,0.9,2.8,'rect')
    s.win(Lf,0.625,1.0,0.9,2.8,'rect'); s.win(Rt,0.625,1.0,0.9,2.8,'rect')
    s.win(Lf,0.875,1.0,0.9,2.8,'rect'); s.win(Rt,0.875,1.0,0.9,2.8,'rect')
    s.win(F,0.056,1.05,4.5,6.4,'rect')
    s.win(Bk,0.056,1.0,4.5,6.4,'rect')
    s.win(F,0.167,1.05,4.5,6.4,'rect')
    s.win(Bk,0.167,1.0,4.5,6.4,'rect')
    s.win(F,0.278,1.05,4.5,6.4,'rect')
    s.win(Bk,0.278,1.0,4.5,6.4,'rect')
    s.win(F,0.389,1.05,4.5,6.4,'rect')
    s.win(Bk,0.389,1.0,4.5,6.4,'rect')
    s.win(F,0.5,1.05,4.5,6.4,'rect')
    s.win(Bk,0.5,1.0,4.5,6.4,'rect')
    s.win(F,0.611,1.05,4.5,6.4,'rect')
    s.win(Bk,0.611,1.0,4.5,6.4,'rect')
    s.win(F,0.722,1.05,4.5,6.4,'rect')
    s.win(Bk,0.722,1.0,4.5,6.4,'rect')
    s.win(F,0.833,1.05,4.5,6.4,'rect')
    s.win(Bk,0.833,1.0,4.5,6.4,'rect')
    s.win(F,0.944,1.05,4.5,6.4,'rect')
    s.win(Bk,0.944,1.0,4.5,6.4,'rect')
    s.win(Lf,0.125,1.0,4.5,6.4,'rect'); s.win(Rt,0.125,1.0,4.5,6.4,'rect')
    s.win(Lf,0.375,1.0,4.5,6.4,'rect'); s.win(Rt,0.375,1.0,4.5,6.4,'rect')
    s.win(Lf,0.625,1.0,4.5,6.4,'rect'); s.win(Rt,0.625,1.0,4.5,6.4,'rect')
    s.win(Lf,0.875,1.0,4.5,6.4,'rect'); s.win(Rt,0.875,1.0,4.5,6.4,'rect')
    s.win(F,0.056,1.05,8.1,10.0,'rect')
    s.win(Bk,0.056,1.0,8.1,10.0,'rect')
    s.win(F,0.167,1.05,8.1,10.0,'rect')
    s.win(Bk,0.167,1.0,8.1,10.0,'rect')
    s.win(F,0.278,1.05,8.1,10.0,'rect')
    s.win(Bk,0.278,1.0,8.1,10.0,'rect')
    s.win(F,0.389,1.05,8.1,10.0,'rect')
    s.win(Bk,0.389,1.0,8.1,10.0,'rect')
    s.win(F,0.5,1.05,8.1,10.0,'rect')
    s.win(Bk,0.5,1.0,8.1,10.0,'rect')
    s.win(F,0.611,1.05,8.1,10.0,'rect')
    s.win(Bk,0.611,1.0,8.1,10.0,'rect')
    s.win(F,0.722,1.05,8.1,10.0,'rect')
    s.win(Bk,0.722,1.0,8.1,10.0,'rect')
    s.win(F,0.833,1.05,8.1,10.0,'rect')
    s.win(Bk,0.833,1.0,8.1,10.0,'rect')
    s.win(F,0.944,1.05,8.1,10.0,'rect')
    s.win(Bk,0.944,1.0,8.1,10.0,'rect')
    s.win(Lf,0.125,1.0,8.1,10.0,'rect'); s.win(Rt,0.125,1.0,8.1,10.0,'rect')
    s.win(Lf,0.375,1.0,8.1,10.0,'rect'); s.win(Rt,0.375,1.0,8.1,10.0,'rect')
    s.win(Lf,0.625,1.0,8.1,10.0,'rect'); s.win(Rt,0.625,1.0,8.1,10.0,'rect')
    s.win(Lf,0.875,1.0,8.1,10.0,'rect'); s.win(Rt,0.875,1.0,8.1,10.0,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.95,4.2,mat='trim',off=0.05)  # stringcourse
    s.chimney(9.1,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.3m/total 12.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
