#!/usr/bin/env python3
"""Mortensen--Nelson House (291 East 100 South, Moroni).
Evidence: One-and-a-half-story brick double cross-wing house, stone foundation, south primary facade with centered cross-gable, doors on both floors centered beneath, one-over-one windows flanking, segmental-arch hoods, paired bracket cornice; east facade two gables with recessed porch between, west mirrored; rear cross-gable, historic chimney near rear ridge. Photos p.1 viewed (south cross-gable front).
MATCH: Score 39.4, dist 0.6 m, 142 m2, margin 27.8; accepted. Trace 10.4x13.7 m fits cross-wing plan.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="03000632"; NAME='Mortensen--Nelson House'; GERS="98eebfa6-b13c-444c-a546-ebad0d679933"
ANG=0; EAVE=5.4; TOTAL=8.2
WALL=[0.6, 0.31, 0.23, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.578492, 39.5237289)
FOOTPRINTS=[
 {'gersId': '98eebfa6-b13c-444c-a546-ebad0d679933', 'version': 5, 'outline': [[-111.5784315, 39.5237909], [-111.5785525, 39.5237909], [-111.5785525, 39.5236669], [-111.5784315, 39.5236669], [-111.5784315, 39.5237909]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007ade8d0505e55bc0a1b888940bc3434038a1100107e55bc0a1b888940bc3434038a1100107e55bc0b5bf588407c343407ade8d0505e55bc0b5bf588407c343407ade8d0505e55bc0a1b888940bc34340",-111.578492,39.5237289)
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
    R=(CU-4.9,CU+4.9,CV-6.4,CV+6.4)
    s.box(R[0]-0.2,R[1]+0.2,R[2]-0.2,R[3]+0.2,0,0.65,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.65,5.4)
    s.roof_gable(R[0],R[1],R[2],CV+0.6,5.4,8.2,axis='u',over=0.4)
    s.roof_gable(R[0]+0.7,R[1]-0.7,CV+0.6,R[3],5.0,7.6,axis='u',over=0.35)
    s.walls(CU-2.3,CU+2.3,R[2]-0.9,R[2]+2.6,0.65,5.4)  # south cross-gable projection
    s.roof_gable(CU-2.3,CU+2.3,R[2]-0.9,R[2]+2.6,5.4,8.2,axis='v',over=0.35)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    W(((CU-2.3,R[2]-0.9),(CU+2.3,R[2]-0.9)),[0.5],1.25,0.65,3.35,'door')
    W(((CU-2.3,R[2]-0.9),(CU+2.3,R[2]-0.9)),[0.5],1.05,4.15,6.55,'door')
    WIN('S',[0.16,0.84],1.05,1.35,3.75); WIN('E',[0.18,0.82],1.0,1.35,3.7); WIN('W',[0.18,0.82],1.0,1.35,3.7)
    WIN('E',[0.18,0.82],0.85,5.55,6.75); WIN('W',[0.18,0.82],0.85,5.55,6.75)
    WIN('N',[0.5],1.1,0.65,3.25,'door'); WIN('E',[0.5],0.9,1.4,3.5)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('E',1.7,0.65,3.55,cols=3,span=(0.4,0.62))
    s.band(R[0],R[1],R[2],R[3],5.02,5.42,mat='trim',off=0.12)
    s.brackets(((R[0],R[2]),(R[1],R[2])),5.0,n=10); s.brackets(((R[1],R[3]),(R[0],R[3])),5.0,n=10)
    CHIM(CU+1.4,CV+3.6,6.2,8.7,0.75)
    s.box(CU-0.85,CU+0.85,R[2]-1.02,R[2]-0.88,7.15,7.5,mat='trim')  # stone inset at cross-gable peak
    s.steps(((CU-1.6,R[2]-0.9),(CU+1.6,R[2]-0.9)),0.5,w=1.9,top=0.65,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.4 m, cross-gable ridge 8.2 m from photo (1.5-story + steep gables).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
