#!/usr/bin/env python3
"""Sculpt Sumers Lodge (97000593), 1200 Mountain Dr., Glenwood Springs.
Evidence (text+photos): Begun in 1935, and completed in 1937, the residence reflects the vision of the Log Cabin Architect, Chilson Aldrich. Designed by Aldrich, in conjunction with his association with Page & Hill Company, manufacturer of log homes, Sumers Lodge conforms to the ideals set forth in Aldrich's 1928 book, The Real Log Cabin. The rear-facing L plan includes a finished basement and approximately 7,000 to 8,000 square feet of living area. The low pitched roof, with deep, open eaves is cross-gabled. The main ridge log, running east and west, is part of a system of common purlins supported by an interior W truss system. This truss system is visible in the lodge's open, two-story great room.
MATCH: score 54.6 dist 10.4m area 474m2 margin 54.6; chosen GERS 0d19206c-d069-4917-b77b-a4cf68016636 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 21.4m at 114.9deg, v depth 22.1m, front facade at +v (street side inference where not documented).
Form: 2-story hip roof, wood/stone; long lodge, porch. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='97000593'; NAME='Sumers Lodge'; GERS='0d19206c-d069-4917-b77b-a4cf68016636'
ANG=114.9; EAVE=6.8; TOTAL=13.2; W=21.4; D=22.1
WALL=[0.7, 0.62, 0.5, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood/stone'
ANCHOR=(-107.31499668333333,39.51338335)
FOOTPRINTS=[{"gersId":'0d19206c-d069-4917-b77b-a4cf68016636',"version":2,"outline":[[-107.3149961, 39.5134], [-107.3151413, 39.5133482], [-107.3150699, 39.5132289], [-107.3148055, 39.5133233], [-107.3149241, 39.5135211], [-107.3150432, 39.5134786], [-107.3149961, 39.5134]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000700000086f766e528d45ac019e25817b7c143409c476a462bd45ac0f13ad164b5c143400e1df11a2ad45ac0586e0e7cb1c1434076c6f7c525d45ac02de3f093b4c14340398e69b727d45ac02927350fbbc14340f134f4aa29d45ac01219b1aab9c1434086f766e528d45ac019e25817b7c14340',-107.31499668333333,39.51338335)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,9.8,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.083,1.05,0.9,2.8,'rect')
    s.win(Bk,0.083,1.0,0.9,2.8,'rect')
    s.win(F,0.25,1.05,0.9,2.8,'rect')
    s.win(Bk,0.25,1.0,0.9,2.8,'rect')
    s.win(F,0.417,1.5,0.12,2.75,'door')
    s.win(Bk,0.417,1.0,0.9,2.8,'rect')
    s.win(F,0.583,1.5,0.12,2.75,'door')
    s.win(Bk,0.583,1.0,0.9,2.8,'rect')
    s.win(F,0.75,1.05,0.9,2.8,'rect')
    s.win(Bk,0.75,1.0,0.9,2.8,'rect')
    s.win(F,0.917,1.05,0.9,2.8,'rect')
    s.win(Bk,0.917,1.0,0.9,2.8,'rect')
    s.win(Lf,0.083,1.0,0.9,2.8,'rect'); s.win(Rt,0.083,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.417,1.0,0.9,2.8,'rect'); s.win(Rt,0.417,1.0,0.9,2.8,'rect')
    s.win(Lf,0.583,1.0,0.9,2.8,'rect'); s.win(Rt,0.583,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    s.win(Lf,0.917,1.0,0.9,2.8,'rect'); s.win(Rt,0.917,1.0,0.9,2.8,'rect')
    s.win(F,0.083,1.05,4.05,5.95,'rect')
    s.win(Bk,0.083,1.0,4.05,5.95,'rect')
    s.win(F,0.25,1.05,4.05,5.95,'rect')
    s.win(Bk,0.25,1.0,4.05,5.95,'rect')
    s.win(F,0.417,1.05,4.05,5.95,'rect')
    s.win(Bk,0.417,1.0,4.05,5.95,'rect')
    s.win(F,0.583,1.05,4.05,5.95,'rect')
    s.win(Bk,0.583,1.0,4.05,5.95,'rect')
    s.win(F,0.75,1.05,4.05,5.95,'rect')
    s.win(Bk,0.75,1.0,4.05,5.95,'rect')
    s.win(F,0.917,1.05,4.05,5.95,'rect')
    s.win(Bk,0.917,1.0,4.05,5.95,'rect')
    s.win(Lf,0.083,1.0,4.05,5.95,'rect'); s.win(Rt,0.083,1.0,4.05,5.95,'rect')
    s.win(Lf,0.25,1.0,4.05,5.95,'rect'); s.win(Rt,0.25,1.0,4.05,5.95,'rect')
    s.win(Lf,0.417,1.0,4.05,5.95,'rect'); s.win(Rt,0.417,1.0,4.05,5.95,'rect')
    s.win(Lf,0.583,1.0,4.05,5.95,'rect'); s.win(Rt,0.583,1.0,4.05,5.95,'rect')
    s.win(Lf,0.75,1.0,4.05,5.95,'rect'); s.win(Rt,0.75,1.0,4.05,5.95,'rect')
    s.win(Lf,0.917,1.0,4.05,5.95,'rect'); s.win(Rt,0.917,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-5.9,D2),(5.9,D2),(5.9,D2+1.9),(-5.9,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-5.9,D2),(5.9,D2),(5.9,D2+1.9),(-5.9,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-5.65,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(5.65,D2+1.65,0.45,2.95,0.12)
    s.chimney(6.0,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 13.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
