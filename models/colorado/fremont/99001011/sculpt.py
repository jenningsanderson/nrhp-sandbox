#!/usr/bin/env python3
"""Sculpt Canon City State Armory (99001011), 110 Main St., Canon City.
Evidence (text+photos): The rectangular plan, two-story brick building shows influences of the Mediterranean style with roundarched windows and corbelling. Towers with tan stuccoed walls anchor each front corner of the building. The variegated brick ranges in color from blond to dark red. The walls are a running bond; rowlock bricks form archivolts, lugsills and stringcoursing; a soldier course creates the labels above the first story windows. The building has a full basement and a reinforced concrete foundation. The combination flat and bowstring truss roof is covered with rolled asphalt and a brick chimney extends up from the southeastern corner of the building.
MATCH: score 51.1 dist 6.0m area 584m2 margin 35.6; chosen GERS 5f8d8581-403b-4e85-8c56-6ff8fc48e622 v3. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 39.2m at 120.9deg, v depth 14.9m, front facade at +v (street side inference where not documented).
Form: 2-story flat roof, brick; armory parapet towers. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='99001011'; NAME='Canon City State Armory'; GERS='5f8d8581-403b-4e85-8c56-6ff8fc48e622'
ANG=120.9; EAVE=7.7; TOTAL=11.9; W=39.2; D=14.9
WALL=[0.62, 0.5, 0.4, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-105.24547984,38.43795548)
FOOTPRINTS=[{"gersId":'5f8d8581-403b-4e85-8c56-6ff8fc48e622',"version":3,"outline":[[-105.2454862, 38.4381209], [-105.2456325, 38.4380525], [-105.2456216, 38.4380382], [-105.2454026, 38.4377479], [-105.2452563, 38.4378179], [-105.2454862, 38.4381209]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000a327c00bb64f5ac0d8987c58143843406c956071b84f5ac02cb7b41a123843403dcca843b84f5ac009b3bfa2113843409e561badb44f5ac04332891f08384340d4e87a47b24f5ac03c0dbd6a0a384340a327c00bb64f5ac0d8987c5814384340',-105.24547984,38.43795548)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat='roof',cap='roof')  # parapet/flat roof
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.056,1.05,0.9,2.8,'arch')
    s.win(Bk,0.056,1.0,0.9,2.8,'arch')
    s.win(F,0.167,1.05,0.9,2.8,'arch')
    s.win(Bk,0.167,1.0,0.9,2.8,'arch')
    s.win(F,0.278,1.05,0.9,2.8,'arch')
    s.win(Bk,0.278,1.0,0.9,2.8,'arch')
    s.win(F,0.389,1.05,0.9,2.8,'arch')
    s.win(Bk,0.389,1.0,0.9,2.8,'arch')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'arch')
    s.win(F,0.611,1.05,0.9,2.8,'arch')
    s.win(Bk,0.611,1.0,0.9,2.8,'arch')
    s.win(F,0.722,1.05,0.9,2.8,'arch')
    s.win(Bk,0.722,1.0,0.9,2.8,'arch')
    s.win(F,0.833,1.05,0.9,2.8,'arch')
    s.win(Bk,0.833,1.0,0.9,2.8,'arch')
    s.win(F,0.944,1.05,0.9,2.8,'arch')
    s.win(Bk,0.944,1.0,0.9,2.8,'arch')
    s.win(Lf,0.125,1.0,0.9,2.8,'arch'); s.win(Rt,0.125,1.0,0.9,2.8,'arch')
    s.win(Lf,0.375,1.0,0.9,2.8,'arch'); s.win(Rt,0.375,1.0,0.9,2.8,'arch')
    s.win(Lf,0.625,1.0,0.9,2.8,'arch'); s.win(Rt,0.625,1.0,0.9,2.8,'arch')
    s.win(Lf,0.875,1.0,0.9,2.8,'arch'); s.win(Rt,0.875,1.0,0.9,2.8,'arch')
    s.win(F,0.056,1.05,4.5,6.4,'arch')
    s.win(Bk,0.056,1.0,4.5,6.4,'arch')
    s.win(F,0.167,1.05,4.5,6.4,'arch')
    s.win(Bk,0.167,1.0,4.5,6.4,'arch')
    s.win(F,0.278,1.05,4.5,6.4,'arch')
    s.win(Bk,0.278,1.0,4.5,6.4,'arch')
    s.win(F,0.389,1.05,4.5,6.4,'arch')
    s.win(Bk,0.389,1.0,4.5,6.4,'arch')
    s.win(F,0.5,1.05,4.5,6.4,'arch')
    s.win(Bk,0.5,1.0,4.5,6.4,'arch')
    s.win(F,0.611,1.05,4.5,6.4,'arch')
    s.win(Bk,0.611,1.0,4.5,6.4,'arch')
    s.win(F,0.722,1.05,4.5,6.4,'arch')
    s.win(Bk,0.722,1.0,4.5,6.4,'arch')
    s.win(F,0.833,1.05,4.5,6.4,'arch')
    s.win(Bk,0.833,1.0,4.5,6.4,'arch')
    s.win(F,0.944,1.05,4.5,6.4,'arch')
    s.win(Bk,0.944,1.0,4.5,6.4,'arch')
    s.win(Lf,0.125,1.0,4.5,6.4,'arch'); s.win(Rt,0.125,1.0,4.5,6.4,'arch')
    s.win(Lf,0.375,1.0,4.5,6.4,'arch'); s.win(Rt,0.375,1.0,4.5,6.4,'arch')
    s.win(Lf,0.625,1.0,4.5,6.4,'arch'); s.win(Rt,0.625,1.0,4.5,6.4,'arch')
    s.win(Lf,0.875,1.0,4.5,6.4,'arch'); s.win(Rt,0.875,1.0,4.5,6.4,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.95,4.2,mat='trim',off=0.05)  # stringcourse
    s.chimney(11.0,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.7m/total 11.9m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
