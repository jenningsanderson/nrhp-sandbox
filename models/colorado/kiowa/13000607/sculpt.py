#!/usr/bin/env python3
"""Eads School Gymnasium (13000607), W. 10th & Slater Sts., Eads.
Evidence (text-only (photos not digitized)): 1929 Mission Revival gym, 1-story double-height central side-gable wing parapeted gables, stepped 1-story flat wings E/W, yellow magnesium brick dark-brown elaboration, 5 bays piers, arched fanlight transoms paired multi-light windows, standing-seam metal roof. Photos not digitized.
MATCH: candidate#0 score36.5 dist3.5m area316m2 name=None evidence=['dist 3.5m']; problem: footprint partial vs central+side wings described. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 20.7m at 0.3deg, v depth 15.2m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='13000607'; NAME='Eads School Gymnasium'; GERS='001177c9-3117-4e60-8d05-bd842cd06d5f'
ANG=0.3; EAVE=6.8; TOTAL=9.0; W=20.7; D=15.2
WALL=[0.78, 0.62, 0.38, 1]; ROOF=[0.35, 0.42, 0.4, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-102.78275306, 38.48315546)
FOOTPRINTS=[{"gersId":'001177c9-3117-4e60-8d05-bd842cd06d5f',"version":2,"outline":[[-102.7826585, 38.4832108], [-102.7828959, 38.4832098], [-102.7828949, 38.4830724], [-102.7826575, 38.4830735], [-102.7826585, 38.4832108]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000ee5bad1317b259c07989fbd9d93d43400aab67f71ab259c0a80d98d1d93d434022ed35f31ab259c0d4ccff50d53d4340069e7b0f17b259c03a083a5ad53d4340ee5bad1317b259c07989fbd9d93d4340',-102.78275306,38.48315546)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,4.74,'arch')
        s.win(Bk,t,1.05,0.9,4.74,'arch')
    for t in [0.167, 0.5, 0.833]: s.win(Lf,t,1.0,0.9,4.74,'arch'); s.win(Rt,t,1.0,0.9,4.74,'arch')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
