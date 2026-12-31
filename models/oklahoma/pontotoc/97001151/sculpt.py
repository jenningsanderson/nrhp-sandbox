#!/usr/bin/env python3
"""Roff Armory (97001151), Jct. of Burns and N. 9th Sts., Roff.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok3-0). One-story native limestone armory 125x200ft, central north-south barrel-roof drill hall, flat-roof east/west office/garage sections, equal east/west elevations with pedimented entry bays/piers/wing walls, battlement parapets/pilaster towers with gun-slit recesses, 15/10-light windows (covered), south arched overhead doors (4 each side section + central), stone coping. Photos 1-2 viewed.
MATCH: Chosen df259ce2 score115 point-in+name-sim1.00 area2208.2m2, 60.6x36.6m vs nomination 200x125ft (61.0x38.1m) exact. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u -30.3..30.3m at 0deg, v -18.3..18.3m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="97001151"; NAME="Roff Armory"; GERS="df259ce2-87bd-4d00-b9fc-829adfd15b12"
ANG=0; EAVE=6.2; TOTAL=10.5; U0=-30.3; U1=30.3; V0=-18.3; V1=18.3
WALL=[0.72, 0.64, 0.5, 1]; ROOF=[0.48, 0.46, 0.42, 1]; ACCENT=[0.6, 0.52, 0.4, 1]; TEXTURE="stone"
ANCHOR=(-96.84270813,34.62812820)
FOOTPRINTS=[
 {'gersId': 'df259ce2-87bd-4d00-b9fc-829adfd15b12', 'version': 2, 'outline': [[-96.8430377, 34.628294], [-96.8430384, 34.6279635], [-96.8423786, 34.6279624], [-96.8423778, 34.6282929], [-96.8430377, 34.628294]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e2b26554f43558c0f22213f06b5041406b515557f43558c075caa31b615041406b76ee87e93558c0108f69126150414017789384e93558c08de7d8e66b504140e2b26554f43558c0f22213f06b504140",-96.84270813,34.62812820)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,-10,V0,V1,EAVE,6.7,mat='roof'); s.box(10,U1,V0,V1,EAVE,6.7,mat='roof')
    for i in range(9): s.box(-10+i*2.22,-10+(i+1)*2.22,V0,V1,6.2,6.2+4.3*(1-((i-4)/4.5)**2),mat='roof')
    # Stage 2: openings/features
    for seg in (((U1,V0),(U1,V1)),((U0,V1),(U0,V0))):
        s.win(seg,0.46,3.2,0.2,3.8,'door')
        for t in (0.14,0.30,0.64,0.82): s.win(seg,t,3.4,1.6,4.6)
    F=((U0,V0),(U1,V0))
    for t in (0.08,0.18,0.28,0.38,0.62,0.72,0.82,0.92): s.win(F,t,3.6,0.1,3.9,'arch')
    s.win(F,0.5,4.2,0.1,4.4,'arch')
    # Stage 3: materials/refinement
    for u in (-29,-10.5,10.5,29):
        for v in (-17.5,17.5): s.box(u-1.1,u+1.1,v-1.1,v+1.1,0,8.2,mat='wall')
    s.band(U0,U1,V0,V1,5.9,6.5,mat='trim',off=0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 10.5m from nomination stories + photo proportion; Overture height noted in README, not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
