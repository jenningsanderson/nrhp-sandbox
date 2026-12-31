#!/usr/bin/env python3
"""San Jose Hall (15000264), 5637 NM 41, Galisteo.
Evidence read/viewed: c.1905 adobe flat-roof rectangular hall 22x80ft, mud plaster over adobe, brick dentil-cornice parapet (four courses, oblique dentil row), five tin canales north, east front double wood-panel doors flanked by windows with concrete steps, large original 2/2 double-hung sash windows along north/south elevations, stage west end inside. Text-embedded photos viewed (window, side elevation, interior); Photos PDF not digitized.
MATCH: Chosen top GERS, score 90.0 point-in-footprint, named 'Duende Gallery' (current use), 163m2 / 26x7m matching 80x22ft (24.4x6.7m). No reassignment.
Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 25.1m at 0deg, v depth 6.7m, centre offset (-1.1,-0.6) from anchor; front/entry side per door spec.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='15000264'; NAME='San Jose Hall'; GERS='397bb86f-54d2-4bfc-915b-e8e813134e61'
ANG=0; EAVE=4.4; TOTAL=4.8; W=25.1; D=6.7; CU=-1.1; CV=-0.6
WALL=[0.7, 0.54, 0.42, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE='adobe'
ANCHOR=(-105.94691018333333,35.396068383333336)
FOOTPRINTS=[
 {'gersId': '397bb86f-54d2-4bfc-915b-e8e813134e61', 'version': 3, 'outline': [[-105.9470649, 35.3960948], [-105.9470671, 35.3960391], [-105.9467807, 35.3960319], [-105.9467795, 35.3960641], [-105.9467786, 35.3960875], [-105.9469903, 35.3960929], [-105.9470649, 35.3960948]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000212c19b69c7c5ac0ce0e023cb3b24140866753bf9c7c5ac0f937c368b1b24140fabe130e987c5ac01c565d2cb1b241407d410b09987c5ac0514f7a3ab2b241405fe34405987c5ac05d6dc5feb2b241404508347d9b7c5ac0c2d6112cb3b24140212c19b69c7c5ac0ce0e023cb3b24140',-105.94691018333333,35.396068383333336)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2; OU,OV=CU,CV
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing - Long rectangular adobe hall, flat roof
    s.walls(U0+W*0.0,U0+W*1.0,V0+D*0.0,V0+D*1.0,0,4.4); s.box(U0+W*0.0-0.12,U0+W*1.0+0.12,V0+D*0.0-0.12,V0+D*1.0+0.12,4.12,4.62,mat='roof')  # flat roof/parapet cap
    # Stage 2: openings/features - 2/2 sash rows north/south, east double doors
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(F,t,1.05,1.2,3.3,'rect')
    for t in (0.1, 0.3, 0.5, 0.7, 0.9): s.win(Bk,t,1.05,1.2,3.3,'rect')
    for t in (0.5,): s.win(Lf,t,1.05,1.2,3.3,'rect')
    s.win(Rt,0.5,1.7,0.15,3.65,'door')  # principal entry
    # Stage 3: materials/refinement - Brick dentil band, canales, entry steps
    s.band(U0+W*0.0,U0+W*1.0,V0+D*0.0,V0+D*1.0,3.9800000000000004,4.32,mat='accent',off=0.09)  # coping/cornice band
    s.steps(Rt,0.5,w=2.2,top=0.55,n=3)  # concrete entry steps, east facade
    for i in range(5): s.box(U0+W*0.12+i*W*0.19-0.14,U0+W*0.12+i*W*0.19+0.14,V1,V1+0.55,4.05,4.3,mat='accent')  # five tin canales, north parapet
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Height 10ft rear to 14.5ft front (grade) from Section 7; modelled 4.4m parapet.',photo_credit='NRHP nomination Text/Photos PDFs (see README)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
