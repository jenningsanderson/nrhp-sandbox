#!/usr/bin/env python3
"""Anderson, Niels Ole, House (306 S. 100 East, Ephraim).
Evidence: 1.5-story fired-brick east section c.1868 broadside east symmetrical central door flanked windows, Greek Revival lintels, corbelled/denticulated brick cornice, low gable, two small windows each gable end; plainer adobe west addition c.1880 faces north with porch at nexus, cement-block chimney west wall. Photos p.1 viewed (east broadside).
MATCH: Score 90, point-in-footprint, 109 m2, margin 83; accepted. Trace 9.7x11.3 m fits two sections.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="78002687"; NAME='Anderson, Niels Ole, House'; GERS="74a805b3-87c0-4b1e-b5b4-164cbc6639e9"
ANG=0; EAVE=4.2; TOTAL=6.6
WALL=[0.64, 0.42, 0.33, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.58454925, 39.35426165)
FOOTPRINTS=[
 {'gersId': '74a805b3-87c0-4b1e-b5b4-164cbc6639e9', 'version': 5, 'outline': [[-111.5844925, 39.3543119], [-111.5846055, 39.3543129], [-111.5846055, 39.3542109], [-111.5844935, 39.3542109], [-111.5844925, 39.3543119]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000077103b5368e55bc0b48aa3175aad4340f3e32f2d6ae55bc0840607205aad4340f3e32f2d6ae55bc080b163c856ad43405fce6c5768e55bc080b163c856ad434077103b5368e55bc0b48aa3175aad4340",-111.58454925,39.35426165)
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
    R=(CU-0.4,CU+4.6,CV-5.3,CV+5.3)  # east brick section, broadside east
    s.box(R[0]-0.2,R[1]+0.2,R[2]-0.2,R[3]+0.2,0,0.55,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.55,4.2); s.roof_gable(R[0],R[1],R[2],R[3],4.2,6.6,axis='v',over=0.4)
    A=(CU-4.8,CU-0.4,CV-4.4,CV+4.4); s.walls(A[0],A[1],A[2],A[3],0.55,4.0,mat='trim')  # plainer adobe west vs fired-brick east
    s.roof_gable(A[0],A[1],A[2],A[3],4.0,6.2,axis='v',over=0.35)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('E',[0.5],1.25,0.55,3.3,'door'); WIN('E',[0.2,0.8],1.1,1.25,3.55)
    WIN('N',[0.35,0.65],0.8,4.65,5.75); WIN('S',[0.35,0.65],0.8,4.65,5.75)
    WIN('N',[0.5],1.2,0.55,3.2,'door',r=A); WIN('N',[0.18,0.82],1.0,1.25,3.4,r=A); WIN('W',[0.5],1.0,1.25,3.4,r=A)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('N',1.8,0.55,3.35,cols=4,span=(0.55,0.97),r=A)
    s.band(R[0],R[1],R[2],R[3],3.88,4.22,mat='trim',off=0.13)
    CHIM(A[0]+0.45,CV,4.8,6.75,0.58)

    # Stage 5: Greek Revival lintels, denticulated cornice, nexus porch, east facade regularity
    for t in (0.2,0.5,0.8):
        v=R[2]+t*(R[3]-R[2]); s.box(R[1]-0.02,R[1]+0.18,v-0.75,v+0.75,3.58,3.86,mat='trim')
    s.brackets(((R[1],R[2]),(R[1],R[3])),3.88,n=14)  # dentils
    PORCH('E',1.7,0.55,3.3,cols=3,span=(0.38,0.62))  # nexus porch at east door
    s.band(A[0],A[1],A[2],A[3],3.72,4.02,mat='wall',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2 m, low-pitch ridge 6.6 m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
