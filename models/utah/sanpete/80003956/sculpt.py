#!/usr/bin/env python3
"""Crawforth, Charles, Farmstead (SW of Spring City on Pigeon Hollow Rd., Spring City).
Evidence: 1884 oolite limestone 2-story I-house, hall-parlor, unusual 4-over-3 facade fenestration, pedimented window heads, door transom, small brick gable-end stove chimneys, rear stone T wing; farmstead outbuildings not modelled. Photos p.1 distant view viewed.
MATCH: Score 90 point-in-footprint 116 m2 margin 71.4; accepted, house only of farmstead.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="80003956"; NAME='Crawforth, Charles, Farmstead'; GERS="c165541e-525e-4872-8da2-f0c40fb8b185"
ANG=0; EAVE=6.2; TOTAL=8.6
WALL=[0.87, 0.82, 0.7, 1]; ROOF=[0.3, 0.27, 0.25, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-111.51258048, 39.45450027)
FOOTPRINTS=[
 {'gersId': 'c165541e-525e-4872-8da2-f0c40fb8b185', 'version': 5, 'outline': [[-111.5125725, 39.4544969], [-111.5125185, 39.4544969], [-111.5125184, 39.4545589], [-111.5126505, 39.454559], [-111.5126505, 39.4544449], [-111.5125725, 39.454445], [-111.5125725, 39.4544969]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000000e15e3fccde05bc013d154f42cba43401406651acde05bc013d154f42cba43404aa6f919cde05bc089cd6cfc2eba4340ccf10a44cfe05bc01e8d43fd2eba4340ccf10a44cfe05bc0c0aa1f402bba43400e15e3fccde05bc0556af6402bba43400e15e3fccde05bc013d154f42cba4340",-111.51258048,39.45450027)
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
    R=F(.08,.92,.30,.96); s.box(U0,U1,V0+.2,V1,0,.55,mat='trim'); s.walls(*R,.55,6.2); s.roof_gable(*R,6.2,8.6,axis='u',over=.45); RW=F(.34,.66,.02,.32); s.walls(*RW,.55,4.6); s.roof_gable(*RW,4.6,6.4,axis='v',over=.35)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('N',[.18,.38,.62,.82],1.0,1.3,3.6); WIN('N',[.5],1.15,.55,3.3,'door'); WIN('N',[.28,.5,.72],1.0,4.2,5.9); WIN('E',[.35,.7],1.0,1.3,3.5); WIN('E',[.35,.7],1.0,4.2,5.9); WIN('W',[.35,.7],1.0,1.3,3.5); WIN('W',[.5],1.0,4.2,5.9); WIN('S',[.5],1.0,1.3,3.4,r=RW)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    s.band(*R,5.85,6.2,mat='trim',off=.1); CHIM(R[0]+.4,CV+.6,7.2,9.3,.65); CHIM(R[1]-.4,CV+.6,7.2,9.3,.65); s.steps(((R[0],R[3]),(R[1],R[3])),.5,w=2.0,top=.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2 m, total 8.6 m scaled from Section 7/photos vs footprint; Overture height 6.535377502441406 m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
