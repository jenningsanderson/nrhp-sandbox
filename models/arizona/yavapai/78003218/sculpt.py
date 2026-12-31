#!/usr/bin/env python3
"""Brinkmeyer House (78003218), 605 W. Gurley, Prescott.
Evidence: 1899 Brinkmeyer: large two-story wood-frame Shingle Style derivation, ~50ft square irregular plan, dominant steep gable roof with secondary shed/pyramidal forms, shingles+horizontal siding above first floor, local cut stone below, front porch/stair over stone retaining wall, simple classical details. Inventory text + front/side photo viewed.
MATCH: Nearest 536.5m2 is merged row; modelled documented ~15x15m house at west portion of merged footprint (also Robinson candidate), identity_held merged. Rejected named Prescott CarCo 219m2 south as commercial neighbour. GERS a1df4f72-3576-46bd-9441-fbf5d7f8d142 v2 score 17.1 dist 22.9m area 536.5m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=17m at 0deg, v depth 17m, front facade at +v, modelled rect centre offset (-8,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78003218"; NAME='Brinkmeyer House'; GERS="a1df4f72-3576-46bd-9441-fbf5d7f8d142"
ANG=0; EAVE=6.6; TOTAL=10.2; W=17; D=17; CU=-8; CV=0
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.22, 0.2, 0.18, 1]; TEXTURE="shingle"
ANCHOR=(-112.47696297,34.54247949)
FOOTPRINTS=[{'gersId': 'a1df4f72-3576-46bd-9441-fbf5d7f8d142', 'version': 2, 'outline': [[-112.4768273, 34.5425177], [-112.4771231, 34.5425417], [-112.477127, 34.5425089], [-112.4771487, 34.5425106], [-112.4771533, 34.5424718], [-112.4771316, 34.5424701], [-112.4771398, 34.5424014], [-112.4767934, 34.5423733], [-112.4767842, 34.5424509], [-112.4767554, 34.5424486], [-112.4767462, 34.5425262], [-112.4768256, 34.5425327], [-112.4768273, 34.5425177]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000c2d5a656841e5cc02580513871454140a2aa532f891e5cc0ae1ba501724541407842af3f891e5cc0fca47fee704541400d75b39a891e5cc0de5dc2fc704541406cabfead891e5cc04a0048b76f454140d878fa52891e5cc0684705a96f454140ae275f75891e5cc0fe26b9686d454140b7fc76c8831e5cc09fdc007d6c454140f88fe0a1831e5cc0c797f5076f45414040cc1429831e5cc06861aaf46e454140815f7e02831e5cc0901c9f7f714541405179854f841e5cc05bc125b671454140c2d5a656841e5cc02580513871454140",-112.47696297,34.54247949)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,3.2,mat='trim'); s.walls(u0,u1,v0,v1,3.2,EAVE); s.roof_gable(u0,u1,v0,v1,EAVE,TOTAL,axis='v',over=0.6)
    # Stage 2 openings/features on modelled walls
    for t in (0.22,0.78): s.win(F,t,1.25,1.1,2.9); s.win(F,t,1.25,4.3,6.1)
    s.win(F,0.5,1.2,0.4,3.0,'door')
    for t in (0.2,0.45,0.7,0.9):
     s.win(Lf,t,1.2,1.05,2.95); s.win(Lf,t,1.2,4.25,6.15); s.win(Rt,t,1.2,1.05,2.95); s.win(Rt,t,1.2,4.25,6.15); s.win(Bk,t,1.2,1.05,2.95); s.win(Bk,t,1.2,4.25,6.15)
    # Stage 3 materials/refinement
    s.box(CU-5.5,CU+5.5,v1,v1+2.4,0.4,0.8,mat='trim')  # front porch deck attached to modelled front wall (CU offset honoured)
    for u in (-5.1,-1.7,1.7,5.1): s.column(CU+u,v1+2.05,0.8,3.45,0.15)
    s.box(CU-5.5,CU+5.5,v1+1.9,v1+2.25,3.25,3.5,mat='trim')  # porch beam tying columns to roof
    s.roof_shed_v(CU-5.8,CU+5.8,v1-0.2,v1+2.7,3.95,3.45,over=0.2)
    s.box(CU-6.2,CU+6.2,v1+2.4,v1+2.85,0,0.85,mat='accent')  # stone retaining wall at porch/stair foot
    s.band(u0,u1,v0,v1,6.15,6.55,mat='trim',off=0.14)  # classical entablature band
    for cx,cy in ((u0,v1),(u1,v1)): s.box(cx-0.28,cx+0.28,cy,cy+0.3,3.2,6.15,mat='trim')  # corner pilasters
    s.steps(F,0.5,w=2.6,top=0.75,n=4)
    s.pyramid(u1-3,v0+3,3.2,3.2,6.2,8.6)  # secondary pyramidal form
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 10.2m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
