#!/usr/bin/env python3
"""Columbia County Jail (82000802), Calhoun & Jefferson Sts., Magnolia.
Evidence: c.1920 Columbia County Jail (Thompson & Harding), Second Renaissance Revival: light cream brick, simple cubic two-storey massing, low hipped terra-cotta roof, east portico arcade of slender stone columns supporting three round arches, symmetrically arranged casement windows, carved stone cartouche/shell ornaments above second-storey windows, stone stringcourse, gargoyles at portico corners, decorative metal lanterns at building corners. Section 7 + embedded east photo viewed.
MATCH: Nearest candidate 10.7m, score 29.3, area 310.9m2, 20.7x15.2m cubic plan fits two-storey jail; 12.2m 904.7m2 long N-S neighbour rejected as wrong size/form. Assumptive nearest <=25m at Calhoun/Jefferson corner; identity_held.
Frame: u at 0deg from east, W=20.7m D=15.1m from footprint bbox; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000802"; NAME="Columbia County Jail"; GERS="466ae57b-2ce2-4e65-81f7-1651b0e2238c"
ANG=0; EAVE=7.4; TOTAL=9.1; W=20.7; D=15.1
WALL=[0.82, 0.74, 0.6, 1]; ROOF=[0.62, 0.35, 0.24, 1]; ACCENT=[0.18, 0.22, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-93.24165077,33.26565107)
FOOTPRINTS=[{'gersId': '466ae57b-2ce2-4e65-81f7-1651b0e2238c', 'version': 4, 'outline': [[-93.2415757, 33.2655905], [-93.2415757, 33.2656354], [-93.2415783, 33.2656354], [-93.2415783, 33.2657273], [-93.2417983, 33.2657273], [-93.2417983, 33.2655905], [-93.2415757, 33.2655905]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000088c0ecf9754f57c06cd097defea1404088c0ecf9754f57c077d43d5700a24040177bd404764f57c077d43d5700a24040177bd404764f57c0c393275a03a240409eae939f794f57c0c393275a03a240409eae939f794f57c06cd097defea1404088c0ecf9754f57c06cd097defea14040",-93.24165077,33.26565107)
_T0,_th=uv_transform(ANG)
def T(u,v):
    return _T0(u+-3.37,v+0.87)
W2=W/2; D2=D/2
Nf=((-W2,D2),(W2,D2)); Sf=((W2,-D2),(-W2,-D2)); Ef=((W2,-D2),(W2,D2)); Wf=((-W2,D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2-2.6,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2-2.6,-D2,D2,EAVE,TOTAL,inset=5.5,over=0.45)
    s.box(W2-2.8,W2+0.15,-5.6,5.6,3.95,4.25,mat='trim')
    for v in (-5.2,-1.75,1.75,5.2):
        s.column(W2-0.35,v,0.35,3.95,0.17)
    # Stage 2: openings/features
    for t in (0.24,0.5,0.76):
        s.win(Ef,t,2.2,0.35,3.8,'arch'); s.win(Ef,t,1.25,4.85,6.85)
    for side in (Nf,Sf):
        for t in (0.18,0.38,0.58,0.78,0.93):
            s.win(side,t,1.15,1.25,3.35); s.win(side,t,1.15,4.85,6.85)
    for t in (0.25,0.5,0.75):
        s.win(Wf,t,1.15,1.25,3.35); s.win(Wf,t,1.15,4.85,6.85)
    # Stage 3: materials/refinement
    s.band(-W2,W2-2.6,-D2,D2,6.95,7.2,mat='trim',off=0.09)
    for v in (-3.95,0,3.95):
        s.box(W2-2.68,W2-2.5,v-0.42,v+0.42,6.92,7.32,mat='trim')
    for u,v in ((-W2,-D2),(-W2,D2),(W2-2.6,-D2),(W2-2.6,D2)):
        s.box(u-0.22,u+0.22,v-0.22,v+0.22,6.55,7.25,mat='accent')
    s.steps(Ef,0.5,w=3.4,top=0.5,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 9.1m from nomination form, storey count and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Text PDF embedded photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
