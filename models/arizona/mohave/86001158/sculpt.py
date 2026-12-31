#!/usr/bin/env python3
"""Livingston, Dr. David S., House (86001158), 222 Topeka, Kingman.
Evidence: 1889 Dr David S. Livingston House, Neo-Colonial Revival, 1 story 52x40ft, wood double-ogee board-and-batten, truncated pyramidal standing-seam metal roof boxed eaves, 1/1 paired/discrete multi-lite windows, central single door, Neo-Colonial porch with turned wood columns and hip roof, wood/lattice awnings; earliest remaining south-side residence (inventory pp.1-2, photo SE). Text not digitized.
MATCH: score90 point-in-footprint area100.6; footprint rect 7.9x12.7 smaller than 52x40ft inventory plan (split/too-small), model uses inventory depth, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.7m at 87.6deg, v depth 15.8m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001158"; NAME='Livingston, Dr. David S., House'; GERS="1a845ced-1c45-454e-9113-7933e3670990"
ANG=87.58; EAVE=3.6; TOTAL=6.4; W=15.8; D=12.2; CU=0.0; CV=0.0
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="board"
ANCHOR=(-114.05557844,35.18765892)
FOOTPRINTS=[
 {'gersId': '1a845ced-1c45-454e-9113-7933e3670990', 'version': 4, 'outline': [[-114.0556156, 35.1876142], [-114.0555286, 35.1876112], [-114.0555227, 35.187726], [-114.0556097, 35.187729], [-114.0556156, 35.1876142]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006fc9bb348f835cc0f2a1fabd03984140883fd4c78d835cc0812ed0a403984140e12b15af8d835cc0f04dd36707984140c9b5fc1b8f835cc061c1fd80079841406fc9bb348f835cc0f2a1fabd03984140",-114.05557844,35.18765892)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (pyramid roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.pyramid(CU,CV,W/2+0.45,D/2+0.45,EAVE,TOTAL)
    # Stage 2: openings/features on modelled walls (front bays [0.2, 0.38, 0.62, 0.8], door t=0.5, 3 side bays/floor)
    s.win(F,0.2,0.95,1.00,2.70,'rect')
    s.win(F,0.38,0.95,1.00,2.70,'rect')
    s.win(F,0.62,0.95,1.00,2.70,'rect')
    s.win(F,0.8,0.95,1.00,2.70,'rect')
    s.win(Lf,0.25,0.9,1.00,2.70,'rect')
    s.win(Lf,0.50,0.9,1.00,2.70,'rect')
    s.win(Lf,0.75,0.9,1.00,2.70,'rect')
    s.win(Rt,0.25,0.9,1.00,2.70,'rect')
    s.win(Rt,0.50,0.9,1.00,2.70,'rect')
    s.win(Rt,0.75,0.9,1.00,2.70,'rect')
    s.win(Bk,0.3,0.9,1.00,2.70,'rect'); s.win(Bk,0.7,0.9,1.00,2.70,'rect')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-6.35,6.35,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-6.10,V1+1.75,0.28,3.15,0.13)
    s.column(-3.66,V1+1.75,0.28,3.15,0.13)
    s.column(-1.22,V1+1.75,0.28,3.15,0.13)
    s.column(1.22,V1+1.75,0.28,3.15,0.13)
    s.column(3.66,V1+1.75,0.28,3.15,0.13)
    s.column(6.10,V1+1.75,0.28,3.15,0.13)
    s.roof_hip(-6.35,6.35,V1-0.2,V1+2.2,3.15,4.1,inset=1.4,over=0.25)
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.box(CU-1.2,CU+1.2,CV-1.2,CV+1.2,6.0,6.7,mat='wall')  # truncated pyramid cap
    s.brackets(F,3.5,n=8)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): proportions un-swapped to 52x40ft (15.8x12.2m), paired windows with awnings, bolder turned columns and hip porch roof
    for _t in (0.18,0.30,0.70,0.82): s.win(F,_t,1.05,0.95,2.85,'rect')  # paired multi-lite front windows
    for _u in (-5.9,-2.95,2.95,5.9): s.box(_u-1.15,_u+1.15,V1-0.05,V1+0.85,2.88,3.08,mat='roof')  # wood/lattice awnings
    for _u in (-6.1,-3.66,-1.22,1.22,3.66,6.1): s.column(_u,V1+1.75,0.28,3.15,0.19)  # turned porch columns, bolder
    s.roof_hip(-6.6,6.6,V1-0.25,V1+2.45,3.15,4.25,inset=1.5,over=0.25)  # Neo-Colonial hip porch roof
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.4m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
