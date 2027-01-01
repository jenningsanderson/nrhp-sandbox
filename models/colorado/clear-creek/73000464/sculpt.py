#!/usr/bin/env python3
"""Sculpt Alpine Hose Company No. 2 (73000464), 507 5th St., Georgetown.
Evidence (text+photos): However, when the bell tower was added it was tied into the back of the first building. The front section is a two story rectangular structure with a false front topped by a plain cornice. On the first story of the facade (north side) there is along window on the left and a door on the right with double fire doors in the center. The second story front is marked by three long windows with individual lintels. The bottom floor was for storage of hose carts and equipment. The bell tower portion of the building was built on in 1880.
MATCH: REJECT merged 1631m2 top candidate (shared with Grace Episcopal); chosen candidate is named "Georgetown Firefighting Museum Alpine Hose No 2" 93m2; chosen GERS 7cb14720-140b-4647-9cba-e1ef1251dedf v3. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 14.1m at 77.7deg, v depth 6.6m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, wood; hose tower with pyramidal cap. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='73000464'; NAME='Alpine Hose Company No. 2'; GERS='7cb14720-140b-4647-9cba-e1ef1251dedf'
ANG=77.7; EAVE=6.8; TOTAL=11.0; W=14.1; D=6.6
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-105.69686142500001,39.705424775)
FOOTPRINTS=[{"gersId":'7cb14720-140b-4647-9cba-e1ef1251dedf',"version":3,"outline":[[-105.6968063, 39.7054809], [-105.6968814, 39.7054934], [-105.6969165, 39.7053687], [-105.6968415, 39.7053561], [-105.6968063, 39.7054809]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000065897379986c5ac0f0b9b8324dda4340348c71b4996c5ac09d45949b4dda4340bde2a9479a6c5ac09f0f858549da4340b83f170d996c5ac05ec4d21b49da434065897379986c5ac0f0b9b8324dda4340',-105.69686142500001,39.705424775)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    s.box(-1.55,1.55,D2-3.1,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.55,1.8,1.8,EAVE+2.6,TOTAL,mat='roof')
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
    s.win(F,0.125,1.05,4.05,5.95,'rect')
    s.win(Bk,0.125,1.0,4.05,5.95,'rect')
    s.win(F,0.375,1.05,4.05,5.95,'rect')
    s.win(Bk,0.375,1.0,4.05,5.95,'rect')
    s.win(F,0.625,1.05,4.05,5.95,'rect')
    s.win(Bk,0.625,1.0,4.05,5.95,'rect')
    s.win(F,0.875,1.05,4.05,5.95,'rect')
    s.win(Bk,0.875,1.0,4.05,5.95,'rect')
    s.win(Lf,0.25,1.0,4.05,5.95,'rect'); s.win(Rt,0.25,1.0,4.05,5.95,'rect')
    s.win(Lf,0.75,1.0,4.05,5.95,'rect'); s.win(Rt,0.75,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
