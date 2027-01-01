#!/usr/bin/env python3
"""Leland, Muret N., House (80004261), 410 2nd Ave., SW, Wells.
Evidence: NPS nomination Section 7 + Photos PDF viewed. ca.1886 2.5-storey Queen Anne clapboard, limestone foundation, irregular plan multiple gables, conical turret from 2nd floor, front+side pedimented porches, porte-cochere pyramidal roof finial turned posts bracketed eaves spandrels, shingled turret/gables multipane windows, 2nd-storey spandrelled porch, decorated bargeboards. Photo west viewed.
MATCH: REJECT nearest 92m2 9.4x9.9 too small for documented Queen Anne+porte-cochere; chosen 170m2 10.3x17.7 at 16.3m, identity_held. GERS dd55ad27-15b5-4619-b457-fc4e82087176 score 23.7 dist 16.3m area 170m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=10.3m at 91deg, v=17.7m, front at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004261"; NAME='Leland, Muret N., House'; GERS="dd55ad27-15b5-4619-b457-fc4e82087176"
ANG=91; EAVE=6.6; TOTAL=10.0; W=10.31; D=17.73
WALL=[0.9, 0.87, 0.78, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="clapboard"
ANCHOR=(-93.72939585,43.74341600)
FOOTPRINTS=[{'gersId': 'dd55ad27-15b5-4619-b457-fc4e82087176', 'version': 4, 'outline': [[-93.7293841, 43.7433813], [-93.7292903, 43.7433828], [-93.729293, 43.7434757], [-93.7295129, 43.7434723], [-93.7295104, 43.743391], [-93.7293844, 43.7433929], [-93.7293841, 43.7433813]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003ceea53aae6e57c09ffa511e27df454090f238b1ac6e57c05734e72a27df4540e90c8cbcac6e57c0736f34362adf4540a6e0df56b06e57c0affdae192adf4540e185634cb06e57c00492b06f27df45409b0de83bae6e57c010caa07f27df45403ceea53aae6e57c09ffa511e27df4540",-93.72939585,43.74341600)
T,_th=uv_transform(ANG)
A=-3.85; B=6.45; C=-8.42; E=9.30; W2=W/2; D2=D/2
F=((A,E),(B,E)); Bk=((B,C),(A,C)); Lf=((A,C),(A,E)); Rt=((B,E),(B,C))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(A,B,C+4,E,0,EAVE); s.roof_gable(A,B,C+4,E,EAVE,TOTAL,axis='v',over=0.35); s.roof_gable(A,B,E-7,E,EAVE-0.4,TOTAL-0.6,axis='u',over=0.3); s.cyl(A+1.4,E-1.4,1.45,3.2,8.0,mat='wall'); s.cone(A+1.4,E-1.4,1.75,8.0,10.6); s.box(A,B,E,E+2.2,0,0.4,mat='trim'); s.roof_hip(A-0.2,B+0.2,E-0.2,E+2.4,3.4,4.4,2.3); s.box(B,B+4.6,E-0.5,E+3.6,0,0.3,mat='trim'); s.pyramid(B+2.3,E+1.55,2.6,2.3,3.6,5.6)
    # Stage 2: openings/features
    [s.win(F,t,0.95,1.2,3.1) for t in (0.35,0.68,0.88)]; [s.win(F,t,0.95,4.1,6.3) for t in (0.35,0.55,0.78)]; s.win(F,0.5,1.2,0.4,3.0,'door'); s.win(F,0.5,1.5,7.2,9.1); [s.win(Rt,t,0.9,1.2,3.1) or s.win(Rt,t,0.9,4.1,6.3) for t in (0.4,0.6,0.8)]; s.win(F,0.14,0.75,4.4,6.6,'arch')
    # Stage 3: materials/refinement
    [s.column(u,E+2.05,0.4,3.4,0.09) for u in (A+0.5,(A+B)/2,B-0.5)]; [s.column(u,v,0.3,3.6,0.09) for u,v in ((B+0.3,E+3.3),(B+4.3,E+3.3),(B+4.3,E-0.2))]; s.column(B+2.3,E+1.55,5.6,6.3,0.05,mat='trim'); s.box(A+1,B-1,E,E+2.0,3.55,3.75,mat='trim'); s.rail(((A+1,E+1.95),(B-1,E+1.95)),3.75,4.5,n=9); s.chimney(B-2,C+8,8.8,10.9,0.75); s.steps(F,0.5,w=2.2,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 10.0m from nomination form + photo proportion; Overture height 5.6472673416137695 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
