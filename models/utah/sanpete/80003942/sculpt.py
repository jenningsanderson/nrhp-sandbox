#!/usr/bin/env python3
"""Greaves-Deakin House (118 S. Main St., Ephraim).
Evidence: Two-story stone modified-temple house, T plan: central gable axis 2.5 stories with frame segmented bay first floor, gingerbread bargeboards + finial, two-story side wing 2/2 piercing upper openings breaking eaves with gablets, hipped porch over side front door, pedimented window heads. Photos p.1 viewed (gable front, bay, porch).
MATCH: Score 90, point-in-footprint, 222 m2, margin 70; accepted. Trace 17x13 m fits T plan.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="80003942"; NAME='Greaves-Deakin House'; GERS="290a7453-780f-48cb-9572-d50a5c568fc4"
ANG=0; EAVE=6.4; TOTAL=9.8
WALL=[0.82, 0.76, 0.63, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-111.587561, 39.357644)
FOOTPRINTS=[
 {'gersId': '290a7453-780f-48cb-9572-d50a5c568fc4', 'version': 3, 'outline': [[-111.58766, 39.357585], [-111.587462, 39.357585], [-111.587462, 39.357703], [-111.58766, 39.357703], [-111.58766, 39.357585]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b64ab0389ce55bc024456458c5ad4340236937fa98e55bc024456458c5ad4340236937fa98e55bc02e573f36c9ad4340b64ab0389ce55bc02e573f36c9ad4340b64ab0389ce55bc024456458c5ad4340",-111.587561,39.357644)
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
    R=(CU-4.2,CU+2.8,CV-5.8,CV+5.8)  # central gable axis
    s.box(CU-8.0,CU+8.0,R[2]-0.2,R[3]+0.2,0,0.6,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.6,6.8); s.roof_gable(R[0],R[1],R[2],R[3],6.8,9.8,axis='v',over=0.5)
    WING=(R[1],CU+8.0,CV-4.8,CV+4.8); s.walls(WING[0],WING[1],WING[2],WING[3],0.6,6.4)
    s.roof_gable(WING[0],WING[1],WING[2],WING[3],6.4,9.0,axis='u',over=0.45)
    s.cyl(CU-0.7,R[2]-0.55,1.75,0.6,3.9,mat='wall',seg=6)  # segmented frame bay, south front
    s.cone(CU-0.7,R[2]-0.55,2.05,3.9,5.0,seg=6)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    W(((CU-2.45,R[2]-1.55),(CU+1.05,R[2]-1.55)),[0.5],1.7,1.25,3.65)
    WIN('S',[0.5],1.05,4.75,7.15); WIN('S',[0.5],0.85,7.75,8.95)
    WIN('S',[0.3,0.7],1.1,1.3,3.9,r=WING); WIN('S',[0.3,0.7],1.05,4.65,7.05,r=WING)
    WIN('E',[0.5],1.25,0.6,3.6,'door',r=WING); WIN('N',[0.3,0.7],1.05,1.3,3.9,r=WING)
    WIN('W',[0.3,0.7],1.05,1.3,3.9); WIN('W',[0.3,0.7],1.0,4.7,6.9)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('E',1.9,0.6,3.9,cols=4,span=(0.3,0.72),r=WING)
    for t in (0.3,0.7):  # gablets where upper wing openings break eave
        u=WING[0]+t*(WING[1]-WING[0]); s.walls(u-0.95,u+0.95,WING[2]-0.1,WING[2]+1.3,6.2,7.25)
        s.roof_gable(u-0.95,u+0.95,WING[2]-0.1,WING[2]+1.3,7.25,8.35,axis='v',over=0.16)
    s.cyl(CU-0.7,R[2]-0.2,0.14,9.55,10.55,mat='trim',seg=8)  # gable finial
    CHIM(CU+1.2,CV+2.8,7.8,10.2,0.8); CHIM(CU+5.4,CV,7.4,9.6,0.75)
    s.band(WING[0],WING[1],WING[2],WING[3],6.05,6.42,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Side eave 6.4 m, central gable ridge 9.8 m 2.5-story.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
