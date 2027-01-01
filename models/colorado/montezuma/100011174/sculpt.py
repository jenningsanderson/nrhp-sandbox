#!/usr/bin/env python3
"""Sculpt Rock Springs Ranger Station (100011174), Wetherill Mesa Road, Mesa Verde National Park.
Evidence (none digitized): No digitized nomination text retrieved; form inferred from building type (Rock Springs Ranger Station), footprint 6.6x4.4m and photo sheet where available. Inference flagged.
MATCH: score 58.8 dist 11.2m area 29m2 margin 58.8; chosen GERS 923fd67b-4878-473b-9efa-2ed675752f55 v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 6.6m at 103.2deg, v depth 4.4m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, stone/wood; ranger station. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='100011174'; NAME='Rock Springs Ranger Station'; GERS='923fd67b-4878-473b-9efa-2ed675752f55'
ANG=103.2; EAVE=3.6; TOTAL=5.1; W=6.6; D=4.4
WALL=[0.62, 0.52, 0.4, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone/wood'
ANCHOR=(-108.5459115,37.2161715)
FOOTPRINTS=[{"gersId":'923fd67b-4878-473b-9efa-2ed675752f55',"version":4,"outline":[[-108.545879, 37.216147], [-108.545896, 37.216205], [-108.545944, 37.216196], [-108.545927, 37.216138], [-108.545879, 37.216147]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000af2479aeef225bc0731074b4aa9b42401ac1c6f5ef225bc0a81dfe9aac9b4240a35c1abff0225bc054c37e4fac9b424038c0cc77f0225bc020b6f468aa9b4240af2479aeef225bc0731074b4aa9b4240',-108.5459115,37.2161715)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.25,1.5,0.12,2.75,'door')
    s.win(Bk,0.25,1.0,0.9,2.8,'rect')
    s.win(F,0.75,1.5,0.12,2.75,'door')
    s.win(Bk,0.75,1.0,0.9,2.8,'rect')
    s.win(Lf,0.25,1.0,0.9,2.8,'rect'); s.win(Rt,0.25,1.0,0.9,2.8,'rect')
    s.win(Lf,0.75,1.0,0.9,2.8,'rect'); s.win(Rt,0.75,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.1m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
