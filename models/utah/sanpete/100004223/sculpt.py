#!/usr/bin/env python3
"""Pectol-Works House (96 West 400 North, Manti).
Evidence: 1.5-story stone temple-form wing 20x31 ft, narrow gable end south to 400 North, symmetrical facade central door flanked by windows, two upper gable windows, wide cornice returns, pedimented headers; adobe cross wing east 16x12 ft set back, door+window south, chimney east end; lean-to north. Photos PDF not digitized; Text Section 7 read.
MATCH: Score 90, point-in-footprint, 103 m2, margin 69.6; accepted. Duplicate-GERS claim by 77001315 rejected there (wrong nomination address, true Patten site a block south); this GERS is Pectol-Works.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="100004223"; NAME='Pectol-Works House'; GERS="32e4b16f-10a2-4558-bbc7-1486c9975b04"
ANG=0; EAVE=3.9; TOTAL=6.4
WALL=[0.82, 0.76, 0.63, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-111.63859144166666, 39.27149919166667)
FOOTPRINTS=[
 {'gersId': '32e4b16f-10a2-4558-bbc7-1486c9975b04', 'version': 1, 'outline': [[-111.638624, 39.2715109], [-111.6386448, 39.2715111], [-111.6386453, 39.2714754], [-111.6386198, 39.2714752], [-111.6386202, 39.2714398], [-111.6385029, 39.2714388], [-111.6385018, 39.2715204], [-111.6385599, 39.2715208], [-111.6385598, 39.2715288], [-111.6385974, 39.2715291], [-111.6385975, 39.2715199], [-111.6386239, 39.2715201], [-111.638624, 39.2715109]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000349c3237dfe85bc0f70082dec0a24340ab70708edfe85bc020802fe0c0a243409f4f8990dfe85bc09255b6b4bfa24340ffe49425dfe85bc068d608b3bfa2434029644227dfe85bc099ea138abea24340ad79443bdde85bc0c86eb081bea24340fa5ba736dde85bc03219332ec1a243405fc2572adee85bc085178e31c1a243409462ec29dee85bc008f6a974c1a24340e113a1c7dee85bc0c7342e77c1a24340ac730cc8dee85bc04a5b012ac1a243406a3cc736dfe85bc073daae2bc1a24340349c3237dfe85bc0f70082dec0a24340",-111.63859144166666,39.27149919166667)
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
    R=(CU-5.6,CU+0.6,CV-4.7,CV+4.7)  # stone temple wing, gable south
    s.box(R[0]-0.2,R[1]+0.2,R[2]-0.2,R[3]+0.2,0,0.45,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.45,3.9); s.roof_gable(R[0],R[1],R[2],R[3],3.9,6.4,axis='v',over=0.4)
    X=(CU+0.6,CU+5.5,CV-3.2,CV+1.6)  # adobe cross wing east
    s.walls(X[0],X[1],X[2],X[3],0.45,3.4); s.roof_gable(X[0],X[1],X[2],X[3],3.4,5.3,axis='u',over=0.35)
    s.walls(CU-4.6,CU+0.4,R[3],R[3]+2.2,0.45,2.9); s.roof_shed_v(CU-4.6,CU+0.4,R[3],R[3]+2.2,3.5,2.9)  # north lean-to
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('S',[0.5],1.2,0.45,3.0,'door'); WIN('S',[0.18,0.82],1.0,1.15,3.15); WIN('S',[0.32,0.68],0.8,4.35,5.55)
    WIN('N',[0.32,0.68],0.8,4.35,5.55); WIN('W',[0.72],1.0,1.15,3.1); WIN('W',[0.88],1.05,0.45,2.95,'door')
    WIN('S',[0.3],1.1,0.45,2.9,'door',r=X); WIN('S',[0.72],1.0,1.1,3.0,r=X); WIN('E',[0.5],1.0,1.1,3.0,r=X)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    s.band(R[0],R[1],R[2],R[3],3.58,3.92,mat='trim',off=0.13)  # Greek Revival cornice returns read
    CHIM(R[0]+0.45,CV-2.2,3.4,6.7,0.75); CHIM(X[1]-0.45,CV-0.8,3.2,5.8,0.7)
    s.steps(((R[0],R[2]),(R[1],R[2])),0.5,w=1.8,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9 m, temple gable ridge 6.4 m (1.5-story, 20 ft gable width).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
