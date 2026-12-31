#!/usr/bin/env python3
"""Stonington First Methodist--Episcopal Church (96000272), 48854 Co. Rd. X, Stonington, Colorado.
Evidence: Section7: Gothic Revival clapboard, concrete block foundation, steep front gable wood shingles, diamond/square shingle gables+tower, offset entrance gabled porch metal poles, pointed-arch windows 4 each east/west, square NE bell tower louvered pyramidal roof weathervane, rear beveled bay.
MATCH: score53.2 name dist8.1; 16.2x10.7m vs text 52x32ft=15.8x9.8m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -89.2deg, W=16.2m D=10.7m centred CU=-0.0 CV=0.0 (footprint extents); front facade W side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96000272"; NAME='Stonington First Methodist--Episcopal Church'; GERS="597ac87d-b227-4845-b548-ae55d4e1d022"
ANG=-89.2; EAVE=4.4; TOTAL=8.6; W=16.2; D=10.7; CU=-0.0; CV=0.0
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.75, 0.72, 0.66, 1]; TEXTURE="wood"
ANCHOR=(-102.1886444,37.294423625)
FOOTPRINTS=[
 {'gersId': '597ac87d-b227-4845-b548-ae55d4e1d022', 'version': 2, 'outline': [[-102.188706, 37.2944961], [-102.1887035, 37.2943499], [-102.1885828, 37.2943512], [-102.1885853, 37.2944973], [-102.188706, 37.2944961]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c6a354c2138c59c05826570cb2a542400249d8b7138c59c05a0aed41ada54240a4a597bd118c59c0e9c4d44cada54240680014c8118c59c052216816b2a54240c6a354c2138c59c05826570cb2a54240",-102.1886444,37.294423625)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Bk=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Lf=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Rt=((-W2+CU,-D2+CV),(W2+CU,-D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(CU-W2-0.4,CU-W2+3.4,CV+D2-3.6,CV+D2+0.4,0,8.2)
    s.pyramid(CU-W2+1.5,CV+D2-1.6,2.2,2.2,8.2,10.5)
    # STAGE2 openings/features
    s.win(F,0.68,1.7,0.4,3.3,'door')
    for t in (0.22,0.42):
        s.win(F,t,1.0,1.5,3.8,'gothic')
    s.win(F,0.5,0.9,5.6,7.2,'arch')
    for seg in (Lf,Rt):
        for t in (0.18,0.4,0.62,0.84):
            s.win(seg,t,1.0,1.5,3.9,'gothic')
    s.win(Bk,0.5,1.4,1.5,3.8,'gothic')
    # STAGE3 materials/refinement
    s.box(CU-W2-2.2,CU-W2,CV+0.6,CV+3.6,3.35,3.6,mat='roof')
    s.column(CU-W2-2.0,CV+0.9,0,3.35,0.07); s.column(CU-W2-2.0,CV+3.3,0,3.35,0.07)
    s.steps(F,0.68,w=2.2,top=0.45,n=3)
    s.cyl(CU+W2+0.5,CV,2.0,0,3.4,mat='wall',seg=6)
    s.cone(CU+W2+0.5,CV,2.3,3.4,4.6,seg=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m/total 8.6m ridge (tower 10.5m in model features) photo/text proportion; Overture 3.66m low.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
