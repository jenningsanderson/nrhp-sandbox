#!/usr/bin/env python3
"""Redfield--Romine House (94000076), 146 E. 6th St., Benson.
Evidence: 1890s Colonial Revival wood house: square plan, pyramidal roof ventilated front gablet, central panel door leaded glass, paired 1/1 DH windows, front veranda Queen Anne turned posts/brackets/spindles, wood tongue-groove siding, composition shingles, 1932 rear addition (Section 7 + photo).
MATCH: nearest 234.8m2 at 29.0m score 11.0, no candidate <=25m; assumptive nearest, oversize incl. addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11m at -102.3deg, v depth 11m square main plan plus rear addition (oversize footprint), front facade at +v (offset u 0.0m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94000076"; NAME="Redfield--Romine House"; GERS="47f3d1c0-00da-430a-86cf-ff96aa1d9d59"
ANG=-102.25; EAVE=3.7; TOTAL=6.4; W=11; D=11; OX=0.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-110.29729078,31.96645443)
FOOTPRINTS=[
 {'gersId': '47f3d1c0-00da-430a-86cf-ff96aa1d9d59', 'version': 4, 'outline': [[-110.2973897, 31.9665419], [-110.2974201, 31.9664223], [-110.297265, 31.966394], [-110.2972548, 31.9664342], [-110.2972176, 31.9664274], [-110.2971975, 31.9665068], [-110.2973897, 31.9665419]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b4eace6e08935bc0b5b63a4a6ff73f4013ab50ee08935bc007a0ac7367f73f40b54fc76306935bc0f60ce19865f73f400f25ff3806935bc065bc523b68f73f40ebf2f79c05935bc054f53cc967f73f40fdbca94805935bc0935c59fd6cf73f40b4eace6e08935bc0b5b63a4a6ff73f40",-110.29729078,31.96645443)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# modelled-wall segments (front +v); OX shifts block within merged footprint where noted
F=((-W2+OX,D2),(W2+OX,D2)); Bk=((W2+OX,-D2),(-W2+OX,-D2)); Lf=((-W2+OX,-D2),(-W2+OX,D2)); Rt=((W2+OX,D2),(W2+OX,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (walls are the modelled rectangle; openings below sit on these walls)
    s.walls(-W2+OX,W2+OX,-D2,D2,0,EAVE)
    s.pyramid(OX,0,W2+0.35,D2+0.35,EAVE,TOTAL)
    s.win(F,0.18,1.0,1.05,2.75)
    s.win(F,0.3,1.0,1.05,2.75)
    s.win(F,0.7,1.0,1.05,2.75)
    s.win(F,0.82,1.0,1.05,2.75)
    s.win(F,0.5,1.15,0.22,2.45,'door')
    s.win(Lf,0.25,0.95,1.05,2.75); s.win(Rt,0.25,0.95,1.05,2.75)
    s.win(Lf,0.5,0.95,1.05,2.75); s.win(Rt,0.5,0.95,1.05,2.75)
    s.win(Lf,0.75,0.95,1.05,2.75); s.win(Rt,0.75,0.95,1.05,2.75)
    s.win(Bk,0.32,0.95,1.05,2.75); s.win(Bk,0.68,0.95,1.05,2.75)
    s.win(Bk,0.5,1.05,0.22,2.35,'door')
    s.box(-W2+1.5,W2-1.5,D2,D2+2.0,0,0.55,mat='trim')
    for u in (-W2+1.9,-2.6,2.6,W2-1.9): s.column(u,D2+1.8,0.55,3.25,0.08)
    s.roof_hip(-W2+1.3,W2-1.3,D2-0.3,D2+2.2,3.5,4.25,1.3)
    s.rail(((-W2+1.5,D2+1.95),(-0.9,D2+1.95)),0.55,1.3,n=12); s.rail(((0.9,D2+1.95),(W2-1.5,D2+1.95)),0.55,1.3,n=12)
    s.dormer(0,D2-2.2,'N',4.5,w=1.7,h=1.35)  # ventilated front gablet
    s.win(F,0.5,0.85,2.62,3.25)  # leaded-glass light over central door
    # rear addition explaining the oversize footprint, lower and narrower than square main block
    s.walls(-3.8,3.8,-9.3,-D2,0,3.0)
    s.roof_shed_v(-3.8,3.8,-9.3,-D2,2.85,3.35,over=0.25)
    s.win(((3.8,-9.3),(-3.8,-9.3)),0.3,0.9,1.05,2.55)
    s.win(((3.8,-9.3),(-3.8,-9.3)),0.72,1.0,0.2,2.35,'door')
    s.win(((-3.8,-9.3),(-3.8,-D2)),0.5,0.9,1.05,2.55)
    s.win(((3.8,-D2),(3.8,-9.3)),0.5,0.9,1.05,2.55)
    s.chimney(3,-2,4.8,6.9,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
