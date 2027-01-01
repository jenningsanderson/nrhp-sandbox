#!/usr/bin/env python3
"""Hjort, Niels P., House (N. Main St., Fairview).
Evidence: 1.5-story oolite limestone modified temple-form: gable-facade two-room-deep central massing four front windows 2/2, 1.5-story side wing with three-opening facade + hipped porch classical columns, lean-to rear of wing, dormer on wing, internal chimney + wing fireplace. Photos p.1 viewed (stone gable + wing porch).
MATCH: Score 39.8, dist 0.2 m, 173 m2, margin 17.7; accepted. Trace 12.9x13.5 m fits T plan.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="80003946"; NAME='Hjort, Niels P., House'; GERS="f00a0d3a-412f-4141-966e-1896c945293b"
ANG=0; EAVE=4.4; TOTAL=7.2
WALL=[0.82, 0.76, 0.63, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="ashlar"
ANCHOR=(-111.4395515, 39.627729)
FOOTPRINTS=[
 {'gersId': 'f00a0d3a-412f-4141-966e-1896c945293b', 'version': 5, 'outline': [[-111.4396265, 39.62779], [-111.4396265, 39.627668], [-111.4394765, 39.627668], [-111.4394765, 39.62779], [-111.4396265, 39.62779]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001efd2fd722dc5bc0bf60376c5bd043401efd2fd722dc5bc0745fce6c57d0434013b70a6220dc5bc0745fce6c57d0434013b70a6220dc5bc0bf60376c5bd043401efd2fd722dc5bc0bf60376c5bd04340",-111.4395515,39.627729)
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
    R=(CU-6.0,CU+0.8,CV-4.6,CV+4.6)  # gable-facade central massing
    s.box(CU-6.4,CU+6.4,R[2]-0.2,R[3]+0.2,0,0.55,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.55,4.4); s.roof_gable(R[0],R[1],R[2],R[3],4.4,7.2,axis='u',over=0.42)
    WING=(R[1],CU+6.2,CV-4.0,CV+4.0); s.walls(WING[0],WING[1],WING[2],WING[3],0.55,4.1)
    s.roof_gable(WING[0],WING[1],WING[2],WING[3],4.1,6.5,axis='u',over=0.38)
    s.walls(WING[0]+0.6,WING[1]-0.6,WING[3],WING[3]+2.0,0.55,2.9)
    s.roof_shed_v(WING[0]+0.6,WING[1]-0.6,WING[3],WING[3]+2.0,3.7,2.9)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('W',[0.28,0.72],1.1,1.25,3.65); WIN('W',[0.28,0.72],1.0,4.85,6.25)
    WIN('S',[0.28],1.25,0.55,3.3,'door',r=WING); WIN('S',[0.55,0.82],1.05,1.25,3.55,r=WING)
    WIN('S',[0.3,0.7],1.05,1.25,3.6); WIN('N',[0.3,0.7],1.05,1.25,3.6); WIN('E',[0.5],1.0,1.25,3.5,r=WING)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('S',2.0,0.55,3.6,cols=5,span=(0.06,0.94),r=WING)
    s.dormer(CU+3.4,CV-3.1,'S',4.55,w=1.1,h=1.4,depth=1.45)
    CHIM(CU-2.4,CV,6.0,7.9,0.8); CHIM(WING[1]-0.7,CV,5.2,7.1,0.85)
    s.band(R[0],R[1],R[2],R[3],4.1,4.42,mat='trim',off=0.11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4 m, gable ridge 7.2 m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
