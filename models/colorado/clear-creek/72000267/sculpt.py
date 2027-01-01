#!/usr/bin/env python3
"""Sculpt Hamill House (72000267), Argentine and 3rd Sts., Georgetown.
Evidence (text+photos): The Hamill House is a 2^ story wood building constructed on a stone foundation. The steep, gabled, wood shingle roof is dotted intermittently with gabled roof dormers and brick chimneys. The steep, pointed gabled roof and the center front lancet window, divided by simple wood tracery into twin arches, are each reminiscent of the Early Gothic Revival style. The present owners plan to restore oo the porch to its original design and more graceful proportions. The back and side porches are of more delicate proportions and repeat the cornice and frieze motif utilized to accent the oriel and bay windows. ' Two Chateauesque stone buildings stand at the rear of the property.
MATCH: score 46.3 dist 13.0m area 251m2 margin 14.0; chosen GERS 30778567-b4a2-4efd-b096-0d75a521b4a3 v3. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 11.6m at 72.9deg, v depth 21.5m, front facade at +v (street side inference where not documented).
Form: 2-story gable roof, wood; house bay window. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='72000267'; NAME='Hamill House'; GERS='30778567-b4a2-4efd-b096-0d75a521b4a3'
ANG=72.9; EAVE=6.8; TOTAL=11.0; W=11.6; D=21.5
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-105.69872471875,39.704870825)
FOOTPRINTS=[{"gersId":'30778567-b4a2-4efd-b096-0d75a521b4a3',"version":3,"outline":[[-105.6986178, 39.7048331], [-105.6985976, 39.704884], [-105.6986414, 39.7048943], [-105.6986562, 39.7049124], [-105.6986896, 39.704917], [-105.6987004, 39.7049041], [-105.698784, 39.7049192], [-105.698785, 39.7049336], [-105.6988604, 39.7049513], [-105.6989, 39.7048518], [-105.6988105, 39.7048307], [-105.6987591, 39.7048186], [-105.698746, 39.7048515], [-105.6986986, 39.7048403], [-105.6987127, 39.7048046], [-105.6986362, 39.7047867], [-105.6986178, 39.7048331]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000011000000d2d96e27b66c5ac0b4d194f837da43401a44b5d2b56c5ac0a1bc8fa339da43406d286b8ab66c5ac083d1f6f939da434073897ec8b66c5ac0be45cc913ada43408a839554b76c5ac07db262b83ada4340f0ece181b76c5ac07d282c4c3ada4340f5bd86e0b86c5ac04729d7ca3ada4340dd7bb8e4b86c5ac0ffeca2433bda43400c9ef820ba6c5ac0e7621dd83bda434029cb10c7ba6c5ac06cc3729538da43407de6ac4fb96c5ac0c0db72e437da434013921678b86c5ac0674ef27e37da43407e8d2441b86c5ac0ad84ee9238da4340b430557ab76c5ac090b3fa3438da434031f378b5b76c5ac00289810937da43404fb39b74b66c5ac0f093597336da4340d2d96e27b66c5ac0b4d194f837da4340',-105.69872471875,39.704870825)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.45)
    s.box(-1.3,1.3,D2-2.6,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.3,1.55,1.55,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.167,1.05,0.9,2.8,'arch')
    s.win(Bk,0.167,1.0,0.9,2.8,'arch')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'arch')
    s.win(F,0.833,1.05,0.9,2.8,'arch')
    s.win(Bk,0.833,1.0,0.9,2.8,'arch')
    s.win(Lf,0.083,1.0,0.9,2.8,'arch'); s.win(Rt,0.083,1.0,0.9,2.8,'arch')
    s.win(Lf,0.25,1.0,0.9,2.8,'arch'); s.win(Rt,0.25,1.0,0.9,2.8,'arch')
    s.win(Lf,0.417,1.0,0.9,2.8,'arch'); s.win(Rt,0.417,1.0,0.9,2.8,'arch')
    s.win(Lf,0.583,1.0,0.9,2.8,'arch'); s.win(Rt,0.583,1.0,0.9,2.8,'arch')
    s.win(Lf,0.75,1.0,0.9,2.8,'arch'); s.win(Rt,0.75,1.0,0.9,2.8,'arch')
    s.win(Lf,0.917,1.0,0.9,2.8,'arch'); s.win(Rt,0.917,1.0,0.9,2.8,'arch')
    s.win(F,0.167,1.05,4.05,5.95,'arch')
    s.win(Bk,0.167,1.0,4.05,5.95,'arch')
    s.win(F,0.5,1.05,4.05,5.95,'arch')
    s.win(Bk,0.5,1.0,4.05,5.95,'arch')
    s.win(F,0.833,1.05,4.05,5.95,'arch')
    s.win(Bk,0.833,1.0,4.05,5.95,'arch')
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
    s.prism([(-3.2,D2),(3.2,D2),(3.2,D2+1.9),(-3.2,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-3.2,D2),(3.2,D2),(3.2,D2+1.9),(-3.2,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-2.95,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(2.95,D2+1.65,0.45,2.95,0.12)
    s.chimney(3.2,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.dormer(-2.9,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(2.9,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
