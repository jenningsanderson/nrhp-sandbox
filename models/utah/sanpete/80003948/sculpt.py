#!/usr/bin/env python3
"""Billings-Hougaard House (95 E. 300 North, Manti).
Evidence: Adobe hall-parlor house faces south 30x18 ft, 1.5 stories two-over-two, one-story adobe rear T north, frame porches both sides of T (west enclosed), unsheathed adobe, yellow-brick gable-end fireplaces corbelled, limestone lintels/sills, symmetrical three-bay facade half-height upper windows, shallow Greek Revival roof cornice returns. Photos p.1 viewed (three-bay front, half windows, end chimneys).
MATCH: Assumptive identity held: nearest 9.9 m, score 30.1, 200 m2 T-shaped outline convergent (protrusion = rear T) vs northern rectangle 195 m2 and 49 m2 fragment; trace oversize vs 30x18 ft+T, house modelled inset.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="80003948"; NAME='Billings-Hougaard House'; GERS="4a905a1f-1ac5-46e0-a4b0-d66921f7514f"
ANG=0; EAVE=4.2; TOTAL=6.5
WALL=[0.72, 0.57, 0.41, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-111.63665819, 39.27006022)
FOOTPRINTS=[
 {'gersId': '4a905a1f-1ac5-46e0-a4b0-d66921f7514f', 'version': 2, 'outline': [[-111.6367553, 39.2699647], [-111.6366266, 39.2699625], [-111.6366246, 39.2700331], [-111.6365844, 39.2700324], [-111.6365827, 39.2700926], [-111.6366283, 39.2700933], [-111.6366276, 39.2701182], [-111.6367, 39.2701195], [-111.6367007, 39.2700925], [-111.6367517, 39.2700934], [-111.6367553, 39.2699647]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000080434d99c0e85bc088c90a348ea24340e0b07e7dbee85bc0bd5296218ea2434010351b75bee85bc033abd27190a2434034c97eccbde85bc0216ef36b90a24340c36c5dc5bde85bc020f2f16492a24340510da084bee85bc0322fd16a92a24340c86eb081bee85bc0f686b13b93a243403f575bb1bfe85bc08541994693a24340c8f54ab4bfe85bc08b321b6492a2434009cb338ac0e85bc0c7eea76b92a2434080434d99c0e85bc088c90a348ea24340",-111.63665819,39.27006022)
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
    R=(CU-4.6,CU+4.6,CV-6.4,CV-0.9)  # 30x18 ft main, faces south
    s.box(CU-5.0,CU+5.0,R[2]-0.2,CV+5.4,0,0.55,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.55,4.2); s.roof_gable(R[0],R[1],R[2],R[3],4.2,6.5,axis='u',over=0.4)
    TAIL=(CU-2.7,CU+2.7,R[3],CV+5.2); s.walls(TAIL[0],TAIL[1],TAIL[2],TAIL[3],0.55,3.4)
    s.roof_gable(TAIL[0],TAIL[1],TAIL[2],TAIL[3],3.4,5.4,axis='v',over=0.35)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('S',[0.5],1.25,0.55,3.3,'door'); WIN('S',[0.18,0.82],1.1,1.25,3.55); WIN('S',[0.18,0.5,0.82],0.95,4.35,5.15)
    WIN('E',[0.5],1.0,1.25,3.45); WIN('W',[0.5],1.0,1.25,3.45)
    WIN('E',[0.5],1.0,1.2,3.15,r=TAIL); WIN('W',[0.5],1.0,1.2,3.15,r=TAIL); WIN('N',[0.5],1.05,1.2,3.15,r=TAIL)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('E',1.7,0.55,3.25,cols=4,span=(0.1,0.9),r=TAIL)
    PORCH('W',1.7,0.55,3.25,cols=5,span=(0.08,0.92),r=TAIL)  # frame porch west of rear T (open)
    CHIM(R[0]+0.5,CV-3.65,5.2,6.95,0.62); CHIM(R[1]-0.5,CV-3.65,5.2,6.95,0.62)
    s.band(R[0],R[1],R[2],R[3],3.9,4.22,mat='trim',off=0.11)
    s.steps(((CU-1.6,R[2]),(CU+1.6,R[2])),0.5,w=1.8,top=0.55,n=3)

    # Stage 5: limestone lintels/sills, Greek Revival cornice returns, porch rails both sides of T
    for t in (0.18,0.5,0.82):
        u=R[0]+t*(R[1]-R[0])
        s.box(u-0.72,u+0.72,R[2]-0.16,R[2]+0.02,3.58,3.84,mat='trim')
        s.box(u-0.68,u+0.68,R[2]-0.16,R[2]+0.02,5.18,5.42,mat='trim')
    for u in (R[0],R[1]):  # cornice returns
        s.box(u-0.55,u+0.55,R[2]-0.3,R[2]+1.1,3.9,4.24,mat='trim')
    s.rail(((TAIL[1]+1.65,TAIL[2]+0.7),(TAIL[1]+1.65,TAIL[3]-0.7)),1.0,1.85,n=13)
    s.rail(((TAIL[0]-1.65,TAIL[2]+0.7),(TAIL[0]-1.65,TAIL[3]-0.7)),1.0,1.85,n=13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2 m, shallow ridge 6.5 m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
