#!/usr/bin/env python3
"""Perkins County Courthouse (90000969), Lincoln St. between 2nd and 3rd Sts., Grant.
Evidence: Section 7 + Photos 1-2 viewed (E facade; S+W facades). Three-story Classical Revival County Citadel, light tan face brick, rusticated ground floor on small stone foundation, water table, flat roof, moulded cornice + brick parapet with panels, prominent east entry pavilion with pairs of fluted engaged columns, carved eagle at parapet, deeply recessed entry, two-globe lion-head wall lights, stone trim/sills. Two large window bays flank principal entrance on all floors; other facades five bays separated by paired/single pilasters. Windows originally multi-divided (later glass-block infill); fire escape on south facade not original (omitted).
MATCH: Score 115.0, point-in-footprint, exact name 'Perkins County Courthouse', margin 82 over 59.7m2 neighbour; 19.6x25.3m rectangle fits east five-bay front. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 19.6m at 2.4deg, v depth 25.3m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="90000969"; NAME="Perkins County Courthouse"; GERS="f819a51b-a14a-414a-ad2d-ba5d22575a49"
ANG=2.4; EAVE=10.6; TOTAL=11.2; W=19.6; D=25.3
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.2, 0.23, 0.27, 1]; TEXTURE="brick"
ANCHOR=(-101.72720263,40.84141160)
FOOTPRINTS=[
 {'gersId': 'f819a51b-a14a-414a-ad2d-ba5d22575a49', 'version': 2, 'outline': [[-101.7270925, 40.8415296], [-101.7273253, 40.8415223], [-101.7273127, 40.8412936], [-101.72708, 40.8413009], [-101.7270925, 40.8415296]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ae2afbae886e59c0d84eef3db76b44406b436a7f8c6e59c067adb200b76b4440ca1d914a8c6e59c0c42a3982af6b4440d8648d7a886e59c035cc75bfaf6b4440ae2afbae886e59c0d84eef3db76b4440",-101.72720263,40.84141160)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,-D2),(W2,D2))
Nn=((-W2,D2),(W2,D2)); Ss=((W2,-D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (flat-roof three-story block)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2+0.2,W2-0.2,-D2+0.2,D2-0.2,EAVE,TOTAL-0.25,mat='roof')
    s.box(W2-0.1,W2+0.55,-3.4,3.4,0,EAVE,mat='wall')  # east entry pavilion
    # Stage 2: openings/features
    for t in (0.10,0.30,0.70,0.90):
        for h0,h1 in ((0.9,3.0),(4.2,6.6),(7.6,9.9)): s.win(Rt,t,1.9,h0,h1)
    for h0,h1 in ((4.2,6.6),(7.6,9.9)): s.win(Rt,0.5,1.7,h0,h1)
    s.win(Rt,0.5,1.9,0.15,3.1,'door')
    for seg in (Lf,Nn,Ss):
        for t in (0.1,0.3,0.5,0.7,0.9):
            for h0,h1 in ((0.9,3.0),(4.2,6.6),(7.6,9.9)): s.win(seg,t,1.5,h0,h1)
    s.win(Ss,0.5,1.4,0.15,2.9,'door'); s.win(Nn,0.5,1.2,0.15,2.9,'door'); s.win(Lf,0.5,1.4,0.15,2.9,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,3.35,3.65,mat='trim',off=0.09)   # water table
    s.band(-W2,W2,-D2,D2,10.05,10.6,mat='trim',off=0.14)  # moulded cornice
    s.band(-W2,W2,-D2,D2,0,0.55,mat='accent',off=0.08)    # stone foundation
    for v in (-2.6,-1.7,1.7,2.6): s.column(W2+0.62,v,3.65,10.05,0.30,mat='trim')
    s.box(W2+0.2,W2+0.75,-0.55,0.55,10.6,11.35,mat='trim')  # carved eagle block at parapet (detail simplified)
    for v in (-1.35,1.35): s.column(W2+0.75,v,2.2,3.3,0.09,mat='accent')  # two-globe entry lights
    s.steps(Rt,0.5,w=3.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.6m/total 11.2m from three-story form + photo proportion; Overture height 9.08m not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
