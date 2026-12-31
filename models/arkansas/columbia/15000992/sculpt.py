#!/usr/bin/env python3
"""Overstreet Hall (15000992), NW. of jct. of E. University & N. Jackson Sts., Magnolia.
Evidence: Overstreet Hall, SAU administration: three floors + attic, red brick on raised brick foundation/stone watertable, symmetrical south front, full-height gable portico on six unfluted Doric columns sheltering central five bays, OVERSTREET frieze (lettering not modelled), dentils, 17 bays upper floors, 8+8 first floor, fanlight double-door entry, four gable dormers, hipped asphalt roof front, rear auditorium/theatre low gable/flat roofs, 7-bay sides. Section 7 + embedded photos viewed.
MATCH: Score 115.0 point-in-footprint, name-sim 1.00 'Overstreet Hall', area 1159.4m2, margin 86.3 over Harton Theatre. Definite.
Frame: u at 0deg from east, W=56.8m D=27.3m from footprint bbox; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000992"; NAME="Overstreet Hall"; GERS="3297260f-b241-40a4-b983-890ccfc1f3eb"
ANG=0; EAVE=11.0; TOTAL=14.6; W=56.8; D=27.3
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.16, 0.2, 0.26, 1]; TEXTURE="brick"
ANCHOR=(-93.23616962,33.28961391)
FOOTPRINTS=[{'gersId': '3297260f-b241-40a4-b983-890ccfc1f3eb', 'version': 1, 'outline': [[-93.2358645, 33.2895081], [-93.2358453, 33.2896827], [-93.2360674, 33.2896974], [-93.2360662, 33.2897362], [-93.2361911, 33.2897452], [-93.2361985, 33.2897093], [-93.2364363, 33.2897236], [-93.2364555, 33.2895527], [-93.2364297, 33.289551], [-93.2362615, 33.2895403], [-93.23626, 33.2895119], [-93.236066, 33.2894982], [-93.236063, 33.2895242], [-93.2358645, 33.2895081]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e00000065726a67184f57c0abb6f6990ea54040949ae216184f57c0c65b9d5214a54040b6a970ba1b4f57c03d5eedcd14a54040392c68b51b4f57c0d1bb671316a54040cd8646c11d4f57c02416e75e16a54040503750e01d4f57c06c6cc03115a540409505b8c5214f57c09070b5a915a5404066dd3f16224f57c0f87b181010a54040665309aa214f57c016c3d50110a5404073f38de81e4f57c0e0af13a80fa54040975643e21e4f57c0c326d7b90ea54040a46c91b41b4f57c01ca0ea460ea54040ec32fca71b4f57c0463305210fa5404065726a67184f57c0abb6f6990ea54040",-93.23616962,33.28961391)
_T0,_th=uv_transform(ANG)
def T(u,v):
    return _T0(u+1.79,v+0.86)
W2=W/2; D2=D/2
Nf=((-W2,D2),(W2,D2)); Sf=((W2,-D2),(-W2,-D2)); Ef=((W2,-D2),(W2,D2)); Wf=((-W2,D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2+2.6,-D2+15.5,0,EAVE)
    s.roof_hip(-W2,W2,-D2+2.6,-D2+15.5,EAVE,TOTAL,inset=8.5,over=0.45)
    s.walls(-W2+5,W2-5,-D2+15.5,D2,0,8.6)
    s.roof_gable(-W2+5,W2-5,-D2+15.5,D2,8.6,10.8,axis='v',over=0.35)
    s.box(-8.5,8.5,-D2+2.6,-D2+0.2,10.55,11.15,mat='trim')
    for i in range(6):
        s.column(-7.5+i*3.0,-D2+0.55,0.5,10.55,0.34)
    s.roof_gable(-8.8,8.8,-D2+0.1,-D2+3.2,11.15,13.4,axis='v',over=0.3)
    # Stage 2: openings/features
    for i in range(17):
        t=(i+0.5)/17
        s.win(Sf,t,1.15,4.5,7.0); s.win(Sf,t,1.15,7.9,10.35)
        if i!=8: s.win(Sf,t,1.15,1.15,3.55)
    s.win(Sf,0.5,2.0,0.35,3.3,'door'); s.win(Sf,0.5,1.7,3.35,4.15,'disc')
    for side in (Ef,Wf):
        for i in range(7):
            t=0.08+i*0.09
            s.win(side,t,1.1,1.2,3.5); s.win(side,t,1.1,4.5,7.0); s.win(side,t,1.1,7.9,10.35)
    for u in (-18,-6,6,18):
        s.dormer(u,-D2+4.0,'S',10.75,w=1.5,h=1.7,depth=1.8)
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2+2.6,-D2+15.5,10.72,11.0,mat='trim',off=0.1)
    s.band(-W2,W2,-D2+2.6,-D2+15.5,0.0,0.75,mat='accent',off=0.08)
    s.win(Sf,0.845,0.85,2.0,2.85,'disc')
    s.steps(Sf,0.5,w=4.2,top=0.55,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 14.6m from nomination form, storey count and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Text PDF embedded photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
