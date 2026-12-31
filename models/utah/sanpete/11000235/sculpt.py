#!/usr/bin/env python3
"""Poulsen--Hall House (90 S. 100 East, Manti).
Evidence: 1.5-story oolite limestone temple-form south wing c.1876 + one-story north single-cell wing, brick/stucco NW lean-to, wrap-around porch/balcony (1990s), rear dormer, dark asphalt shingles, corbelled brick chimney south wing, narrow raking cornices. Photos PDF not digitized; Text Section 7 read.
MATCH: Score 90 point-in-footprint but trace is fragment 49 m2, 8.2x6.6 m (south wing only); north wing/lean-to absent from trace. Identity held for footprint completeness; documented ell modelled extending north of fragment, flagged.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="11000235"; NAME='Poulsen--Hall House'; GERS="d9382c30-8b72-4090-8474-258795f48170"
ANG=0; EAVE=4.0; TOTAL=6.5
WALL=[0.82, 0.76, 0.63, 1]; ROOF=[0.23, 0.22, 0.21, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="ashlar"
ANCHOR=(-111.6362888, 39.264341325)
FOOTPRINTS=[
 {'gersId': 'd9382c30-8b72-4090-8474-258795f48170', 'version': 4, 'outline': [[-111.6362452, 39.2643115], [-111.6362415, 39.2643675], [-111.6363324, 39.2643711], [-111.6363361, 39.2643152], [-111.6362452, 39.2643115]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002b8fc93db8e85bc0753a90f5d4a14340e9b6442eb8e85bc0095053cbd6a14340a7d887abb9e85bc0f74086e9d6a14340e8b00cbbb9e85bc0f8ea9914d5a143402b8fc93db8e85bc0753a90f5d4a14340",-111.6362888,39.264341325)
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
    R=(CU-3.9,CU+3.9,CV-3.1,CV+3.1)  # south temple wing = trace fragment
    s.box(R[0]-0.2,R[1]+0.2,R[2]-0.2,R[3]+0.2,0,0.45,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.45,4.0); s.roof_gable(R[0],R[1],R[2],R[3],4.0,6.5,axis='v',over=0.4)
    N=(CU-3.4,CU+3.4,R[3],R[3]+5.6)  # one-story north wing, beyond fragment trace
    s.walls(N[0],N[1],N[2],N[3],0.45,3.5); s.roof_gable(N[0],N[1],N[2],N[3],3.5,5.6,axis='v',over=0.35)
    s.walls(N[0]-2.4,N[0],N[3]-3.2,N[3],0.45,2.9); s.roof_shed_u(N[0]-2.4,N[0],N[3]-3.2,N[3],2.9,3.6)  # NW lean-to
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('E',[0.5],1.2,0.45,3.0,'door'); WIN('E',[0.18,0.82],1.0,1.15,3.2); WIN('S',[0.3,0.7],1.0,1.15,3.2)
    WIN('S',[0.5],0.85,4.5,5.7); WIN('E',[0.3,0.7],1.0,1.15,3.1,r=N); WIN('N',[0.5],1.0,1.15,3.1,r=N)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('E',1.8,0.45,3.15,cols=5,span=(0.05,0.95),r=(R[0],R[1],R[2],N[3]))
    s.rail(((R[1]+1.75,R[2]+0.4),(R[1]+1.75,N[3]-0.4)),3.35,4.15,n=15)  # balcony rail over porch
    s.dormer(CU-2.2,CV+5.6,'W',3.9,w=1.1,h=1.35,depth=1.4)
    CHIM(CU,CV+1.8,5.2,6.95,0.6)
    s.band(R[0],R[1],R[2],R[3],3.68,4.02,mat='trim',off=0.1)

    # Stage 5: wrap porch around south front, balcony rail return, rear dormer read, raking trim
    PORCH('S',1.8,0.45,3.15,cols=5,span=(0.05,0.95))
    s.rail(((R[0]+0.4,R[2]-1.75),(R[1]+1.6,R[2]-1.75)),3.35,4.15,n=15)
    s.dormer(CU+2.2,CV+5.6,'E',3.9,w=1.1,h=1.35,depth=1.4)
    s.band(N[0],N[1],N[2],N[3],3.2,3.52,mat='trim',off=0.1)
    s.box(CU-0.55,CU+0.55,CV+1.25,CV+2.35,6.15,6.42,mat='trim')  # corbelled chimney band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.0 m south wing, ridge 6.5 m 1.5-story temple form.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
