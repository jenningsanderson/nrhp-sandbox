#!/usr/bin/env python3
"""Orr School (76000434), 831 Laurel St., Texarkana.
Evidence: c1880 Orr School, one-story (second removed 1920, rear additions, hip roof exposed rafters), white shiplap rectangle, facade arched double entry fan transom bracket overhang, centered hip dormer two louvered vents above entry, NW+SE elevations two sets of five 9/9 double-hung windows each plus rear set of five. Section 7 read.
MATCH: score 90.0 point-in-footprint area 482m2 margin 65.3; 17.0m facade x 28.5m deep on downtown grid axes.
Frame: u width 17.0m at 120deg, v depth 28.6m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000434"; NAME="Orr School"; GERS="ee1edfc2-f028-4de7-bc3d-e51e5ebdd7cb"
ANG=120; EAVE=4.2; TOTAL=6.6; W=17.0; D=28.6
U0=-8.5; U1=8.5; V0=-14.3; V1=14.3
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.3, 0.32, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-94.04221715,33.43027583)
FOOTPRINTS=[
 {'gersId': 'ee1edfc2-f028-4de7-bc3d-e51e5ebdd7cb', 'version': 2, 'outline': [[-94.0423959, 33.4302779], [-94.0423043, 33.4301456], [-94.0420384, 33.4302737], [-94.04213, 33.4304061], [-94.0423959, 33.4302779]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000002ff4a9db68257c08558a25813b74040bb3e181db58257c05842d2020fb74040464bd4c1b08257c01aea663513b740408d0b0742b28257c0dcbf0d8c17b7404002ff4a9db68257c08558a25813b74040",-94.04221715,33.43027583)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,4.2)
    s.roof_hip(U0,U1,V0,V1,4.2,6.6,5.0,over=0.55)
# STAGE2
    s.win(F,0.5,2.0,0.25,3.5,'arch')
    for t in (0.2,0.8): s.win(F,t,1.2,1.3,3.5)
    for seg in (L,R):
        for t in (0.14,0.22,0.30,0.38,0.46,0.62,0.70,0.78,0.86,0.94):
            s.win(seg,t,0.95,1.2,3.6)
    for t in (0.3,0.5,0.7): s.win(B,t,1.1,1.3,3.5)
    s.win(B,0.5,1.4,0.25,3.2,'door')
# STAGE3
    s.dormer(0,12.6,'S',4.7,w=2.4,h=1.4,depth=1.7)
    s.box(-1.7,1.7,V1,V1+1.1,3.6,3.85,mat='roof')  # bracket entry overhang
    s.brackets(F,3.6,n=5)
    s.band(U0,U1,V0,V1,3.95,4.2,mat='trim',off=0.1)
    s.steps(F,0.5,w=2.8,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.6m from nomination form, storey count and photo proportion; Overture height 4.54m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
