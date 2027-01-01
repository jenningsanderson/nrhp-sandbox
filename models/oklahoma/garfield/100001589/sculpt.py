#!/usr/bin/env python3
"""Babe's Package Store (100001589), , Enid.
Evidence: 1959-60 Googie package store: thin-shell concrete butterfly roof with prow corners floating over glass walls, eight-sided oblique plan, stacked-stone end wall, exposed steel columns. Photos viewed (front, corner, aerial).
MATCH: score 90 point-in-footprint, 197m2; footprint is roof-scale polygon, identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along footprint long axis (24.4m at 87.7deg), v depth 8.2m, front at +v unless noted.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100001589"; NAME="Babe's Package Store"; GERS="b47e9ae7-6cfc-4bd8-87d2-e98c98c5503c"
ANG=87.74; EAVE=3.4; TOTAL=5.6; W=24.4; D=8.2
WALL=[0.62, 0.72, 0.74, 1]; ROOF=[0.92, 0.9, 0.85, 1]; ACCENT=[0.45, 0.36, 0.3, 1]; TEXTURE="glass"
ANCHOR=(-97.87525265, 36.394598025)
FOOTPRINTS=[{'gersId': "b47e9ae7-6cfc-4bd8-87d2-e98c98c5503c", 'version': 5, 'outline': [[-97.8752124, 36.394489], [-97.8752017, 36.3947049], [-97.8752929, 36.3947092], [-97.8753036, 36.394489], [-97.8752124, 36.394489]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006fc3de7a037858c0ddd0949d7e324240d5b9fd4d037858c01589aeb085324240f2fa82cc047858c015b7c0d4853242408c0464f9047858c0ddd0949d7e3242406fc3de7a037858c0ddd0949d7e324240",-97.87525265,36.394598025)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=-W/2,W/2,-D/2,D/2; D2=D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(u0+1.5,u1-1.5,v0+0.6,v1-0.6,0,EAVE)
    # butterfly roof: two shed planes rising to prow ends
    s.B.roof_quad('roof',(s.T(u0,v0-1.2),TOTAL),(s.T(u0,v1+1.2),TOTAL),(s.T(0,v1+1.2),EAVE+0.3),(s.T(0,v0-1.2),EAVE+0.3))
    s.B.roof_quad('roof',(s.T(0,v0-1.2),EAVE+0.3),(s.T(0,v1+1.2),EAVE+0.3),(s.T(u1,v1+1.2),TOTAL),(s.T(u1,v0-1.2),TOTAL))
    # Stage 2: openings/features
    s.win(F,0.2,3.2,0.3,3.1,'rect')
    s.win(F,0.38,3.2,0.3,3.1,'rect')
    s.win(F,0.62,3.2,0.3,3.1,'rect')
    s.win(F,0.8,3.2,0.3,3.1,'rect')
    s.win(F,0.5,1.6,0.2,3.0,'door')
    s.win(Bk,0.3,3.0,0.3,3.1,'rect')
    s.win(Bk,0.7,3.0,0.3,3.1,'rect')
    # Stage 3: materials/refinement
    s.box(u1-2.2,u1-0.8,v0,v1,0,3.2,mat='accent')  # stacked stone end
    for u in (u0+2,-4,4,u1-3): s.column(u,D2-0.4,0,3.6,0.09,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
