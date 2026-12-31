#!/usr/bin/env python3
"""Staker, Alma, House (81 E. 300 South, Mount Pleasant).
Evidence: Adobe temple-form/upright-and-wing house facing south: central 1.5-story gabled unit two rooms deep flanked by one-story side wings, symmetrical massing/piercing, shallow gables pedimented returns, moulded cornice wide frieze, front porches on side wings with milled posts, rear T/granary omitted. Photos p.1 viewed (central gable + wing).
MATCH: Score 37.5, dist 2.5 m, 146 m2, margin 12; accepted. Trace 15.5x11 m fits temple+ wings.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="79002509"; NAME='Staker, Alma, House'; GERS="5b0e9ddb-1b3e-4740-b1e0-e396a3fae8d8"
ANG=0; EAVE=4.5; TOTAL=7.3
WALL=[0.72, 0.57, 0.41, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-111.45382, 39.5426285)
FOOTPRINTS=[
 {'gersId': '5b0e9ddb-1b3e-4740-b1e0-e396a3fae8d8', 'version': 2, 'outline': [[-111.4538456, 39.5426372], [-111.4538953, 39.5426381], [-111.4538972, 39.5425773], [-111.4537203, 39.5425739], [-111.4537172, 39.542671], [-111.4538444, 39.5426735], [-111.4538456, 39.5426372]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000be5b6ace0bdd5bc0e8cbc12275c54340b853df9e0cdd5bc023884e2a75c54340be6fd7a60cdd5bc0a786472c73c543400182dec009dd5bc0e314c20f73c543407ee8ddb309dd5bc06abe4a3e76c5434041de61c90bdd5bc0f373435376c54340be5b6ace0bdd5bc0e8cbc12275c54340",-111.45382,39.5426285)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
_loc=[(x,y) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def WIN(side,ts,w,h0,h1,kind="rect",r=None):
        x0,x1,y0,y1=r if r is not None else R
        seg={'S':((x0,y0),(x1,y0)),'N':((x1,y1),(x0,y1)),'E':((x1,y0),(x1,y1)),'W':((x0,y1),(x0,y0))}[side]
        W(seg,ts,w,h0,h1,kind)
    def PORCH(side,depth,deck,roofh,cols=4,span=(0.06,0.94),r=None):
        # open porch: deck + slender columns + thin roof slab, never a solid block
        x0,x1,y0,y1=r if r is not None else R
        if side in 'SN':
            a=x0+span[0]*(x1-x0); b=x0+span[1]*(x1-x0)
            py0,py1=(y0-depth,y0) if side=='S' else (y1,y1+depth)
            s.box(a,b,py0,py1,0,deck,mat='trim')
            s.box(a-0.18,b+0.18,py0-0.18,py1+0.18,roofh,roofh+0.24,mat='roof')
            edge=py0+0.18 if side=='S' else py1-0.18
            for i in range(cols): s.column(a+(b-a)*(i/(cols-1) if cols>1 else 0.5),edge,deck,roofh,0.11)
        else:
            a=y0+span[0]*(y1-y0); b=y0+span[1]*(y1-y0)
            px0,px1=(x0-depth,x0) if side=='W' else (x1,x1+depth)
            s.box(px0,px1,a,b,0,deck,mat='trim')
            s.box(px0-0.18,px1+0.18,a-0.18,b+0.18,roofh,roofh+0.24,mat='roof')
            edge=px0+0.18 if side=='W' else px1-0.18
            for i in range(cols): s.column(edge,a+(b-a)*(i/(cols-1) if cols>1 else 0.5),deck,roofh,0.11)
    def CHIM(u,v,h0,h1,w=0.75):
        s.chimney(u,v,h0,h1,w)  # seated: h0 below ridge/eave line it pierces
    # Stage 1: footprint lock + massing
    R=(CU-3.1,CU+3.1,CV-5.0,CV+5.0)  # central temple unit, gable south
    s.box(CU-7.2,CU+7.2,R[2]-0.2,R[3]+0.2,0,0.5,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.5,4.5); s.roof_gable(R[0],R[1],R[2],R[3],4.5,7.3,axis='v',over=0.4)
    for X in ((CU-7.2,R[0]),(R[1],CU+7.2)):
        s.walls(X[0],X[1],CV-4.2,CV+3.4,0.5,3.4); s.roof_gable(X[0],X[1],CV-4.2,CV+3.4,3.4,5.2,axis='u',over=0.35)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('S',[0.5],1.25,0.5,3.2,'door'); WIN('S',[0.2,0.8],1.0,1.2,3.35); WIN('S',[0.5],0.95,4.85,6.15)
    W(((CU-7.2,CV-4.2),(R[0],CV-4.2)),[0.5],1.05,1.15,3.15); W(((R[1],CV-4.2),(CU+7.2,CV-4.2)),[0.5],1.05,1.15,3.15)
    WIN('W',[0.5],1.0,1.15,3.15,r=(CU-7.2,R[0],CV-4.2,CV+3.4)); WIN('E',[0.5],1.0,1.15,3.15,r=(R[1],CU+7.2,CV-4.2,CV+3.4))
    WIN('N',[0.3,0.7],1.0,1.2,3.3)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('S',1.8,0.5,3.15,cols=3,span=(0.08,0.92),r=(CU-7.2,R[0],CV-4.2,CV+3.4))
    PORCH('S',1.8,0.5,3.15,cols=3,span=(0.08,0.92),r=(R[1],CU+7.2,CV-4.2,CV+3.4))
    s.band(R[0],R[1],R[2],R[3],4.16,4.52,mat='trim',off=0.13)
    CHIM(CU,CV+2.6,5.8,7.9,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Central eave 4.5 m ridge 7.3 m; wings eave 3.4 m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
