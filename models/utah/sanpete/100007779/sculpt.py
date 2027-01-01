#!/usr/bin/env python3
"""Olsen House and Mortuary (315 South 200 East, Ephraim).
Evidence: Olsen House and Mortuary: two-story yellow brick main section 1889, central-block-with-projecting-bays, Italianate/Victorian Eclectic, bracketed cornice, stone/concrete foundation, asphalt shingle roof, mortuary additions 1930/1949. NPS PDFs not digitized (placeholder); Utah SHPO nomination summary via search read (secondary/SHPO, labelled); bay/porch detail inference from type.
MATCH: Assumptive identity held: nearest 20.8 m, score 19.2, 285 m2, 19x16.5 m incl. mortuary additions; next candidates 44.8 m+ rejected. Main block + rear addition modelled inset, trace not filled.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="100007779"; NAME='Olsen House and Mortuary'; GERS="0d43b5d2-9c4e-41f9-8ce4-3fb7a38e3f18"
ANG=0; EAVE=6.6; TOTAL=9.4
WALL=[0.78, 0.6, 0.36, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.581413, 39.35419166666667)
FOOTPRINTS=[
 {'gersId': '0d43b5d2-9c4e-41f9-8ce4-3fb7a38e3f18', 'version': 3, 'outline': [[-111.581316, 39.35417], [-111.581316, 39.354277], [-111.581537, 39.354277], [-111.581537, 39.354128], [-111.581386, 39.354128], [-111.581386, 39.35417], [-111.581316, 39.35417]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000000f29064834e55bc0b79c4b7155ad43400f29064834e55bc0cd5ce0f258ad43407e1af7e637e55bc0cd5ce0f258ad43407e1af7e637e55bc0884cf91054ad43408b16a06d35e55bc0884cf91054ad43408b16a06d35e55bc0b79c4b7155ad43400f29064834e55bc0b79c4b7155ad4340",-111.581413,39.35419166666667)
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
    R=(CU-5.4,CU+3.6,CV-5.2,CV+5.2)
    s.box(R[0]-0.25,R[1]+0.25,R[2]-0.25,R[3]+0.25,0,0.75,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.75,6.6)
    s.B.mansard_rect(R[0]-0.4,R[1]+0.4,R[2]-0.4,R[3]+0.4,6.6,9.4,3.2,mat='roof')
    s.walls(R[0]-1.95,R[0]+0.6,CV-2.1,CV+2.1,0.75,6.6)  # west projecting bay (front inference)
    s.roof_gable(R[0]-1.8,R[0]+1.8,CV-2.0,CV+2.0,6.6,8.5,axis='u',over=0.3)
    ADD=(R[1],R[1]+5.2,CV-4.2,CV+3.4)  # mortuary rear addition
    s.walls(ADD[0],ADD[1],ADD[2],ADD[3],0.75,4.6); s.roof_hip(ADD[0],ADD[1],ADD[2],ADD[3],4.6,6.4,2.4,over=0.3)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    W(((R[0]-1.8,CV-2.0),(R[0]-1.8,CV+2.0)),[0.5],1.5,1.4,3.9); W(((R[0]-1.8,CV-2.0),(R[0]-1.8,CV+2.0)),[0.5],1.3,4.35,6.15,'arch')
    WIN('W',[0.16,0.84],1.1,1.4,3.9); WIN('W',[0.16,0.84],1.05,4.35,6.15,'arch')
    WIN('S',[0.25,0.6],1.1,1.4,3.9); WIN('N',[0.25,0.6],1.1,1.4,3.9)
    WIN('S',[0.25,0.6],1.05,4.35,6.15); WIN('N',[0.25,0.6],1.05,4.35,6.15)
    WIN('S',[0.88],1.25,0.75,3.55,'door'); WIN('E',[0.3,0.7],1.2,1.4,3.6,r=ADD)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('S',1.9,0.75,3.95,cols=4,span=(0.55,0.97))
    s.band(R[0],R[1],R[2],R[3],6.22,6.62,mat='trim',off=0.14)
    s.brackets(((R[0],R[2]),(R[1],R[2])),6.18,n=11); s.brackets(((R[1],R[3]),(R[0],R[3])),6.18,n=11)
    CHIM(CU-0.6,CV+2.4,7.8,10.0,0.8)

    # Stage 5: second projecting bay, bracketed cornice all sides, mortuary addition split 1930/1949
    s.walls(CU-3.2,CU+0.4,R[2]-1.15,R[2]+0.5,0.75,6.6)  # south projecting bay
    s.roof_gable(CU-3.2,CU+0.4,R[2]-1.15,R[2]+0.5,6.6,8.3,axis='v',over=0.28)
    W(((CU-3.2,R[2]-1.15),(CU+0.4,R[2]-1.15)),[0.5],1.25,1.4,3.9)
    W(((CU-3.2,R[2]-1.15),(CU+0.4,R[2]-1.15)),[0.5],1.15,4.35,6.15,'arch')
    s.brackets(((R[0],R[3]),(R[0],R[2])),6.18,n=11); s.brackets(((R[1],R[2]),(R[1],R[3])),6.18,n=11)
    s.walls(ADD[1],ADD[1]+3.4,CV-3.4,CV+2.6,0.75,4.15,mat='trim')  # 1949 mortuary addition, paler
    s.box(ADD[1]-0.12,ADD[1]+3.55,CV-3.55,CV+2.75,4.15,4.4,mat='roof')  # flat roof stays flat
    WIN('E',[0.5],1.5,0.75,3.5,'door',r=(ADD[1],ADD[1]+3.4,CV-3.4,CV+2.6))
    s.band(ADD[0],ADD[1],ADD[2],ADD[3],4.28,4.62,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6 m two-story, pyramidal/bay roof top 9.4 m pattern-book proportion (inference).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
