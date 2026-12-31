#!/usr/bin/env python3
"""Averitt House (92000958), US 71 W side, 6 mi. S of Texarkana, Mount Pleasant.
Evidence: c1933 single-story Rustic round-log house, irregular L plan of two intersecting gable sections, shed-roof NE front porch on four rough log posts, central entry flanked by 6/6 windows, fieldstone chimney at gable intersection, stone foundation, asphalt shingles, saddle-notched logs. Section 7 read; photo viewed. Log garage/storage outbuildings not in footprint, not modelled.
MATCH: score 32.2 dist 7.8m area 220.4m2 nearest, next candidate 290m away (isolated rural) - assumptive <=25m, identity_held.
Frame: u width 16.7m at -60deg, v depth 15.3m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92000958"; NAME="Averitt House"; GERS="be73c9bd-ee30-4ef3-9375-6b514086bb3b"
ANG=-60; EAVE=3.3; TOTAL=6.2; W=16.7; D=15.3
U0=-9.6; U1=7.1; V0=-8.4; V1=6.9
WALL=[0.42, 0.3, 0.2, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="log"
ANCHOR=(-93.96442106,33.34716274)
FOOTPRINTS=[
 {'gersId': 'be73c9bd-ee30-4ef3-9375-6b514086bb3b', 'version': 5, 'outline': [[-93.9643858, 33.3471977], [-93.9644264, 33.3472586], [-93.9645489, 33.3472011], [-93.9644765, 33.3470925], [-93.9644299, 33.3471143], [-93.9644156, 33.3470928], [-93.9643196, 33.3471378], [-93.9643658, 33.3472071], [-93.9643858, 33.3471977]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000084ee377fb87d57c08b5f67f970ac404089d98129b97d57c09c2045f872ac404023394f2bbb7d57c04fd1ec1571ac4040ad50a4fbb97d57c0ec17ec866dac404036f22f38b97d57c0aa3ccb3d6eac4040247035fcb87d57c0aa5670896dac404013398e69b77d57c04a1aed026fac40406018552bb87d57c031b8414871ac404084ee377fb87d57c08b5f67f970ac4040",-93.96442106,33.34716274)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-8.5,1.5,-7,3.5,0,3.3)
    s.roof_gable(-8.5,1.5,-7,3.5,3.3,6.0,axis='u',over=0.5)
    s.walls(0,6.8,-3,6.2,0,3.3)
    s.roof_gable(0,6.8,-3,6.2,3.3,6.2,axis='v',over=0.5)
    s.box(-8,1.5,3.5,6.6,0,0.35,mat='trim')  # porch deck
# STAGE2
    s.win(F,0.34,1.3,0.35,2.7,'door')
    for t in (0.16,0.52): s.win(F,t,1.1,1.0,2.6)
    s.win(F,0.78,1.2,0.35,2.7,'door'); s.win(F,0.78,1.1,3.9,5.4)
    for seg in (L,R):
        for t in (0.3,0.55,0.8): s.win(seg,t,1.1,1.0,2.6)
    for t in (0.3,0.6): s.win(B,t,1.1,1.0,2.6)
    s.win(B,0.45,1.2,0.2,2.6,'door')
# STAGE3
    s.roof_shed_v(-8.3,3.5,3.4,6.9,3.55,2.85,over=0.2)  # shed porch roof
    for u in (-7.6,-4.2,-0.8,2.6): s.column(u,6.55,0.35,2.85,0.14,mat='wall')
    s.chimney(1.2,1.8,4.6,7.0,1.05,mat='accent')  # fieldstone chimney
    s.band(-8.5,6.8,-7,6.2,0,0.45,mat='accent',off=0.08)  # stone foundation
    s.steps(F,0.34,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 6.2m from nomination form, storey count and photo proportion; Overture height none.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
