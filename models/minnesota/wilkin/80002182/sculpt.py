#!/usr/bin/env python3
"""Wilkin County Courthouse (80002182), 316 S. 5th, Breckenridge.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-mn12).
1928 two-story Beaux Arts/City Beautiful brick courthouse, high raised Bedford-limestone basement (effectively first floor), rectangular plan, flat roof hiding interior central dome (not exterior), west main entrance up broad steps, bronze double doors+transom, stone cornice on pilasters, carved eagle, closely spaced windows separated by raised brick pilasters with stone caps, garlands over corner top windows, polychrome ceramic flowers between floors + floral frieze (photo: 9-bay west front, raised basement).
MATCH: Point-in+exact name GERS f2ca6e5a score115 area970m2 bbox32.7x32.6; law-enforcement neighbour rejected. Margin 88.2.
Chosen GERS f2ca6e5a-0212-41dc-be09-e5547965d50f v1 score 115.0 dist 0.0m area 970.4m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 32.6m at 90deg, v depth 32.7m, front facade at +v, centre offset (-2.59,1.97).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002182"; NAME='Wilkin County Courthouse'; GERS="f2ca6e5a-0212-41dc-be09-e5547965d50f"
ANG=90; EAVE=11.0; TOTAL=12.2; W=32.6; D=32.7; CU=-2.59; CV=1.97
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.18, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-96.58718172,46.26044058)
FOOTPRINTS=[
 {'gersId': 'f2ca6e5a-0212-41dc-be09-e5547965d50f', 'version': 1, 'outline': [[-96.5871313, 46.2605644], [-96.5874197, 46.2605629], [-96.5874164, 46.2602699], [-96.586995, 46.2602722], [-96.5869975, 46.2604874], [-96.5871304, 46.2604867], [-96.5871313, 46.2605644]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000004ffd288f932558c03d409c2c5a214740ac21cc48982558c0840607205a21474094c8f43a982558c00c512a865021474098fa7953912558c06c877599502147405c55f65d912558c09202b0a657214740329f628b932558c080c5d0a0572147404ffd288f932558c03d409c2c5a214740",-96.58718172,46.26044058)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing; Stage 2: openings/features; Stage 3: materials/refinement (folded, final only)

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.35,U1+0.35,V0-0.35,V1+0.35,EAVE,EAVE+0.55,mat='trim')
    s.box(U0+2,U1-2,V0+2,V1-2,EAVE+0.5,EAVE+1.0,mat='roof')
    s.band(U0,U1,V0,V1,0,3.0,mat='trim',off=0.09)
    s.band(U0,U1,V0,V1,10.35,11.0,mat='trim',off=0.12)
    for t in (0.08,0.19,0.30,0.41,0.59,0.70,0.81,0.92):
        s.win(F,t,1.35,3.7,6.3); s.win(F,t,1.35,7.0,9.9); s.win(F,t,1.0,0.8,2.4)
    s.win(F,0.5,2.0,2.9,6.0,'door'); s.win(F,0.5,1.8,7.0,10.0,'arch')
    s.box(-1.7,1.7,V1,V1+0.35,6.25,6.85,mat='trim')  # eagle/cornice block, sculpture not modelled
    for seg in (Lf,Rt,Bk):
        for t in (0.1,0.25,0.4,0.55,0.7,0.85):
            s.win(seg,t,1.3,3.7,6.3); s.win(seg,t,1.3,7.0,9.9); s.win(seg,t,1.0,0.8,2.4)
    s.steps(F,0.5,w=5.0,top=2.9,n=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 12.2m from nomination storeys/form + photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
