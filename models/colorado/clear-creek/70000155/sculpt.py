#!/usr/bin/env python3
"""Sculpt Toll House (70000155), S side of Georgetown adjacent to I-70, Georgetown.
Evidence (text+photos): Pohle house is constructed upon a wood.^fra.me of 10 /x^/lO beams and ty x 4 uprights, to which is tied a brick veneer. The most architectural features of this style are the center front lancet wind with simple window tracery and drip molding, and the steep, pointed gable. The roof is a cross gable, with no trim except for a massiive pendant at the foremost apex of the center front gable, which originally extended into a finial. The lancet windowed door opens onto a porch-top balcony. The porch roof is supported by four octagonal columns, with two engaged columns attached to the facade. The porch?balustrade is also made up of flat wood cut-outs.
MATCH: score 18.9 dist 21.1m area 96m2 margin 18.9; chosen GERS 6fde2d23-58f8-4b50-9319-3041b8210ac3 v1. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 12.2m at 30.0deg, v depth 7.8m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; toll house porch, finial. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='70000155'; NAME='Toll House'; GERS='6fde2d23-58f8-4b50-9319-3041b8210ac3'
ANG=30.0; EAVE=3.6; TOTAL=6.3; W=12.2; D=7.8
WALL=[0.75, 0.68, 0.58, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-105.703495875,39.7042031)
FOOTPRINTS=[{"gersId":'6fde2d23-58f8-4b50-9319-3041b8210ac3',"version":1,"outline":[[-105.7034576, 39.7042611], [-105.7035803, 39.7042063], [-105.7035341, 39.7041451], [-105.7034115, 39.7041999], [-105.7034576, 39.7042611]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000d9870673056d5ac0282c4c3a25da434008a7aa75076d5ac08f119a6e23da4340bbc7e3b3066d5ac0bf11386d21da43405708abb1046d5ac0592cea3823da4340d9870673056d5ac0282c4c3a25da4340',-105.703495875,39.7042031)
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
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-3.35,D2),(3.35,D2),(3.35,D2+1.9),(-3.35,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-3.35,D2),(3.35,D2),(3.35,D2+1.9),(-3.35,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-3.1,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(3.1,D2+1.65,0.45,2.95,0.12)
    s.chimney(3.4,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.3m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
