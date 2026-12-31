#!/usr/bin/env python3
"""Cox Family Big House Complex (98 North 100 West, Manti).
Evidence: Cox Family Big House: footprint 40x32 ft wide ends W/E, raised basement stone foundation, large attic nearly three stories, oolite limestone coursed rubble, dressed lintels/sills/water table, west intended facade, four wives' quarters each with outside entrance, fireplaces N/S walls, Greek Revival/Late Victorian. NPS Text/Photos PDFs not digitized (placeholder); Utah SHPO nomination PDF via search read for Section 7 summary (secondary/SHPO, labelled).
MATCH: Assumptive identity held: nearest 8.9 m, score 31.1, 133 m2 vs documented 40x32 ft=119 m2; other candidates 98/88 m2 fragments rejected by size. Trace bbox 10.6x13.1 m rotated vs documented wide ends - orientation inference labelled.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="100005176"; NAME='Cox Family Big House Complex'; GERS="c053f9a7-e07c-43b6-bc31-30cd3d67dfbc"
ANG=0; EAVE=7.4; TOTAL=10.2
WALL=[0.82, 0.76, 0.63, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-111.6385772, 39.266671375)
FOOTPRINTS=[
 {'gersId': 'c053f9a7-e07c-43b6-bc31-30cd3d67dfbc', 'version': 1, 'outline': [[-111.6385157, 39.2667285], [-111.6386357, 39.2667304], [-111.6386387, 39.2666143], [-111.6385187, 39.2666123], [-111.6385157, 39.2667285]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e25ef470dde85bc0a034d42824a24340b7634568dfe85bc0ac6cc43824a24340709dda74dfe85bc0ae92d96a20a243409b98897ddde85bc00d9b125a20a24340e25ef470dde85bc0a034d42824a24340",-111.6385772,39.266671375)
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
    R=(CU-5.1,CU+5.1,CV-6.3,CV+6.3)
    s.box(R[0]-0.3,R[1]+0.3,R[2]-0.3,R[3]+0.3,0,1.15,mat='trim')  # raised basement
    s.walls(R[0],R[1],R[2],R[3],1.15,7.4); s.roof_gable(R[0],R[1],R[2],R[3],7.4,10.2,axis='v',over=0.45)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    for side in ('W','E'):
        WIN(side,[0.28,0.72],1.2,1.15,3.85,'door'); WIN(side,[0.5],1.05,1.7,3.9)
        WIN(side,[0.22,0.5,0.78],1.0,4.55,6.75); WIN(side,[0.5],0.9,8.05,9.35)
    WIN('N',[0.3,0.7],1.0,1.7,3.9); WIN('S',[0.3,0.7],1.0,1.7,3.9)
    WIN('N',[0.3,0.7],1.0,4.55,6.75); WIN('S',[0.3,0.7],1.0,4.55,6.75)
    WIN('W',[0.25,0.75],0.85,0.35,1.05); WIN('E',[0.25,0.75],0.85,0.35,1.05)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    s.band(R[0],R[1],R[2],R[3],1.12,1.42,mat='trim',off=0.12)  # water table
    s.band(R[0],R[1],R[2],R[3],7.05,7.42,mat='trim',off=0.12)
    CHIM(CU,R[2]+0.55,7.8,10.75,0.72); CHIM(CU,R[3]-0.55,7.8,10.75,0.72)
    s.steps(((R[0],CV-3.2),(R[0],CV+3.2)),0.28,w=1.8,top=1.15,n=5)

    # Stage 5: four wives' entrances read (hoods/steps), dressed lintels, attic dormers, basement emphasis
    for side in ('W','E'):
        for t in (0.28,0.72):
            v=R[2]+t*(R[3]-R[2]); u=R[0] if side=='W' else R[1]; sgn=-1 if side=='W' else 1
            s.box(min(u,u+sgn*1.1),max(u,u+sgn*1.1),v-0.95,v+0.95,3.92,4.14,mat='roof')  # entrance hood
            for dv in (-0.8,0.8): s.column(u+sgn*0.95,v+dv,1.15,3.92,0.09)
            s.steps(((u,v-0.9),(u,v+0.9)),0.5,w=1.7,top=1.15,n=4)
    for side in ('W','E'):
        for t in (0.22,0.5,0.78):
            v=R[2]+t*(R[3]-R[2]); u=R[0]-0.06 if side=='W' else R[1]+0.06
            s.box(u-0.08,u+0.08,v-0.68,v+0.68,6.78,7.02,mat='trim')  # dressed lintel
    s.dormer(R[0]+2.6,CV-3.4,'W',7.55,w=1.15,h=1.5,depth=1.5)
    s.dormer(R[1]-2.6,CV+3.4,'E',7.55,w=1.15,h=1.5,depth=1.5)
    s.band(R[0],R[1],R[2],R[3],0.55,0.85,mat='wall',off=0.16)  # raised-basement stone course
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4 m raised basement+2 floors, ridge 10.2 m large attic nearly 3 stories.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
