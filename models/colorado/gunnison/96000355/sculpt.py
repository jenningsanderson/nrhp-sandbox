#!/usr/bin/env python3
"""Sculpt Haxby House (96000355), 101 W. Silver, Marble.
Evidence (text+photos): The Haxby House is a one-and-a-half story, wood frame, simplified Queen Anne residence located on the corner of Silver and First streets in Marble. The front gable roof with its overhanging rake and eaves is covered with a metal roof. The house has a stone foundation, clapboard siding with corner boards, and decorative shingles in the gable ends. The clapboard is painted yellow; the trim is painted brown; and the fishscale and diamond shingles in the gable ends are painted various shades of darker yellow. The house faces south and wooden steps and a wooden platform lead to the offset front entrance that is covered with a gable roof supported by turned posts. Adjacent to the porch is a large window and there are two, tall narrow windows on the upper level.
MATCH: score 33.8 dist 6.2m area 96m2 margin 33.8; chosen GERS 9b78773f-eacf-4ae1-a2a4-0b2653379021 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 10.8m at 1.1deg, v depth 8.9m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, wood; house porch. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='96000355'; NAME='Haxby House'; GERS='9b78773f-eacf-4ae1-a2a4-0b2653379021'
ANG=1.1; EAVE=6.8; TOTAL=9.8; W=10.8; D=8.9
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-107.18839015,39.072835275)
FOOTPRINTS=[{"gersId":'9b78773f-eacf-4ae1-a2a4-0b2653379021',"version":2,"outline":[[-107.1883286, 39.0728763], [-107.1884537, 39.0728744], [-107.1884517, 39.0727943], [-107.1883266, 39.0727961], [-107.1883286, 39.0728763]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000b27966930dcc5ac0a593b60254894340da931ba00fcc5ac09a5bc6f2538943400a18b8970fcc5ac0e8ead85251894340e1fd028b0dcc5ac05f63f26151894340b27966930dcc5ac0a593b60254894340',-107.18839015,39.072835275)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.167,1.05,0.9,2.8,'rect')
    s.win(Bk,0.167,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.833,1.05,0.9,2.8,'rect')
    s.win(Bk,0.833,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    s.win(F,0.167,1.05,4.05,5.95,'rect')
    s.win(Bk,0.167,1.0,4.05,5.95,'rect')
    s.win(F,0.5,1.05,4.05,5.95,'rect')
    s.win(Bk,0.5,1.0,4.05,5.95,'rect')
    s.win(F,0.833,1.05,4.05,5.95,'rect')
    s.win(Bk,0.833,1.0,4.05,5.95,'rect')
    s.win(Lf,0.25,1.0,4.05,5.95,'rect'); s.win(Rt,0.25,1.0,4.05,5.95,'rect')
    s.win(Lf,0.75,1.0,4.05,5.95,'rect'); s.win(Rt,0.75,1.0,4.05,5.95,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-2.95,D2),(2.95,D2),(2.95,D2+1.9),(-2.95,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-2.95,D2),(2.95,D2),(2.95,D2+1.9),(-2.95,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-2.7,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(2.7,D2+1.65,0.45,2.95,0.12)
    s.chimney(3.0,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
