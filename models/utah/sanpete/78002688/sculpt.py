#!/usr/bin/env python3
"""Larsen-Noyes House (96 E. Center St., Ephraim).
Evidence: 1.5-story Victorian pattern-book house, brick on rusticated stone foundation, irregular plan four gabled wings + octagonal tower NE corner with segmental bell roof + finial, shed-roof porches (three), hip dormers, dentiled friezes, tall decorative chimneys, art-glass transoms. Photos p.1 viewed (tower + porch front).
MATCH: REASSIGNED identity held: top candidate Graham Science Center 2185 m2 at 70.1 m rejected by name/size; chosen nearest plausible 193 m2 at 19.6 m, score 20.4, over southern 157 m2 at 20.9 m by address-side convergence (96 E Center, centroid latitude matches point).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="78002688"; NAME='Larsen-Noyes House'; GERS="4299d0bc-8106-42a8-97cc-1408b59a925c"
ANG=0; EAVE=6.4; TOTAL=9.8
WALL=[0.66, 0.42, 0.34, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.584605425, 39.359499425)
FOOTPRINTS=[
 {'gersId': '4299d0bc-8106-42a8-97cc-1408b59a925c', 'version': 2, 'outline': [[-111.5845298, 39.3595665], [-111.5846792, 39.3595679], [-111.5846811, 39.3594323], [-111.5845316, 39.359431], [-111.5845298, 39.3595665]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000065a2adef68e55bc05c1e6b4606ae4340b1a94e626be55bc08098295206ae4340b7c5466a6be55bc023d0aae001ae4340a15e3af768e55bc09415c3d501ae434065a2adef68e55bc05c1e6b4606ae4340",-111.584605425,39.359499425)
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
    R=(CU-5.8,CU+3.4,CV-5.6,CV+5.6)
    s.box(R[0]-0.3,R[1]+0.3,R[2]-0.3,R[3]+0.3,0,0.85,mat='trim')  # rusticated stone foundation
    s.walls(R[0],R[1],R[2],R[3],0.85,6.4); s.roof_gable(R[0],R[1],R[2],R[3],6.4,9.2,axis='v',over=0.5)
    WING=(R[1],R[1]+4.4,CV-4.6,CV+1.4); s.walls(WING[0],WING[1],WING[2],WING[3],0.85,5.9)
    s.roof_gable(WING[0],WING[1],WING[2],WING[3],5.9,8.6,axis='u',over=0.4)
    s.cyl(R[1]+1.4,R[3]-1.4,2.05,0.85,7.6,mat='wall',seg=8)  # octagonal NE tower
    s.B.mansard_rect(R[1]-0.55,R[1]+3.35,R[3]-3.35,R[3]+0.55,7.6,9.55,1.35,mat='roof',bell=True)  # segmental bell tower roof
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('N',[0.3,0.62],1.15,1.55,4.15); WIN('N',[0.3,0.62],1.05,4.8,6.85)
    WIN('W',[0.28,0.72],1.15,1.55,4.15); WIN('W',[0.28,0.72],1.05,4.8,6.85)
    WIN('S',[0.35],1.3,0.85,3.9,'door'); WIN('S',[0.72],1.15,1.55,4.15)
    W(((WING[1],CV-4.6),(WING[1],CV+1.4)),[0.5],1.25,1.55,4.0); W(((WING[1],CV-4.6),(WING[1],CV+1.4)),[0.5],1.05,4.7,6.6)
    W(((R[1]+1.4-1.45,R[3]+0.62),(R[1]+1.4+1.45,R[3]+0.62)),[0.5],1.2,2.0,4.6,'arch')
    W(((R[1]+1.4-1.45,R[3]+0.62),(R[1]+1.4+1.45,R[3]+0.62)),[0.5],1.05,5.1,7.15,'arch')
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('N',2.1,0.85,4.15,cols=5,span=(0.08,0.72)); PORCH('S',1.9,0.85,4.0,cols=4,span=(0.12,0.62))
    s.dormer(CU-3.6,CV-3.4,'S',6.7,w=1.15,h=1.45,depth=1.5); s.dormer(CU-3.6,CV+3.4,'N',6.7,w=1.15,h=1.45,depth=1.5)
    s.band(R[0],R[1],R[2],R[3],6.05,6.42,mat='trim',off=0.14); s.brackets(((R[0],R[3]),(R[1],R[3])),6.02,n=10)
    CHIM(CU-2.6,CV-2.8,7.6,9.9,0.64); CHIM(CU+0.8,CV+3.2,7.6,9.9,0.64)
    s.cyl(R[1]+1.4,R[3]-1.4,0.16,9.45,10.45,mat='trim',seg=8)  # tower finial

    # Stage 5: separate gabled wings, third porch, hip dormers, dentiled friezes, tower band
    s.walls(CU-5.8,CU-1.8,R[2]-1.6,R[2]+1.2,0.85,5.6)  # SW gabled wing
    s.roof_gable(CU-5.8,CU-1.8,R[2]-1.6,R[2]+1.2,5.6,7.9,axis='v',over=0.35)
    W(((CU-5.8,R[2]-1.6),(CU-1.8,R[2]-1.6)),[0.5],1.1,1.55,4.0)
    PORCH('E',1.9,0.85,3.9,cols=4,span=(0.15,0.85),r=WING)  # third shed porch
    s.dormer(CU-1.2,CV,'W',6.7,w=1.2,h=1.5,depth=1.6)
    s.brackets(((R[0],R[2]),(R[1],R[2])),6.02,n=10); s.brackets(((R[1],R[3]),(R[1],R[2])),6.02,n=10)
    s.cyl(R[1]+1.4,R[3]-1.4,2.18,7.25,7.65,mat='trim',seg=8)  # tower frieze band
    for u,v in ((CU-2.6,CV-2.8),(CU+0.8,CV+3.2)):
        s.box(u-0.46,u+0.46,v-0.46,v+0.46,9.15,9.42,mat='trim')  # decorative chimney band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4 m, gable ridge 9.2 m, tower bell top 9.8 m + finial from photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
