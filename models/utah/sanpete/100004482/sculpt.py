#!/usr/bin/env python3
"""Candland, W.D., House (123 North 100 West, Mt. Pleasant).
Evidence: 1.5-story central-block-with-projecting-bays Victorian Eclectic house 1904, east-facing, light brick, truncated pyramidal roof over gabled bays N/S/E/W, round-arched paired windows, three spindle-work porches, wrap-around front porch with round gazebo SE corner + pointed apex, balcony over south porch, two carved front doors, two ornamental chimneys. Photos PDF not digitized; Text Section 7 read in detail.
MATCH: Assumptive identity held: nearest candidate 20.0 m west of NRHP point, score 20, 140 m2, 12.2x12.9 m convergent with central-block+bays size; next candidates 49-50 m rejected. Point appears offset to front yard/street.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="100004482"; NAME='Candland, W.D., House'; GERS="573ebe0c-e3cf-4359-be2f-5327e7661c2c"
ANG=0; EAVE=6.2; TOTAL=9.0
WALL=[0.84, 0.74, 0.58, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.4576829, 39.548531716666666)
FOOTPRINTS=[
 {'gersId': '573ebe0c-e3cf-4359-be2f-5327e7661c2c', 'version': 2, 'outline': [[-111.4576689, 39.5485719], [-111.4577545, 39.548575], [-111.4577612, 39.5484635], [-111.4576247, 39.5484586], [-111.4576186, 39.5485597], [-111.4576695, 39.5485616], [-111.4576689, 39.5485719]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000005d797f724add5bc09600a19a37c6434032c687d94bdd5bc09c33a2b437c643402cd8a1f54bdd5bc05cc64d0d34c64340e0151cb949dd5bc0df1a33e433c64340a542869f49dd5bc0a8b3493437c643401bb803754add5bc0b4eb394437c643405d797f724add5bc09600a19a37c64340",-111.4576829,39.548531716666666)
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
    R=(CU-4.6,CU+4.6,CV-4.6,CV+4.6)
    s.box(R[0]-0.25,R[1]+0.25,R[2]-0.25,R[3]+0.25,0,0.7,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.7,6.2)
    s.B.mansard_rect(R[0]-0.4,R[1]+0.4,R[2]-0.4,R[3]+0.4,6.2,9.0,3.4,mat='roof')  # truncated pyramid
    for bx,by in ((R[1],CV),(R[0],CV),(CU,R[3]),(CU,R[2])):  # projecting gabled bays E/W/N/S
        s.box(bx-1.7,bx+1.7,by-1.7,by+1.7,0.7,6.2,mat='wall')
    s.roof_gable(R[1]-1.7,R[1]+1.7,CV-1.7,CV+1.7,6.2,8.0,axis='u',over=0.3)
    s.roof_gable(CU-1.7,CU+1.7,R[2]-1.7,R[2]+1.7,6.2,8.0,axis='v',over=0.3)
    s.roof_gable(CU-1.7,CU+1.7,R[3]-1.7,R[3]+1.7,6.2,8.0,axis='v',over=0.3)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('E',[0.32],1.25,0.7,3.5,'door'); WIN('E',[0.68],1.15,1.3,3.6)
    W(((R[1]+1.7,CV-1.7),(R[1]+1.7,CV+1.7)),[0.38,0.62],0.85,4.15,6.15,'arch')
    W(((R[1]+1.7,CV-1.7),(R[1]+1.7,CV+1.7)),[0.5],1.35,1.35,3.55)
    WIN('S',[0.2,0.8],1.1,1.3,3.6); WIN('N',[0.2,0.8],1.1,1.3,3.6); WIN('W',[0.25,0.75],1.1,1.3,3.6)
    WIN('S',[0.5],1.4,4.0,6.0,'door'); WIN('N',[0.5],1.2,4.1,6.05); WIN('W',[0.5],1.35,4.1,6.1)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('E',2.0,0.7,3.85,cols=5,span=(0.08,0.92)); PORCH('S',2.0,0.7,3.85,cols=5,span=(0.08,0.92))
    # round SE gazebo: open columns + cone only, no solid drum
    s.cone(R[1]+1.55,R[2]-1.55,2.0,3.85,6.15,seg=10)
    for a in range(6):
        ang=a*1.047; s.column(R[1]+1.55+1.5*math.cos(ang),R[2]-1.55+1.5*math.sin(ang),0.7,3.85,0.13)
    s.rail(((CU-3.6,R[2]-1.95),(CU+3.6,R[2]-1.95)),4.05,4.95,n=13)  # balcony over south porch
    CHIM(CU+1.8,CV+1.6,7.4,9.45,0.62); CHIM(CU-1.8,CV-1.6,7.4,9.45,0.62)
    s.band(R[0],R[1],R[2],R[3],5.85,6.22,mat='trim',off=0.12)
    s.brackets(((R[0],R[2]),(R[1],R[2])),5.82,n=11)

    # Stage 5: tie gazebo into SE wrap porch (deck+rail+apex), spindle rails, paired arch windows
    s.cyl(R[1]+1.55,R[2]-1.55,1.85,0.45,0.72,mat='trim',seg=10)  # gazebo deck tied to porches
    s.cyl(R[1]+1.55,R[2]-1.55,0.14,6.0,6.85,mat='trim',seg=8)  # pointed apex finial
    s.rail(((R[1]+1.95,R[2]+0.6),(R[1]+1.95,R[3]-0.6)),4.05,4.9,n=13)  # east balcony rail
    s.rail(((R[0]+0.6,R[2]-1.95),(R[1]+0.4,R[2]-1.95)),1.0,1.85,n=15)  # south spindle porch rail
    for side in ('S','N'):
        WIN(side,[0.38,0.62],0.8,4.2,6.1,'arch')
    for u,v in ((CU+1.8,CV+1.6),(CU-1.8,CV-1.6)):
        s.box(u-0.45,u+0.45,v-0.45,v+0.45,8.55,8.85,mat='trim')  # ornamental chimney band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2 m (1.5-story bays), pyramidal top 9.0 m from text/photo proportion in nomination figures.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
