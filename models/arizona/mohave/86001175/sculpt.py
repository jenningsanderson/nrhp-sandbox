#!/usr/bin/env python3
"""Walker, O. E., House (86001175), 906 Madison, Kingman.
Evidence: c.1916 O.E. Walker House, Bungalow, 1 story 48x38ft, native stone common bond, low-pitch hip asphalt roof, open cut rafter ends, 1/1 double-hung discrete windows, central single door under porch, roof extension creates full-length porch on stone columns, gablet with ventilator on front roof slope; only stone bungalow with Neo-Colonial influences (inventory pp.1-2, photo SE). Text not digitized.
MATCH: score90 point-in-footprint area346.2 rect28.2x21 far larger than 48x38ft plan (merged additions), model inventory-size block, identity_held too-big. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.6m at -1.0deg, v depth 11.6m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001175"; NAME='Walker, O. E., House'; GERS="cc500704-93f7-4ee7-98b2-dbf2a7d845a8"
ANG=-1.02; EAVE=3.4; TOTAL=5.4; W=14.6; D=11.6; CU=0.0; CV=0.0
WALL=[0.45, 0.38, 0.30, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stone"
ANCHOR=(-114.04411619,35.18443211)
FOOTPRINTS=[
 {'gersId': 'cc500704-93f7-4ee7-98b2-dbf2a7d845a8', 'version': 4, 'outline': [[-114.044228, 35.1843979], [-114.0440956, 35.184396], [-114.0440968, 35.1843401], [-114.0439987, 35.1843387], [-114.0439971, 35.1844121], [-114.0440909, 35.1844135], [-114.0440869, 35.1845954], [-114.0442237, 35.1845974], [-114.044228, 35.1843979]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000005264ada1d4825cc0bdf9b2599a97414071f95976d2825cc0b1c1c2499a974140ee76627bd2825cc0b26bd674989741404264ecdfd0825cc08ef11769989741409b6736d9d0825cc04c3ed1d09a9741404763a362d2825cc06fb88fdc9a974140a66bdc51d2825cc0fbfe72d2a0974140524da48fd4825cc09cf639e3a09741405264ada1d4825cc0bdf9b2599a974140",-114.04411619,35.18443211)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hip roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=min(W,D)*0.32,over=0.45)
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
    s.box(-7.30,7.30,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-7.05,V1+1.75,0.28,3.15,0.13)
    s.column(-4.70,V1+1.75,0.28,3.15,0.13)
    s.column(-2.35,V1+1.75,0.28,3.15,0.13)
    s.column(0.00,V1+1.75,0.28,3.15,0.13)
    s.column(2.35,V1+1.75,0.28,3.15,0.13)
    s.column(4.70,V1+1.75,0.28,3.15,0.13)
    s.column(7.05,V1+1.75,0.28,3.15,0.13)
    s.box(-7.55,7.55,V1-0.2,V1+2.25,3.15,3.4299999999999997,mat='roof')  # porch roof
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.dormer(CU,V1-1.2,'N',3.8,w=1.3,h=1.1)
    s.brackets(F,3.3,n=9)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): darker native stone, hip roof extended over full porch on stone columns, gablet/ventilator rebuilt, cut rafters; merged footprint remains
    s.roof_hip(U0,U1,V1-0.3,V1+2.6,3.15,4.15,inset=1.8,over=0.3)  # roof extension over full-length porch
    for _u in (-7.05,-4.7,-2.35,0.0,2.35,4.7,7.05): s.box(_u-0.3,_u+0.3,V1+1.45,V1+2.05,0.28,3.15,mat='wall')  # stone columns
    s.box(CU-0.85,CU+0.85,V1-1.55,V1-0.1,3.75,4.85,mat='wall')  # front gablet with ventilator
    s.roof_gable(CU-0.85,CU+0.85,V1-1.55,V1+0.05,4.85,5.5,axis='v',over=0.15)
    s.win(((CU-0.85,V1-0.09),(CU+0.85,V1-0.09)),0.5,0.85,3.95,4.65,'rect')
    s.brackets(F,3.32,n=11); s.brackets(Lf,3.32,n=8); s.brackets(Rt,3.32,n=8)  # open cut rafter ends
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.4m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
