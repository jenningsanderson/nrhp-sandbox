#!/usr/bin/env python3
"""Tuttle-Folsom House (195 W. 300 North, Manti).
Evidence: Stone house built three stages pre-1890: original 1.5-story gabled south section, west front symmetrical central door flanked 6/6 windows, smaller 6/3 upper windows cutting cornice, old front porch with posts/brackets, later stone sections north/east, chimney north end. Photos p.1 viewed (gable front + porch ell).
MATCH: Score 90, point-in-footprint, 337 m2, margin 74; accepted. Trace 16.7x20.9 m includes all stages; modelled as stepped stone volumes inset.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="77001316"; NAME='Tuttle-Folsom House'; GERS="7d0f71be-1b1e-406d-a8f4-f1a8a2169f76"
ANG=0; EAVE=4.3; TOTAL=6.9
WALL=[0.82, 0.76, 0.63, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-111.6405244, 39.2694681)
FOOTPRINTS=[
 {'gersId': '7d0f71be-1b1e-406d-a8f4-f1a8a2169f76', 'version': 1, 'outline': [[-111.6404274, 39.26956], [-111.6406171, 39.2695626], [-111.6406214, 39.2693762], [-111.6404317, 39.2693736], [-111.6404274, 39.26956]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000969d34c3fce85bc0a6272cf180a243408970dddeffe85bc0c49cfb0681a243408987e6f0ffe85bc00fa958eb7aa2434096b43dd5fce85bc0f13389d57aa24340969d34c3fce85bc0a6272cf180a24340",-111.6405244,39.2694681)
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
    R=(CU-7.4,CU+1.6,CV-6.2,CV+3.4)  # original south section, front west
    s.box(R[0]-0.25,R[1]+0.25,R[2]-0.25,R[3]+0.25,0,0.55,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.55,4.3); s.roof_gable(R[0],R[1],R[2],R[3],4.3,6.9,axis='u',over=0.4)
    N=(CU-6.6,CU+4.8,CV+3.4,CV+9.4); s.walls(N[0],N[1],N[2],N[3],0.55,3.75)
    s.roof_gable(N[0],N[1],N[2],N[3],3.75,5.85,axis='u',over=0.4)  # later north section lower
    E=(CU+1.6,CU+7.2,CV-4.6,CV+3.4); s.walls(E[0],E[1],E[2],E[3],0.55,3.4)
    s.roof_gable(E[0],E[1],E[2],E[3],3.4,5.35,axis='v',over=0.35)  # later east section lowest
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('W',[0.5],1.25,0.55,3.3,'door'); WIN('W',[0.2,0.8],1.1,1.2,3.5); WIN('W',[0.2,0.8],0.95,3.85,4.95)
    WIN('S',[0.5],1.1,1.2,3.5); WIN('S',[0.5],0.9,4.4,5.6)
    WIN('W',[0.3,0.7],1.05,1.2,3.4,r=N); WIN('N',[0.3,0.7],1.05,1.2,3.4,r=N)
    WIN('E',[0.3,0.7],1.05,1.15,3.3,r=E); WIN('S',[0.5],1.1,0.55,3.1,'door',r=E)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('W',2.0,0.55,3.45,cols=5,span=(0.06,0.94))
    s.brackets(((R[0]-1.95,R[3]-0.4),(R[0]-1.95,R[2]+0.4)),3.42,n=7)
    CHIM(CU-1.0,CV+8.7,4.7,6.7,0.62); CHIM(CU-2.8,CV-1.4,5.4,7.25,0.6)
    s.band(R[0],R[1],R[2],R[3],3.98,4.32,mat='trim',off=0.11)

    # Stage 5: west facade clarity - lintels, upper 6/3 windows cutting cornice, porch posts/rail, stage bands
    for t in (0.2,0.5,0.8):
        v=R[2]+t*(R[3]-R[2]); s.box(R[0]-0.16,R[0]+0.02,v-0.72,v+0.72,3.52,3.78,mat='trim')
    WIN('W',[0.5],0.85,3.85,4.95)
    s.rail(((R[0]-1.95,R[2]+0.7),(R[0]-1.95,R[3]-0.7)),0.95,1.8,n=13)
    s.band(N[0],N[1],N[2],N[3],3.45,3.78,mat='trim',off=0.1)
    s.band(E[0],E[1],E[2],E[3],3.12,3.42,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.3 m original 1.5-story, ridge 6.9 m; later sections lower.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
