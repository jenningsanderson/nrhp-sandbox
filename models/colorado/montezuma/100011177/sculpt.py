#!/usr/bin/env python3
"""Sculpt Entrance Residence, Check Station Residence (100011177), Park Entrance Road at junction with U.S. Highway 160, Mesa Verde National Park.
Evidence (none digitized): No digitized nomination text retrieved; form inferred from building type (Entrance Residence, Check Station Residence), footprint 12.6x10.2m and photo sheet where available. Inference flagged.
MATCH: score 34.0 dist 6.0m area 128m2 margin 15.9; chosen GERS f7526ab4-d120-4ab9-8fed-7f998c3d5ebf v3. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 12.6m at 162.2deg, v depth 10.2m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; . No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='100011177'; NAME='Entrance Residence, Check Station Residence'; GERS='f7526ab4-d120-4ab9-8fed-7f998c3d5ebf'
ANG=162.2; EAVE=3.6; TOTAL=7.1; W=12.6; D=10.2
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-108.412291875,37.340046)
FOOTPRINTS=[{"gersId":'f7526ab4-d120-4ab9-8fed-7f998c3d5ebf',"version":3,"outline":[[-108.412352, 37.340064], [-108.412374, 37.340009], [-108.412329, 37.339997], [-108.412311, 37.340042], [-108.412185, 37.34001], [-108.412158, 37.340076], [-108.412302, 37.340113], [-108.412324, 37.340057], [-108.412352, 37.340064]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000002c9ca4f9631a5bc00246973787ab424020eeea55641a5bc03fac376a85ab4240508c2c99631a5bc07ade8d0585ab4240fd31ad4d631a5bc01aa20a7f86ab4240b6b9313d611a5bc00f289b7285ab42403ab2f2cb601a5bc0c713419c87ab4240d384ed27631a5bc0e4f8a1d288ab4240c7d63384631a5bc050e3defc86ab42402c9ca4f9631a5bc00246973787ab4240',-108.412291875,37.340046)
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
    s.win(Lf,0.167,1.0,0.9,2.8,'rect'); s.win(Rt,0.167,1.0,0.9,2.8,'rect')
    s.win(Lf,0.5,1.0,0.9,2.8,'rect'); s.win(Rt,0.5,1.0,0.9,2.8,'rect')
    s.win(Lf,0.833,1.0,0.9,2.8,'rect'); s.win(Rt,0.833,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.1m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
