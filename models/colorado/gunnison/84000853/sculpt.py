#!/usr/bin/env python3
"""Sculpt Fisher-Zugelder House and Smith Cottage (84000853), 601 N. Wisconsin St., Gunnison.
Evidence (text+photos): This massiveness is tempered by intricate stone carvings and wood embellishments. Originally on the site's north-west corner there stood a barn which was razed circa 1958.1 The most complex structure on the property is the Fisher-Zugelder House; it is a two story, gabled, sandstone, residential building. The house is comprised of two distinct parts, as if separate simple gabled structures were consolidated; there is, in fact, a common stone wall between the two sections. The main, two story portion is on an east/west axis and measures 23' X 25'; the less dominant, single story component is on a north/south axis, measures 15' X 25', and is off-set to the south, creating an irregular L plan. The single story part was divided into a kitchen and a study. It is a sandstone, single-storied,simple gabled structure on a north/south axis.
MATCH: score 29.7 dist 10.3m area 80m2 margin 4.7; chosen GERS 9dc8e0d4-350b-4445-ab5a-7cb5cd9a42a8 v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 13.8m at 89.8deg, v depth 5.8m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, stone; stone house, porch. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='84000853'; NAME='Fisher-Zugelder House and Smith Cottage'; GERS='9dc8e0d4-350b-4445-ab5a-7cb5cd9a42a8'
ANG=89.8; EAVE=6.8; TOTAL=8.8; W=13.8; D=5.8
WALL=[0.55, 0.48, 0.4, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone'
ANCHOR=(-106.92879666249999,38.5501085)
FOOTPRINTS=[{"gersId":'9dc8e0d4-350b-4445-ab5a-7cb5cd9a42a8',"version":1,"outline":[[-106.9287636, 38.5501989], [-106.9288299, 38.5501991], [-106.9288306, 38.5500809], [-106.9288219, 38.5500808], [-106.9288219, 38.5500736], [-106.9287706, 38.5500734], [-106.9287706, 38.5500807], [-106.9287642, 38.5500806], [-106.9287636, 38.5501989]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000c6ede1dc70bb5ac0c8e5e4ea6c4643400103f7f271bb5ac0f26492ec6c4643408aa1e6f571bb5ac0bed3090d69464340c01369d171bb5ac02a14330c69464340c01369d171bb5ac04d32cdcf684643401f1f3efa70bb5ac024b31fce684643401f1f3efa70bb5ac095545c0b69464340852c66df70bb5ac00095850a69464340c6ede1dc70bb5ac0c8e5e4ea6c464340',-106.92879666249999,38.5501085)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.125,1.05,0.9,2.8,'arch')
    s.win(Bk,0.125,1.0,0.9,2.8,'arch')
    s.win(F,0.375,1.5,0.12,2.75,'door')
    s.win(Bk,0.375,1.0,0.9,2.8,'arch')
    s.win(F,0.625,1.5,0.12,2.75,'door')
    s.win(Bk,0.625,1.0,0.9,2.8,'arch')
    s.win(F,0.875,1.05,0.9,2.8,'arch')
    s.win(Bk,0.875,1.0,0.9,2.8,'arch')
    s.win(Lf,0.25,1.0,0.9,2.8,'arch'); s.win(Rt,0.25,1.0,0.9,2.8,'arch')
    s.win(Lf,0.75,1.0,0.9,2.8,'arch'); s.win(Rt,0.75,1.0,0.9,2.8,'arch')
    s.win(F,0.125,1.05,4.05,5.95,'arch')
    s.win(Bk,0.125,1.0,4.05,5.95,'arch')
    s.win(F,0.375,1.05,4.05,5.95,'arch')
    s.win(Bk,0.375,1.0,4.05,5.95,'arch')
    s.win(F,0.625,1.05,4.05,5.95,'arch')
    s.win(Bk,0.625,1.0,4.05,5.95,'arch')
    s.win(F,0.875,1.05,4.05,5.95,'arch')
    s.win(Bk,0.875,1.0,4.05,5.95,'arch')
    s.win(Lf,0.25,1.0,4.05,5.95,'arch'); s.win(Rt,0.25,1.0,4.05,5.95,'arch')
    s.win(Lf,0.75,1.0,4.05,5.95,'arch'); s.win(Rt,0.75,1.0,4.05,5.95,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-3.8,D2),(3.8,D2),(3.8,D2+1.9),(-3.8,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-3.8,D2),(3.8,D2),(3.8,D2+1.9),(-3.8,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-3.55,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(3.55,D2+1.65,0.45,2.95,0.12)
    s.chimney(3.9,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.dormer(-3.5,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(3.5,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 8.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
