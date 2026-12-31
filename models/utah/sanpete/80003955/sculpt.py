#!/usr/bin/env python3
"""Wheelock, Cyrus, House (200 E. 100 North, Mount Pleasant).
Evidence: 1.5-story adobe square-cabin house 18x15 ft faces west, gable roof, north-end stove chimney, symmetrical three-opening facade, exposed adobe, small lean-to rear + later one-story brick rear rooms + frame enclosure north. Photos p.1 viewed (front porch added, gable side).
MATCH: Score 36.6, dist 3.4 m, 159 m2, margin 9.3; accepted. Trace 14.3x11.7 m includes rear additions; cabin+rear rooms modelled inset, not filling trace.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="80003955"; NAME='Wheelock, Cyrus, House'; GERS="89a63620-a95d-4e07-849d-b694f5b80dcd"
ANG=0; EAVE=3.9; TOTAL=6.1
WALL=[0.72, 0.57, 0.41, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-111.45125555, 39.548501224999995)
FOOTPRINTS=[
 {'gersId': '89a63620-a95d-4e07-849d-b694f5b80dcd', 'version': 2, 'outline': [[-111.451172, 39.5484518], [-111.4511756, 39.5485541], [-111.4513391, 39.5485507], [-111.4513355, 39.5484483], [-111.451172, 39.5484518]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bd378600e0dc5bc0573728ab33c6434034b09f0fe0dc5bc019cb4f0537c64340fd7964bde2dc5bc05559cae836c6434086014baee2dc5bc0fd05cc8d33c64340bd378600e0dc5bc0573728ab33c64340",-111.45125555,39.548501224999995)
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
    R=(CU-6.2,CU-1.6,CV-2.7,CV+2.7)  # 18x15 ft cabin, faces west
    s.box(CU-6.6,CU+6.6,R[2]-0.2,R[3]+2.6,0,0.5,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.5,3.9); s.roof_gable(R[0],R[1],R[2],R[3],3.9,6.1,axis='u',over=0.38)
    REAR=(R[1],CU+5.2,CV-3.1,CV+3.1); s.walls(REAR[0],REAR[1],REAR[2],REAR[3],0.5,3.05,mat='roof')  # later brick rear rooms, lower/darker than adobe cabin
    s.roof_gable(REAR[0],REAR[1],REAR[2],REAR[3],3.05,4.7,axis='u',over=0.32)
    s.walls(CU+0.4,CU+5.2,CV+3.1,CV+5.3,0.5,2.9); s.roof_shed_v(CU+0.4,CU+5.2,CV+3.1,CV+5.3,3.6,2.9)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('W',[0.5],1.2,0.5,3.1,'door'); WIN('W',[0.18,0.82],1.0,1.2,3.3); WIN('W',[0.5],0.75,4.35,5.35)
    WIN('S',[0.5],1.0,1.2,3.25); WIN('N',[0.5],1.0,1.2,3.25)
    WIN('S',[0.3,0.7],1.0,1.15,3.05,r=REAR); WIN('E',[0.5],1.05,0.5,3.0,'door',r=REAR)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('W',2.0,0.5,3.35,cols=5,span=(0.05,0.95))
    CHIM(CU-3.9,R[3]-0.45,4.7,6.55,0.56)  # north stove chimney, reduced
    s.band(R[0],R[1],R[2],R[3],3.62,3.92,mat='trim',off=0.1)

    # Stage 5: cabin emphasis (lintels, porch rail, gable trim), frame enclosure read
    for t in (0.18,0.5,0.82):
        v=R[2]+t*(R[3]-R[2]); s.box(R[0]-0.16,R[0]+0.02,v-0.68,v+0.68,3.32,3.58,mat='trim')
    s.rail(((R[0]-1.95,R[2]+0.5),(R[0]-1.95,R[3]-0.5)),0.95,1.8,n=11)
    s.band(REAR[0],REAR[1],REAR[2],REAR[3],2.78,3.08,mat='trim',off=0.09)
    for u in (CU+1.2,CU+2.8,CU+4.4): s.box(u-0.09,u+0.09,CV+5.22,CV+5.4,0.5,2.9,mat='trim')  # frame enclosure posts
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9 m, ridge 6.1 m small square cabin.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
