#!/usr/bin/env python3
"""Ephraim United Order Cooperative Building (Main and 1st North Sts., Ephraim).
Evidence: Two-story oolite limestone co-op store 1871-72, gable front with arched lunette/sign panel, storefront below, second-floor hall windows, long side elevation with regular upper windows + lower openings, beehive/name signage (lettering not modelled). Photos p.1 viewed (corner, gable front + long side).
MATCH: Score 90, point-in-footprint, 365 m2, margin 71; accepted. Trace 32.4x12.3 m; store modelled as long two-story block inset, rear additions omitted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="73001862"; NAME='Ephraim United Order Cooperative Building'; GERS="b7b7a830-56e9-4513-b97f-aa5c8ec69acf"
ANG=0; EAVE=7.4; TOTAL=10.4
WALL=[0.82, 0.76, 0.63, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-111.5867164875, 39.36138555)
FOOTPRINTS=[
 {'gersId': 'b7b7a830-56e9-4513-b97f-aa5c8ec69acf', 'version': 1, 'outline': [[-111.5866851, 39.3614425], [-111.5869326, 39.3614416], [-111.5869319, 39.3613314], [-111.5866923, 39.3613323], [-111.5866923, 39.3613403], [-111.5865561, 39.3613408], [-111.5865566, 39.361428], [-111.586685, 39.3614275], [-111.5866851, 39.3614425]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003b63a93f8ce55bc0377172bf43ae4340337dc04d90e55bc0fbb4e5b743ae4340aaded04a90e55bc04a02791b40ae43402954dc5d8ce55bc086be052340ae43402954dc5d8ce55bc0099d216640ae43403cb198228ae55bc0f15a536a40ae43403090b1248ae55bc0e9edcf4543ae434071033e3f8ce55bc001309e4143ae43403b63a93f8ce55bc0377172bf43ae4340",-111.5867164875,39.36138555)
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
    R=(CU-14.5,CU+14.5,CV-5.4,CV+5.4)
    s.box(R[0]-0.25,R[1]+0.25,R[2]-0.25,R[3]+0.25,0,0.6,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.6,7.4); s.roof_gable(R[0],R[1],R[2],R[3],7.4,10.4,axis='u',over=0.5)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('E',[0.5],2.0,0.6,3.7,'door'); WIN('E',[0.18,0.82],2.3,0.85,3.6); WIN('E',[0.2,0.5,0.8],1.15,4.55,6.9)
    WIN('E',[0.5],2.5,7.85,9.35,'arch')  # lunette in gable
    for i in range(8):
        t=0.09+i*0.117; WIN('S',[t],1.15,4.55,6.9); WIN('N',[t],1.15,4.55,6.9)
        if i%2==0: WIN('S',[t],1.35,0.95,3.6)
    WIN('W',[0.35,0.65],1.1,4.55,6.9)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    s.band(R[0],R[1],R[2],R[3],3.95,4.3,mat='trim',off=0.12); s.band(R[0],R[1],R[2],R[3],7.05,7.42,mat='trim',off=0.14)
    s.box(R[1],R[1]+0.16,CV-3.4,CV+3.4,3.95,4.85,mat='trim')  # sign panel, lettering omitted
    s.win(((R[1],CV-1.1),(R[1],CV+1.1)),0.5,1.35,5.15,6.55,'disc')  # beehive medallion read
    PORCH('S',1.7,0.6,3.75,cols=8,span=(0.55,0.97))
    CHIM(R[0]+3.0,CV,8.6,11.0,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4 m two-story, gable ridge 10.4 m from photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
