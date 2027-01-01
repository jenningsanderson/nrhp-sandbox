#!/usr/bin/env python3
"""Sculpt Lincoln School (78000874), 300 block W. 3rd St., La Junta.
Evidence (text+photos): CITY, TOWN La Junta Colorado DESCRIPTION CONDITION —EXCELLENT _DETER10RATED X_GOOD _RUINS _FAIR _UNEXPOSED CHECK ONE CHECK ONE _UNALTERED KALTERED XORIGINALSITE MOVED DATF DESCRIBETHE PRESENT AND ORIGINAL (IF KNOWN) PHYSICAL APPEARANCE Exterior: Lincoln School fronts about 120 feet on Third Street. A flat-roofed, one-story section juts out to the front on the west. The main area is two stories with a gable roof. To the east is a one-story section with gable roof. Eight rectangular windows march across the west facade. A single flush brick grill decorates the projecting west section.
MATCH: score 90.0 dist 0.0m area 737m2 margin 85.2; chosen GERS 99b5e7a2-d5ff-4fff-ac04-47e2a05885ba v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 34.7m at 179.5deg, v depth 21.2m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, brick; arcade entry, balcony. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='78000874'; NAME='Lincoln School'; GERS='99b5e7a2-d5ff-4fff-ac04-47e2a05885ba'
ANG=179.5; EAVE=6.8; TOTAL=14.0; W=34.7; D=21.2
WALL=[0.66, 0.42, 0.36, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.54797586666666,37.986145549999996)
FOOTPRINTS=[{"gersId":'99b5e7a2-d5ff-4fff-ac04-47e2a05885ba',"version":4,"outline":[[-103.5480603, 37.9861103], [-103.5477144, 37.9861076], [-103.5477124, 37.9862683], [-103.5481522, 37.9862716], [-103.5481549, 37.9860581], [-103.548061, 37.9860574], [-103.5480603, 37.9861103]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000001a2f826b13e359c0d75fc0dc38fe424017e3b2c00de359c0242b1ac638fe424046674fb80de359c06fca260a3efe4240c00ef7ec14e359c09f7cd5253efe424019294af814e359c05bbadd2637fe4240a3cd716e13e359c0497dfe2037fe42401a2f826b13e359c0d75fc0dc38fe4240',-103.54797586666666,37.986145549999996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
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
    s.win(Lf,0.083,1.0,0.9,2.8,'arch'); s.win(Rt,0.083,1.0,0.9,2.8,'arch')
    s.win(Lf,0.25,1.0,0.9,2.8,'arch'); s.win(Rt,0.25,1.0,0.9,2.8,'arch')
    s.win(Lf,0.417,1.0,0.9,2.8,'arch'); s.win(Rt,0.417,1.0,0.9,2.8,'arch')
    s.win(Lf,0.583,1.0,0.9,2.8,'arch'); s.win(Rt,0.583,1.0,0.9,2.8,'arch')
    s.win(Lf,0.75,1.0,0.9,2.8,'arch'); s.win(Rt,0.75,1.0,0.9,2.8,'arch')
    s.win(Lf,0.917,1.0,0.9,2.8,'arch'); s.win(Rt,0.917,1.0,0.9,2.8,'arch')
    s.win(F,0.056,1.05,4.05,5.95,'arch')
    s.win(Bk,0.056,1.0,4.05,5.95,'arch')
    s.win(F,0.167,1.05,4.05,5.95,'arch')
    s.win(Bk,0.167,1.0,4.05,5.95,'arch')
    s.win(F,0.278,1.05,4.05,5.95,'arch')
    s.win(Bk,0.278,1.0,4.05,5.95,'arch')
    s.win(F,0.389,1.05,4.05,5.95,'arch')
    s.win(Bk,0.389,1.0,4.05,5.95,'arch')
    s.win(F,0.5,1.05,4.05,5.95,'arch')
    s.win(Bk,0.5,1.0,4.05,5.95,'arch')
    s.win(F,0.611,1.05,4.05,5.95,'arch')
    s.win(Bk,0.611,1.0,4.05,5.95,'arch')
    s.win(F,0.722,1.05,4.05,5.95,'arch')
    s.win(Bk,0.722,1.0,4.05,5.95,'arch')
    s.win(F,0.833,1.05,4.05,5.95,'arch')
    s.win(Bk,0.833,1.0,4.05,5.95,'arch')
    s.win(F,0.944,1.05,4.05,5.95,'arch')
    s.win(Bk,0.944,1.0,4.05,5.95,'arch')
    s.win(Lf,0.083,1.0,4.05,5.95,'arch'); s.win(Rt,0.083,1.0,4.05,5.95,'arch')
    s.win(Lf,0.25,1.0,4.05,5.95,'arch'); s.win(Rt,0.25,1.0,4.05,5.95,'arch')
    s.win(Lf,0.417,1.0,4.05,5.95,'arch'); s.win(Rt,0.417,1.0,4.05,5.95,'arch')
    s.win(Lf,0.583,1.0,4.05,5.95,'arch'); s.win(Rt,0.583,1.0,4.05,5.95,'arch')
    s.win(Lf,0.75,1.0,4.05,5.95,'arch'); s.win(Rt,0.75,1.0,4.05,5.95,'arch')
    s.win(Lf,0.917,1.0,4.05,5.95,'arch'); s.win(Rt,0.917,1.0,4.05,5.95,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-9.55,D2),(9.55,D2),(9.55,D2+1.9),(-9.55,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-9.55,D2),(9.55,D2),(9.55,D2+1.9),(-9.55,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-9.3,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(9.3,D2+1.65,0.45,2.95,0.12)
    s.chimney(9.7,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 14.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
