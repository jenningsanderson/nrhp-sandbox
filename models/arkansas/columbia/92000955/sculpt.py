#!/usr/bin/env python3
"""Couch--Marshall House (92000955), 505 W. Monroe St., Magnolia.
Evidence: Couch-Marshall House: two-storey wood-frame Plain Traditional/Queen Anne Revival, irregular rambling plan from Greek Revival cottage, combination hipped/gable composition-shingle roof, weatherboard + novelty siding, brick piers infilled concrete block, four brick chimney flues, north shed-roof wrap-around porch with turned posts and four-sided NE hipped projection, tall steep wall dormers north/east, 1/1 sash, c.1920 Craftsman SE addition with 3/1 window banks. Section 7 + embedded porch/window photos viewed.
MATCH: Point-in-footprint strip e396dd24 (90.0, 94.4m2, 20.2x5.4m) plus parallel south strip f22fc709 (30.3, 9.7m, 51.9m2) are ML-split fragments of one house; combined bbox 20.2x16.3m used, primary GERS e396dd24. Identity_held/footprint split flagged; west 206.9m2 neighbour rejected as separate house.
Frame: u at 0deg from east, W=20.2m D=16.2m from footprint bbox; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92000955"; NAME="Couch--Marshall House"; GERS="e396dd24-9f42-437f-965e-34a799b0fa51"
ANG=0; EAVE=6.9; TOTAL=9.8; W=20.2; D=16.2
WALL=[0.87, 0.84, 0.76, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.18, 0.22, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-93.2449695,33.26561289)
FOOTPRINTS=[{'gersId': 'e396dd24-9f42-437f-965e-34a799b0fa51', 'version': 4, 'outline': [[-93.2448472, 33.265682], [-93.2450625, 33.2656881], [-93.2450642, 33.2656455], [-93.2448489, 33.2656395], [-93.2448472, 33.265682]]}, {'gersId': 'f22fc709-37f2-4dfc-a79d-917674a17a6c', 'version': 4, 'outline': [[-93.2449142, 33.2655784], [-93.2450508, 33.2655825], [-93.2450524, 33.2655456], [-93.2449158, 33.2655415], [-93.2449142, 33.2655784]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000019219793ab4f57c0649126de01a2404077be9f1aaf4f57c0db37521102a24040e81ac121af4f57c02f6af7ab00a240408a7db89aab4f57c04d83a27900a2404019219793ab4f57c0649126de01a24040",-93.2449695,33.26561289)
_T0,_th=uv_transform(ANG)
def T(u,v):
    return _T0(u+1.28,v+0.21)
W2=W/2; D2=D/2
Nf=((-W2,D2),(W2,D2)); Sf=((W2,-D2),(-W2,-D2)); Ef=((W2,-D2),(W2,D2)); Wf=((-W2,D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+3.0,W2-1.2,-D2+1.0,-D2+9.2,0,EAVE)
    s.roof_hip(-W2+3.0,W2-1.2,-D2+1.0,-D2+9.2,EAVE,TOTAL,inset=4.6,over=0.4)
    s.walls(-W2+0.8,W2-4.2,-D2+9.2,D2-2.4,0,EAVE)
    s.roof_gable(-W2+0.8,W2-4.2,-D2+9.2,D2-2.4,EAVE,9.5,axis='u',over=0.4)
    s.walls(W2-5.2,W2-0.4,-D2+0.4,-D2+5.6,0,3.4)
    s.roof_gable(W2-5.2,W2-0.4,-D2+0.4,-D2+5.6,3.4,5.0,axis='v',over=0.3)
    # Stage 2: openings/features
    for t in (0.22,0.42,0.66,0.86):
        s.win(Nf,t,1.15,1.1,3.25); s.win(Nf,t,1.15,4.2,6.35)
    s.win(Nf,0.55,1.3,0.3,3.0,'door')
    for side in (Ef,Wf):
        for t in (0.24,0.5,0.76):
            s.win(side,t,1.15,1.1,3.25); s.win(side,t,1.15,4.2,6.35)
    for t in (0.3,0.55,0.8):
        s.win(Sf,t,1.15,1.1,3.25); s.win(Sf,t,1.15,4.2,6.35)
    s.dormer(-3.5,D2-3.4,'N',6.1,w=1.6,h=2.0,depth=1.5)
    s.dormer(W2-2.6,2.5,'E',6.1,w=1.6,h=2.0,depth=1.5)
    # Stage 3: materials/refinement
    s.box(-W2+0.2,W2-0.2,D2-2.55,D2+0.15,3.35,3.62,mat='roof')
    s.box(W2-1.35,W2+0.15,-D2+5.5,D2-0.4,3.35,3.62,mat='roof')
    for u in (-8.6,-5.6,-2.6,0.4,3.4,6.4,9.2):
        s.column(u,D2-0.35,0.3,3.35,0.13)
    for u,v in ((-6,2.5),(0,-3.5),(5.5,0.5),(-2,-6.0)):
        s.chimney(u,v,7.2,9.9,0.72)
    s.steps(Nf,0.55,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.9m/total 9.8m from nomination form, storey count and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Text PDF embedded photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
