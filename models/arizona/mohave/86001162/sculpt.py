#!/usr/bin/env python3
"""Lefever House (86001162), 525 E. Oak St., Kingman.
Evidence: ca.1900 Lefever House, Craftsman Bungalow, wood wide clapboard, concrete foundation, low-pitch gable asphalt roof, bracketed open gable front, plate-glass fixed front windows, central entry, L-shaped porch with columns sheathed in clapboard, concrete steps/wood floor, chimney on west end; oldest wood-frame bungalow remaining (inventory pp.1-2, photo NE). Text not digitized.
MATCH: score38.4 d1.6m area347.1; footprint rect 15.9x25 merged with rear addition/garage, model main block, identity_held too-big. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.2m at -10.2deg, v depth 16.0m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001162"; NAME='Lefever House'; GERS="00889dbd-b60e-4db8-a95c-870d4d92790f"
ANG=-10.24; EAVE=3.4; TOTAL=5.6; W=12.2; D=12.2; CU=0.0; CV=0.0
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="clapboard"
ANCHOR=(-114.04997418,35.19064153)
FOOTPRINTS=[
 {'gersId': '00889dbd-b60e-4db8-a95c-870d4d92790f', 'version': 4, 'outline': [[-114.0500709, 35.1905278], [-114.0498984, 35.1905025], [-114.0498496, 35.1907247], [-114.0499156, 35.1907343], [-114.0499224, 35.1907033], [-114.0499952, 35.190714], [-114.0500054, 35.1906672], [-114.0500392, 35.1906722], [-114.0500709, 35.1905278]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000cd7e935c34835cc04afd063763984140db070f8931835cc033a7cb6262984140ff6d60bc30835cc00b85beaa69984140db6333d131835cc0dc5c46fb699841409fd5b8ed31835cc0a15e3af7689841403f3d111f33835cc0d671fc5069984140e667d94933835cc0bf3566c86798414027e19dd733835cc0d1a057f267984140cd7e935c34835cc04afd063763984140",-114.04997418,35.19064153)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (gable_u roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.2, 0.8], door t=0.5, 4 side bays/floor)
    s.win(F,0.2,0.95,1.00,2.70,'rect')
    s.win(F,0.8,0.95,1.00,2.70,'rect')
    s.win(Lf,0.20,0.9,1.00,2.70,'rect')
    s.win(Lf,0.40,0.9,1.00,2.70,'rect')
    s.win(Lf,0.60,0.9,1.00,2.70,'rect')
    s.win(Lf,0.80,0.9,1.00,2.70,'rect')
    s.win(Rt,0.20,0.9,1.00,2.70,'rect')
    s.win(Rt,0.40,0.9,1.00,2.70,'rect')
    s.win(Rt,0.60,0.9,1.00,2.70,'rect')
    s.win(Rt,0.80,0.9,1.00,2.70,'rect')
    s.win(Bk,0.3,0.9,1.00,2.70,'rect'); s.win(Bk,0.7,0.9,1.00,2.70,'rect')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-6.10,6.10,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-5.85,V1+1.75,0.28,3.15,0.13)
    s.column(-3.51,V1+1.75,0.28,3.15,0.13)
    s.column(-1.17,V1+1.75,0.28,3.15,0.13)
    s.column(1.17,V1+1.75,0.28,3.15,0.13)
    s.column(3.51,V1+1.75,0.28,3.15,0.13)
    s.column(5.85,V1+1.75,0.28,3.15,0.13)
    s.box(-6.35,6.35,V1-0.2,V1+2.25,3.15,3.4299999999999997,mat='roof')  # porch roof
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.chimney(U0+0.7,CV,4.2,6.0,0.65)
    s.brackets(F,3.3,n=9)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): depth cut (merged rear addition excluded), L-porch side leg with sheathed columns, wide plate-glass front windows, full-height west chimney
    s.box(U1,U1+2.0,V0+2.2,V1+2.0,0,0.28,mat='trim')  # L-shaped porch, side leg
    s.box(U1-0.15,U1+2.25,V0+1.95,V1+2.25,3.15,3.45,mat='roof')
    for _v in (V0+2.7,0.0,V1+1.55): s.box(U1+1.62,U1+1.98,_v-0.2,_v+0.2,0.28,3.15,mat='wall')  # clapboard-sheathed columns
    for _t in (0.2,0.8): s.win(F,_t,2.5,0.85,2.85,'rect')  # plate-glass fixed front windows
    s.box(U0-0.15,U0+0.75,CV-1.8,CV-0.9,0,6.2,mat='accent')  # west-end chimney, full height
    s.brackets(F,3.32,n=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
