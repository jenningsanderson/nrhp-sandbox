#!/usr/bin/env python3
"""American Flag Post Office Ranch (79000426), 5 mi. SE of Oracle, Oracle.
Evidence: One-storey adobe ranch/post-office house, original ~30x30ft four rooms plastered/painted white, overall ~30x52ft with rear/west addition and front/east screen porch, gable roof asphalt shingles sloping east-west, shed roofs over addition and porch, fireplace north wall, early 4/4 casement and 6/6 double-hung windows.
MATCH: nearest 8.3m score 31.7, no close rival; 165m2 fits documented overall plan; assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along longest footprint edge at -157.0deg, modelled rect fractions (0.02, 0.98, 0.05, 0.95) of footprint extents; openings on modelled walls only.
No procedural generator; explicit dimensions/features from nomination text/photos viewed in cache-az4-1."""
import math, sys
from pathlib import Path
REF="79000426"; NAME="American Flag Post Office Ranch"; GERS="2aa452cd-1c53-4d65-92d6-f93328fbadf5"
ANG=-157.01; EAVE=3.1; TOTAL=5.0
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.35, 0.28, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-110.72052710,32.58006095)
FOOTPRINTS=[{'gersId': '2aa452cd-1c53-4d65-92d6-f93328fbadf5', 'version': 2, 'outline': [[-110.7204637, 32.5801312], [-110.7206312, 32.5800709], [-110.7205905, 32.5799907], [-110.720423, 32.580051], [-110.7204637, 32.5801312]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000215dc7131cae5bc0d2b139bd414a40408b1e53d21eae5bc03f6e64c33f4a4040bbd39d271eae5bc0f93da0223d4a4040511212691bae5bc08c81751c3f4a4040215dc7131cae5bc0d2b139bd414a4040",-110.72052710,32.58006095)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=(-8.56, 8.56, -4.83, 4.83)
a=U0+(U1-U0)*0.02; b=U0+(U1-U0)*0.98; c=V0+(V1-V0)*0.05; d=V0+(V1-V0)*0.95
cx=(a+b)/2; cy=(c+d)/2; W=b-a; D=d-c
F=((a,d),(b,d)); Bk=((b,c),(a,c)); Lf=((a,c),(a,d)); Rt=((b,d),(b,c))
F2=F; B2=Bk; L2=Lf; R2=Rt
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(a+2.6,b-3.4,c,d,0,EAVE); s.roof_gable(a+2.6,b-3.4,c,d,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(a,a+2.6,c,d,0,2.7); s.roof_shed_u(a,a+2.7,c,d,2.55,3.15,over=0.25)
    s.box(b-3.4,b,c,d,0,0.22,mat='trim')
    # Stage 2: openings/features on modelled walls
    s.win(((b-3.4,d),(b-3.4,c)),0.5,1.05,0.15,2.5,'door')
    for t in (0.2,0.8): s.win(((b-3.4,d),(b-3.4,c)),t,1.05,0.95,2.5)
    for t in (0.3,0.65): s.win(Bk,t,1.0,0.95,2.45); s.win(Lf,t,0.95,0.95,2.4)
    # Stage 3: materials/refinement, attached porch/feature detail
    s.roof_shed_u(b-3.5,b+0.1,c,d,3.35,2.75,over=0.25)
    for v in (c+0.4,cy,d-0.4): s.column(b-0.35,v,0.22,2.78,0.07,mat='trim')
    s.chimney(cx,d-0.55,3.6,5.45,0.8,mat='wall')
    s.band(a+2.6,b-3.4,c,d,2.92,3.14,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 5.0m from nomination storeys/ceilings + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
