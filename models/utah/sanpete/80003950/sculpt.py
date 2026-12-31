#!/usr/bin/env python3
"""Jolley, Francis Marion, House (Off U.S. 89, Manti).
Evidence: 1.5-story brick double-pen house 34 ft wide 18 ft deep, symmetrical facade window-door-window-window, four brick wall dormers over lower openings, cement lintels/sills, small adobe rear east T room, ridge chimney + north fireplace. Photos p.1 viewed (four dormer gables front).
MATCH: Assumptive identity held: nearest 15.6 m, score 24.4, 134 m2 vs documented ~57 m2+T (trace oversize/merged); house modelled at documented scale inset. Next candidates 32 m+ rejected.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="80003950"; NAME='Jolley, Francis Marion, House'; GERS="29bf683e-23ce-44ce-ad03-9fa9abf1e678"
ANG=0; EAVE=4.7; TOTAL=7.9
WALL=[0.66, 0.42, 0.34, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.633010875, 39.262281725)
FOOTPRINTS=[
 {'gersId': '29bf683e-23ce-44ce-ad03-9fa9abf1e678', 'version': 2, 'outline': [[-111.6329422, 39.2622304], [-111.6329388, 39.2623301], [-111.6330795, 39.262333], [-111.633083, 39.2622334], [-111.6329422, 39.2622304]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008850002082e85bc02d0208c490a14340a697bd1182e85bc0d220600894a143402711e15f84e85bc0aed4b32094a14340d4298f6e84e85bc09e7532dd90a143408850002082e85bc02d0208c490a14340",-111.633010875,39.262281725)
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
    R=(CU-5.2,CU+5.2,CV-2.8,CV+2.8)  # 34x18 ft
    s.box(CU-5.6,CU+5.6,R[2]-0.2,CV+6.4,0,0.55,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.55,4.7); s.roof_gable(R[0],R[1],R[2],R[3],4.7,7.9,axis='u',over=0.45)
    TAIL=(CU-2.6,CU+2.6,R[3],CV+6.2); s.walls(TAIL[0],TAIL[1],TAIL[2],TAIL[3],0.55,3.4,mat='trim')  # adobe rear T vs brick front
    s.roof_gable(TAIL[0],TAIL[1],TAIL[2],TAIL[3],3.4,5.4,axis='v',over=0.32)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('S',[0.38],1.25,0.55,3.35,'door'); WIN('S',[0.13,0.63,0.88],1.1,1.3,3.7)
    WIN('S',[0.13,0.38,0.63,0.88],1.0,5.0,6.85)
    WIN('N',[0.2,0.8],1.05,1.3,3.6); WIN('E',[0.5],1.0,1.3,3.6); WIN('W',[0.5],1.0,1.3,3.6)
    WIN('E',[0.5],1.0,1.2,3.15,r=TAIL)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    for t in (0.13,0.38,0.63,0.88):
        u=R[0]+t*(R[1]-R[0]); s.walls(u-1.05,u+1.05,R[2]-0.12,R[2]+1.45,4.45,5.75)
        s.roof_gable(u-1.05,u+1.05,R[2]-0.12,R[2]+1.45,5.75,6.95,axis='v',over=0.18)
    CHIM(CU,CV,6.8,8.4,0.62); CHIM(CU-3.8,CV,6.2,8.05,0.58)
    s.band(R[0],R[1],R[2],R[3],4.38,4.72,mat='trim',off=0.12)

    # Stage 5: cement lintels, dormer windows, facade rhythm window-door-window-window emphasis
    for t in (0.13,0.38,0.63,0.88):
        u=R[0]+t*(R[1]-R[0])
        s.box(u-0.72,u+0.72,R[2]-0.16,R[2]+0.02,3.72,3.98,mat='trim')
        W(((u-1.05,R[2]-0.12),(u+1.05,R[2]-0.12)),[0.5],0.9,4.7,6.15)
    s.band(TAIL[0],TAIL[1],TAIL[2],TAIL[3],3.12,3.42,mat='wall',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.7 m, ridge 7.9 m, wall dormers full scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
