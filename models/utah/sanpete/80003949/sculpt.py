#!/usr/bin/env python3
"""Johnson, Robert, House (103 E. 300 North, Manti).
Evidence: Two-story stone hall-parlor house, one-story rear T original, oolite limestone coursed ashlar incised mortar, symmetrical three-over-three facade, cut-stone lintels/sills, gabled roof stone internal end-wall chimneys, large fireplaces. Photos p.1 viewed (three-over-three stone front).
MATCH: Identity held: score 34.8 dist 5.2 m 101 m2 chosen by size convergence over near-tied 272 m2 merged candidate score 33.4 dist 6.6 m (margin only 1.4); merged trace rejected.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="80003949"; NAME='Johnson, Robert, House'; GERS="683239d8-9065-45cd-871f-bef122a46d50"
ANG=0; EAVE=6.3; TOTAL=8.9
WALL=[0.82, 0.76, 0.63, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="ashlar"
ANCHOR=(-111.63463759999999, 39.270029575)
FOOTPRINTS=[
 {'gersId': '683239d8-9065-45cd-871f-bef122a46d50', 'version': 2, 'outline': [[-111.6345764, 39.2700728], [-111.6346978, 39.2700736], [-111.6346988, 39.2699864], [-111.6345774, 39.2699855], [-111.6345764, 39.2700728]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000f3455e69ce85bc003c5d9be91a24340f67585e39ee85bc0aac18fc591a24340de33b7e79ee85bc0b12e13ea8ea24340f7f186ea9ce85bc0757286e28ea243400f3455e69ce85bc003c5d9be91a24340",-111.63463759999999,39.270029575)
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
    R=(CU-5.0,CU+5.0,CV-4.6,CV+2.6)
    s.box(CU-5.4,CU+5.4,R[2]-0.2,CV+6.2,0,0.6,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.6,6.3); s.roof_gable(R[0],R[1],R[2],R[3],6.3,8.9,axis='u',over=0.45)
    TAIL=(CU-3.0,CU+3.0,R[3],CV+6.0); s.walls(TAIL[0],TAIL[1],TAIL[2],TAIL[3],0.6,3.5)
    s.roof_gable(TAIL[0],TAIL[1],TAIL[2],TAIL[3],3.5,5.6,axis='v',over=0.35)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('S',[0.5],1.3,0.6,3.5,'door'); WIN('S',[0.18,0.82],1.1,1.3,3.9); WIN('S',[0.18,0.5,0.82],1.05,4.6,6.85)
    WIN('N',[0.25,0.75],1.05,1.3,3.8); WIN('E',[0.5],1.05,1.3,3.85); WIN('W',[0.5],1.05,1.3,3.85)
    WIN('E',[0.5],1.0,1.25,3.25,r=TAIL); WIN('W',[0.5],1.0,1.25,3.25,r=TAIL)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    CHIM(R[0]+0.55,CV-1.0,7.2,9.3,0.68); CHIM(R[1]-0.55,CV-1.0,7.2,9.3,0.68)
    s.band(R[0],R[1],R[2],R[3],5.95,6.32,mat='trim',off=0.12)
    s.steps(((CU-1.7,R[2]),(CU+1.7,R[2])),0.5,w=1.9,top=0.6,n=3)

    # Stage 5: cut-stone lintels/sills both levels, stone end-wall chimney breasts, rear-T band
    for t in (0.18,0.5,0.82):
        u=R[0]+t*(R[1]-R[0])
        for hh in (3.92,6.88): s.box(u-0.74,u+0.74,R[2]-0.16,R[2]+0.02,hh,hh+0.28,mat='trim')
        for hh in (1.05,4.35): s.box(u-0.7,u+0.7,R[2]-0.16,R[2]+0.02,hh,hh+0.22,mat='trim')
    for u in (R[0]+0.55,R[1]-0.55):
        s.box(u-0.62,u+0.62,CV-1.62,CV-0.38,0.6,6.3,mat='wall')  # end-wall chimney breast
    s.band(TAIL[0],TAIL[1],TAIL[2],TAIL[3],3.22,3.52,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.3 m two-story, ridge 8.9 m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
