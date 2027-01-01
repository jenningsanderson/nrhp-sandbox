#!/usr/bin/env python3
"""Sibley County Courthouse--1879 (79001255), 6th and Main Sts., Henderson.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-mn12).
1879 two-story Italianate, 48x80ft Kasota-stone foundation, yellow Henderson brick, stone arches/sills/keystones/date stone/dentillated cornice, truncated hip roof (cupola and 5 of 6 chimneys removed), attenuated 2nd-story semicircular/stilted-arch windows, symmetrical pilastered facades, low bracketed gables over central bays. Photos PDF viewed but scans washed out/faint; text is primary evidence.
MATCH: REJECTED point-in GERS 60b0f0a3 (850m2, shared duplicate point, west complex = Poehler) and chose candidate[1] east of it: 16.8x24.9m rectangle (55x82ft) vs documented 48x80ft, score 15.6 dist 24.4m from the erroneous shared point; Poehler text places former courthouse EAST of Poehler House. Identity held for judge.
Chosen GERS 3bebe843-d1d1-426d-b882-59f321f47c33 v2 score 15.6 dist 24.4m area 420.0m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 14.6m at 180deg, v depth 24.4m, front facade at +v, centre offset (0.0,0.0).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001255"; NAME='Sibley County Courthouse--1879'; GERS="3bebe843-d1d1-426d-b882-59f321f47c33"
ANG=180; EAVE=8.0; TOTAL=10.2; W=14.6; D=24.4; CU=0.0; CV=0.0
WALL=[0.78, 0.62, 0.38, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.18, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-93.90907750,44.52841000)
FOOTPRINTS=[
 {'gersId': '3bebe843-d1d1-426d-b882-59f321f47c33', 'version': 2, 'outline': [[-93.9090082, 44.5285361], [-93.9092146, 44.5285038], [-93.9091468, 44.5282839], [-93.9089404, 44.5283162], [-93.9090082, 44.5285361]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000efb2ba302d7a57c0b0202812a7434640ed026f92307a57c0e7673403a6434640d6500f762f7a57c06dc08cce9e434640d8005b142c7a57c0377980dd9f434640efb2ba302d7a57c0b0202812a7434640",-93.90907750,44.52841000)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing; Stage 2: openings/features; Stage 3: materials/refinement (folded, final only)

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=4.5,over=0.45)
    for t in (0.14,0.32,0.68,0.86):
        s.win(F,t,1.0,1.2,3.4,'arch'); s.win(F,t,1.0,4.6,7.4,'arch')
        s.win(Bk,t,1.0,1.2,3.4,'arch'); s.win(Bk,t,1.0,4.6,7.4,'arch')
    s.win(F,0.5,1.7,0.2,3.6,'door'); s.win(F,0.5,1.1,4.6,7.4,'arch')
    for seg in (Lf,Rt):
        for t in (0.16,0.38,0.62,0.84):
            s.win(seg,t,1.0,1.2,3.4,'arch'); s.win(seg,t,1.0,4.6,7.4,'arch')
    s.band(U0,U1,V0,V1,7.65,8.0,mat='trim',off=0.09)
    s.band(U0,U1,V0,V1,0,0.9,mat='trim',off=0.08)
    s.box(-2.2,2.2,V1,V1+0.25,8.0,8.75,mat='wall')  # low central gable block
    s.chimney(3.5,0,8.6,10.4,0.8)  # sole surviving chimney (position inferred)
    s.steps(F,0.5,w=2.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 10.2m from nomination storeys/form + photo proportion; Overture height 9.031255722045898 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
