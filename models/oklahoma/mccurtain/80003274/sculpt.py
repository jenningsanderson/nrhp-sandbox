#!/usr/bin/env python3
"""Tiner School (80003274), E of Broken Bow, Broken Bow.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok4-1. 1921 Tiner School one-room frame clapboard, recessed porch, hip roof now sheet metal, double-hung sash along each side, approx 27x35 ft, wood stove chimney. Photos: front recessed entry with sign, 7 tall side windows.
MATCH: score35.6 dist4.4m but footprint 260m2 21.9x13.1 oversize vs 88m2 school; model nomination block offset within footprint, identity_held oversize/merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 8.2m at 0deg, v depth 10.7m, front facade at +v, centre offset (0,2)m from anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80003274"; NAME="Tiner School"; GERS="67dc8d5e-fcfa-44ba-85bc-1777bf6821a1"
ANG=0; EAVE=3.6; TOTAL=6.0; W=8.2; D=10.7; OU=0; OV=2
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.62, 0.64, 0.66, 1]; ACCENT=[0.35, 0.32, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-94.63453173,34.0399742)
FOOTPRINTS=[{'gersId': '67dc8d5e-fcfa-44ba-85bc-1777bf6821a1', 'version': 4, 'outline': [[-94.6345526, 34.0400598], [-94.6345511, 34.0399998], [-94.634594, 34.0399991], [-94.6345907, 34.0398614], [-94.6344486, 34.0398637], [-94.6344534, 34.0400614], [-94.6345526, 34.0400598]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e02582829ca857c03171f5ad200541400389377c9ca857c05b6ca4b61e054140390f27309da857c04a2fc5b01e05414021b64f229da857c0b7afa82d1a0541408dff4cce9aa857c016e6f3401a05414081f56ee29aa857c07e6a61bb20054140e02582829ca857c03171f5ad20054140",-94.63453173,34.0399742)
T,_th=uv_transform(ANG)
U0=OU-W/2; U1=OU+W/2; V0=OV-D/2; V1=OV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,2.6,over=0.55)
    # Stage 2: openings/features
    s.win(F,.5,1.3,0.25,2.7,'door')
    for t in (.12,.25,.38,.51,.64,.77,.9):
     s.win(Lf,t,0.95,0.85,3.05); s.win(Rt,t,0.95,0.85,3.05)
    s.win(Bk,.3,0.9,1.1,2.8); s.win(Bk,.7,0.9,1.1,2.8)
    # Stage 3: materials/refinement
    s.box(OU-2.3,OU+2.3,V1-0.05,V1+0.32,2.7,3.45,mat='accent')
    s.chimney(OU,V1-1.4,5.2,7.0,0.55)
    s.steps(F,.5,w=2.0,top=0.35,n=2)
    # Stage 5 fix: recessed entry porch (roof slab + posts) and larger entry
    # sign panel (above; lettering not modelled); foundation band.
    s.box(OU-2.5,OU+2.5,V1-0.2,V1+1.45,2.95,3.2,mat='roof')
    for du in (-2.25,2.25): s.column(OU+du,V1+1.2,0.3,2.95,0.11)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='accent',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.0m from nomination dimensions + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
