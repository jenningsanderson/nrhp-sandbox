#!/usr/bin/env python3
"""Seeley, William Stuart, House (150 S. State St., Mt. Pleasant).
Evidence: c.1861 Seeley House, 2-story central-passage adobe stuccoed, rubble foundation, symmetrical east facade central doors both levels flanked by 2 windows each side/level, 2-over-2 sash, gable roof Greek Revival, 1.5-story rear wing west from north end, Greek Revival trim. Photo p.1 viewed.
MATCH: Score 90 point-in 216 m2 margin 56.5; accepted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="92000894"; NAME='Seeley, William Stuart, House'; GERS="8d225a4c-3c64-4d8d-b274-41c7ebded09d"
ANG=0; EAVE=6.8; TOTAL=9.4
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-111.4557635, 39.5446135)
FOOTPRINTS=[
 {'gersId': '8d225a4c-3c64-4d8d-b274-41c7ebded09d', 'version': 2, 'outline': [[-111.455663, 39.544557], [-111.455663, 39.54467], [-111.455864, 39.54467], [-111.455864, 39.544557], [-111.455663, 39.544557]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d3bf249529dd5bc068e7340bb4c54340d3bf249529dd5bc0618e1ebfb7c543401fdb32e02cdd5bc0618e1ebfb7c543401fdb32e02cdd5bc068e7340bb4c54340d3bf249529dd5bc068e7340bb4c54340",-111.4557635,39.5446135)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])  # <=2.2 m wall/opening panels: bay rhythm, no single-quad mis-sort
_loc=[(x,y) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def F(fx0,fx1,fy0,fy1): return (U0+fx0*Wd,U0+fx1*Wd,V0+fy0*Dp,V0+fy1*Dp)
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
    R=F(.36,.96,.06,.94); s.box(U0,U1,V0,V1,0,.6,mat='trim'); s.walls(*R,.6,6.8); s.roof_gable(*R,6.8,9.4,axis='v',over=.5); RW=F(.04,.40,.52,.94); s.walls(*RW,.6,4.8); s.roof_gable(*RW,4.8,7.2,axis='u',over=.4)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('E',[.12,.30,.70,.88],1.05,1.3,3.9); WIN('E',[.5],1.15,.6,3.7,'door'); WIN('E',[.12,.30,.70,.88],1.0,4.6,6.5); WIN('E',[.5],1.05,4.6,6.5); WIN('N',[.4,.75],1.0,1.3,3.9); WIN('S',[.4,.75],1.0,1.3,3.9); WIN('W',[.35,.7],1.0,1.3,3.7,r=RW)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    s.band(*R,6.45,6.8,mat='trim',off=.1); PORCH('E',1.7,.6,3.9,cols=2,span=(.38,.62)); CHIM(CU+2.4,R[2]+.6,7.8,9.9,.8); CHIM(CU+2.4,R[3]-.6,7.8,9.9,.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8 m, total 9.4 m scaled from Section 7/photos vs footprint; Overture height 4.605299949645996 m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
