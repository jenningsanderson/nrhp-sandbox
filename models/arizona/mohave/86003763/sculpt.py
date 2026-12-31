#!/usr/bin/env python3
"""Blakely, Ross H., House (86003763), 519 E. Spring St., Kingman.
Evidence: 1897 Ross H. Blakely House, Queen Anne Cottage, 1 story 42x38ft, wood double-ogee board-and-batten, concrete foundation, gables at west and south faces, rolled roof, clapboard under gable, closed eaves, original/aluminum windows, two single doors (north facade and east porch), screened/open original porches framed in; best Queen Anne Cottage in double-ogee board-and-batten (inventory pp.1-2, photo NE). Text not digitized.
MATCH: score33.3 d6.7m area157.9 margin0.4 over near-equal neighbour; nearest<=25m assumptive, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.8m at 164.9deg, v depth 11.6m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86003763"; NAME='Blakely, Ross H., House'; GERS="77de07a0-a4a7-48ae-bea3-62609ecdf51f"
ANG=164.91; EAVE=3.6; TOTAL=6.2; W=12.8; D=11.6; CU=0.0; CV=0.0
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="board"
ANCHOR=(-114.04966359,35.19156082)
FOOTPRINTS=[
 {'gersId': '77de07a0-a4a7-48ae-bea3-62609ecdf51f', 'version': 2, 'outline': [[-114.0495881, 35.1915765], [-114.049657, 35.1915916], [-114.0496496, 35.1916141], [-114.0496771, 35.1916201], [-114.0496975, 35.191558], [-114.0497312, 35.1915653], [-114.0497569, 35.1914869], [-114.0496268, 35.1914584], [-114.0495881, 35.1915765]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000054f190732c835cc050172994859841401ec18d942d835cc01b18d412869841409b1084752d835cc0eb7992cf869841400cf7dbe82d835cc0cd60e70187984140594c6c3e2e835cc0c2a4f8f884984140d065c5cb2e835cc03346353685984140069090372f835cc0648e8aa48298414054c0e2152d835cc0b24577b58198414054f190732c835cc05017299485984140",-114.04966359,35.19156082)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (gable_u roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.2, 0.8], door t=0.5, 3 side bays/floor)
    s.win(F,0.2,0.95,1.00,2.70,'rect')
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
    s.box(-6.40,6.40,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-6.15,V1+1.75,0.28,3.15,0.13)
    s.column(-3.69,V1+1.75,0.28,3.15,0.13)
    s.column(-1.23,V1+1.75,0.28,3.15,0.13)
    s.column(1.23,V1+1.75,0.28,3.15,0.13)
    s.column(3.69,V1+1.75,0.28,3.15,0.13)
    s.column(6.15,V1+1.75,0.28,3.15,0.13)
    s.box(-6.65,6.65,V1-0.2,V1+2.25,3.15,3.4299999999999997,mat='roof')  # porch roof
    s.box(U1,U1+1.8,V0+1,V1+2.0,0,0.28,mat='trim'); s.box(U1-0.2,U1+2.0,V0+0.8,V1+2.25,3.15,3.4299999999999997,mat='roof')  # wraparound side verandah
    s.column(U1+1.55,-3.80,0.28,3.15,0.13)
    s.column(U1+1.55,0.00,0.28,3.15,0.13)
    s.column(U1+1.55,4.80,0.28,3.15,0.13)
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.win(F,0.5,0.8,4.6,5.4)  # gable window
    s.chimney(CU-4,CV,4.8,6.4,0.55)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): cross-gable wings added at west and south faces with windows, east-porch second door; identity margin 0.4 remains flagged
    s.box(U0-2.6,U0+0.2,CV-2.6,CV+2.6,0,EAVE,mat='wall')  # west cross-gable wing
    s.roof_gable(U0-2.6,U0+1.2,CV-2.6,CV+2.6,EAVE,TOTAL-0.35,axis='u',over=0.35)
    s.win(((U0-2.61,CV+2.6),(U0-2.61,CV-2.6)),0.5,1.15,0.95,2.75,'rect')
    s.box(CU-2.7,CU+2.7,V0-2.4,V0+0.2,0,EAVE,mat='wall')  # south cross-gable wing
    s.roof_gable(CU-2.7,CU+2.7,V0-2.4,V0+1.4,EAVE,TOTAL-0.35,axis='v',over=0.35)
    s.win(((CU-2.7,V0-2.41),(CU+2.7,V0-2.41)),0.5,1.15,0.95,2.75,'rect')
    s.win(Rt,0.72,1.2,0.2,2.6,'door')  # east-porch door (second single door)
    s.band(U0,U1,V0,V1,3.62,4.35,mat='accent',off=0.05)  # clapboard under gable
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
