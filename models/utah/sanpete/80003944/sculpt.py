#!/usr/bin/env python3
"""Sorensen, Fredrick Christian, House (E. Center St., Ephraim).
Evidence: Adobe 1.5-story pair house, exceptionally long ~42 ft one-room-deep three-room-wide, gabled, rear lean-to, symmetrical facade three bays: outer single windows, central window-door-window cluster, internal ridge stove chimneys reflecting tripartite plan, pedimented heads, plastered. Photos p.1 viewed (long facade).
MATCH: Score 38.4, dist 1.6 m, 151 m2, margin 14.6; accepted. Trace bbox 11.5x13.4 m; 42 ft long axis modelled E-W inset (orientation from facade/photo).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="80003944"; NAME='Sorensen, Fredrick Christian, House'; GERS="aa758471-a585-4d10-b1b7-b2d9f8c25d1d"
ANG=0; EAVE=4.0; TOTAL=6.4
WALL=[0.7, 0.56, 0.43, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-111.58572145, 39.359510475)
FOOTPRINTS=[
 {'gersId': 'aa758471-a585-4d10-b1b7-b2d9f8c25d1d', 'version': 2, 'outline': [[-111.5857881, 39.3594509], [-111.5856564, 39.3594498], [-111.5856548, 39.3595701], [-111.5857865, 39.3595711], [-111.5857881, 39.3594509]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b4f85e8d7de55bc04602b27c02ae43405c2cfb647be55bc0e1c6777302ae4340b52f455e7be55bc04a0f9e6406ae43400dfca8867de55bc01a8b016d06ae4340b4f85e8d7de55bc04602b27c02ae4340",-111.58572145,39.359510475)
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
    R=(CU-6.4,CU+6.4,CV-3.4,CV+3.4)
    s.box(R[0]-0.2,R[1]+0.2,R[2]-0.2,R[3]+0.2,0,0.5,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.5,4.0); s.roof_gable(R[0],R[1],R[2],R[3],4.0,6.4,axis='u',over=0.4)
    s.walls(CU-4.8,CU+4.8,R[3],R[3]+1.7,0.5,2.75); s.roof_shed_v(CU-4.8,CU+4.8,R[3],R[3]+1.7,3.45,2.75)  # rear (north) lean-to, shrunk, off facade
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('S',[0.5],1.25,0.5,3.2,'door'); WIN('S',[0.36,0.64],1.0,1.2,3.45); WIN('S',[0.11,0.89],1.25,1.15,3.5)  # outer windows + central cluster
    WIN('N',[0.2,0.5,0.8],1.0,1.2,3.35); WIN('E',[0.5],1.0,1.2,3.4); WIN('W',[0.5],1.0,1.2,3.4)
    WIN('E',[0.5],0.8,4.5,5.6); WIN('W',[0.5],0.8,4.5,5.6)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    for u in (CU-4.2,CU,CU+4.2): CHIM(u,CV,5.2,6.95,0.56)  # tripartite ridge chimneys
    s.band(R[0],R[1],R[2],R[3],3.7,4.02,mat='trim',off=0.1)
    s.steps(((CU-1.6,R[2]),(CU+1.6,R[2])),0.5,w=1.8,top=0.5,n=3)

    # Stage 5: pedimented heads, cluster emphasis, lean-to windows (openings on its south wall)
    for t in (0.11,0.36,0.5,0.64,0.89):
        u=R[0]+t*(R[1]-R[0]); s.pyramid(u,R[2]-0.08,0.7,0.14,3.52,3.85,mat='trim')
    W(((CU+4.8,R[3]+1.7),(CU-4.8,R[3]+1.7)),[0.25,0.5,0.75],0.95,1.15,2.65)
    s.band(CU-4.8,CU+4.8,R[3],R[3]+1.7,2.5,2.78,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.0 m, ridge 6.4 m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
