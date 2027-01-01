#!/usr/bin/env python3
"""I.O.O.F. Building of Buffalo (83002087), 110 W. Turner St., Buffalo.
Evidence read/viewed: 1917 two-story red-brick Plains Commercial IOOF/Journal building, 100x25 ft, stepped battlement parapet with yellow-brick courses/squares, IOOF sign between two second-floor sash windows, recessed corner entry, clerestory over display window, tall narrow triple-hung window, projecting neon sign; photos confirm narrow facade, deep plain side walls.
MATCH: REJECTED top candidate d5543966 (465 m2, 25.9x26.2 m merged square, score 37.1) as merged neighbours; chose 568ffed5 dist 9.3 m, 7.4 m width = nomination 25 ft facade, 22.5 m deep (short of 100 ft, rear may be separate); score 30.7; identity_held reassigned. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 7.4m at 90.6deg, v depth 22.5m, centre offset (0.0,-0.0) from anchor; front facade at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83002087"; NAME="I.O.O.F. Building of Buffalo"; GERS="568ffed5-e902-4756-b0ca-d3c7a0eba447"
ANG=90.6; EAVE=7.4; TOTAL=8.6; W=7.4; D=22.5; CU=0.0; CV=-0.0
WALL=[0.42, 0.16, 0.11, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.85, 0.72, 0.45, 1]; TEXTURE="brick"
ANCHOR=(-99.6315424,36.8352271)
FOOTPRINTS=[
 {'gersId': '568ffed5-e902-4756-b0ca-d3c7a0eba447', 'version': 1, 'outline': [[-99.6314166, 36.8352616], [-99.6316691, 36.8352593], [-99.6316682, 36.8351926], [-99.6314157, 36.8351949], [-99.6314166, 36.8352616]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b2c92b2169e858c065cd23dae96a424033993b446de858c00597d8c6e96a4240153b75406de858c03c6e5397e76a4240956b651d69e858c09ba49eaae76a4240b2c92b2169e858c065cd23dae96a4240",-99.6315424,36.8352271)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE); s.box(U0,U1,V0,V1,EAVE,EAVE+.25,mat='roof')
    s.box(U0-.12,U1+.12,V1-.25,V1+.12,EAVE,EAVE+1.05,mat='wall')
    s.win(F,.22,1.0,4.5,6.6); s.win(F,.78,1.0,4.5,6.6)
    s.win(F,.62,3.4,.25,3.1,'door'); s.win(F,.16,.75,.7,3.6)
    s.box(U0+.25,U1-.25,V1,V1+.14,3.25,4.05,mat='accent')
    for seg in (Lf,Rt):
     for t in (.25,.5,.75): s.win(seg,t,.9,4.5,6.4)
    s.box(CU-.85,CU+.85,V1,V1+.16,5.15,6.15,mat='accent')
    for u in (U0+.35,U1-.35): s.box(u-.28,u+.28,V1,V1+.18,0,EAVE+1.15,mat='wall')
    s.band(U0,U1,V0,V1,6.95,7.2,mat='accent',off=.08)
    s.box(CU-.1,CU+.1,V1,V1+1.15,4.35,6.1,mat='accent')
    # stage-5 fix: stepped battlement, IOOF/clerestory/neon signs, deeper red brick
    for i,hh in enumerate((8.15,8.85,9.45)):
     ww=1.15-i*.28; s.box(CU-ww,CU+ww,V1-.3,V1+.18,EAVE,hh,mat='wall')
    for u in (U0+.55,CU,U1-.55): s.box(u-.3,u+.3,V1+.02,V1+.2,7.65,8.25,mat='accent')
    s.box(CU-1.25,CU+1.25,V1,V1+.24,5.0,6.35,mat='accent')
    s.box(U0+.15,U0+3.4,V1,V1+.2,3.2,4.15,mat='trim')
    s.box(U1-.55,U1-.25,V1,V1+1.7,3.6,6.9,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.6m from nomination form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
