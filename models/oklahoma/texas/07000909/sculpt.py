#!/usr/bin/env python3
"""Franklin Hall (07000909), 201 N. College Ave., Goodwell.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok4-4). 1910 two-story rectangular rock-faced concrete-block dormitory 37x80 ft, concrete foundation, moderately pitched asphalt hipped roof, broad boxed eaves, smooth concrete-block belt course, three inset round-arched entry porches (east/south/west) plus flush SE entry, flat lug concrete headers/sills; photos: long NW elevation 5 upper/4 lower windows + central arch, short ends 3 upper/2 lower + arch.
MATCH: named 'Franklin Hall Apartments' score46.1 dist11.4 area346.7, margin10.5 over 1010m2 neighbour; 27.2x13.0m at 35deg vs nomination 24.4x11.3m (porches/eaves in footprint). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 27.2m at 35deg, v depth 13.0m, centre offset (0,0) from anchor; front facade as noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="07000909"; NAME='Franklin Hall'; GERS="76b7979a-c550-466c-a3ab-beae3329cae4"
ANG=35; EAVE=7.0; TOTAL=8.4; W=27.2; D=13.0; CU=0; CV=0
WALL=[0.7,0.6,0.46,1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.25, 0.24, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-101.63582387,36.59421665)
FOOTPRINTS=[
 {'gersId': '76b7979a-c550-466c-a3ab-beae3329cae4', 'version': 2, 'outline': [[-101.6359908, 36.5941935], [-101.6359023, 36.5941009], [-101.6356583, 36.5942387], [-101.6357441, 36.5943335], [-101.6359908, 36.5941935]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a4a3c112b46859c076ff58880e4c4240e07c8f9fb26859c01803907f0b4c4240957b26a0ae6859c03f428303104c4240ff870508b06859c067b5c01e134c4240a4a3c112b46859c076ff58880e4c4240",-101.63582387,36.59421665)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,5.5,over=0.55)
    # Stage 2
    for t in (0.12,0.3,0.5,0.7,0.88): s.win(Bk,t,0.95,4.4,6.2); s.win(F,t,0.95,4.4,6.2)
    for t in (0.12,0.3,0.7,0.88): s.win(Bk,t,0.95,1.2,3.0); s.win(F,t,0.95,1.2,3.0)
    s.win(Bk,0.5,1.5,0.1,3.2,'arch'); s.win(F,0.5,1.5,0.1,3.2,'arch')
    for seg in (Lf,Rt):
     for t in (0.22,0.5,0.78): s.win(seg,t,0.9,4.4,6.2)
     for t in (0.22,0.78): s.win(seg,t,0.9,1.2,3.0)
     s.win(seg,0.5,1.4,0.1,3.1,'arch')
    # Stage 3
    s.band(U0,U1,V0,V1,3.55,3.85,mat='trim',off=0.08)
    s.band(U0,U1,V0,V1,6.7,7.0,mat='trim',off=0.1)
    s.steps(Bk,0.5,w=2.0,top=0.3,n=2); s.steps(Rt,0.5,w=2.0,top=0.3,n=2)
# Stage 5 fix: rock-faced block reads flat/pale; belt course + porch arches weak
    s.band(U0,U1,V0,V1,3.45,3.95,mat='trim',off=0.18)
    s.band(U0,U1,V0,V1,0.0,0.55,mat='accent',off=0.14)
    for seg in (F,Bk):
        for t in (0.12,0.3,0.5,0.7,0.88): s.win(seg,t,1.18,4.3,6.35)
        s.win(seg,0.5,1.9,0.05,3.45,'arch')
    for seg in (Lf,Rt): s.win(seg,0.5,1.8,0.05,3.4,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 8.4m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
