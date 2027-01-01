#!/usr/bin/env python3
"""Staker, James B., House (U.S. 89, Mount Pleasant).
Evidence: Brick 1.5-story central-passage house, symmetrical five-bay east facade second-level central door, 1.5-story brick rear T, gable-end stove chimneys, large two-tier pedimented portico east on Tuscan columns spindled balcony, similar rear portico, Italianate paired brackets, pedimented window heads. Photos p.1 viewed (portico front).
MATCH: Assumptive identity held: nearest 6.3 m, score 33.7 just under threshold, 184 m2, huge margin over 51 m+ candidates; convergence by size/address.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="80003954"; NAME='Staker, James B., House'; GERS="5b482a8f-0186-4da1-a001-0b0616606b22"
ANG=0; EAVE=5.0; TOTAL=8.4
WALL=[0.66, 0.42, 0.34, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.45577165000002, 39.54991738333333)
FOOTPRINTS=[
 {'gersId': '5b482a8f-0186-4da1-a001-0b0616606b22', 'version': 2, 'outline': [[-111.455723, 39.5498604], [-111.4557211, 39.5499079], [-111.4557157, 39.5499078], [-111.4557128, 39.5499801], [-111.4558762, 39.549984], [-111.4558811, 39.5498641], [-111.455723, 39.5498604]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003e42cd902add5bc0c8ae59d361c643403826d5882add5bc0f127cf6163c6434085f12e722add5bc05c68f86063c64340971705662add5bc0b47977bf65c6434096815e132ddd5bc061a92ee065c6434054d7eb272ddd5bc04b5f63f261c643403e42cd902add5bc0c8ae59d361c64340",-111.45577165000002,39.54991738333333)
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
    R=(CU-3.4,CU+6.6,CV-5.8,CV+5.8)  # main block, front east
    s.box(CU-7.4,CU+7.0,R[2]-0.2,R[3]+0.2,0,0.6,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.6,5.0); s.roof_gable(R[0],R[1],R[2],R[3],5.0,8.4,axis='v',over=0.48)
    TAIL=(CU-7.2,R[0],CV-3.6,CV+3.6); s.walls(TAIL[0],TAIL[1],TAIL[2],TAIL[3],0.6,4.7)
    s.roof_gable(TAIL[0],TAIL[1],TAIL[2],TAIL[3],4.7,7.6,axis='u',over=0.4)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('E',[0.5],1.35,0.6,3.6,'door'); WIN('E',[0.12,0.3,0.7,0.88],1.1,1.35,3.95)
    WIN('E',[0.5],1.2,4.7,7.15,'door'); WIN('E',[0.12,0.3,0.7,0.88],1.0,5.05,6.95)
    WIN('N',[0.35,0.7],1.05,1.35,3.9); WIN('S',[0.35,0.7],1.05,1.35,3.9)
    WIN('W',[0.5],1.2,0.6,3.5,'door',r=TAIL); WIN('N',[0.5],1.0,1.3,3.7,r=TAIL); WIN('S',[0.5],1.0,1.3,3.7,r=TAIL)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('E',2.4,0.6,4.2,cols=4,span=(0.3,0.7))
    s.box(R[1],R[1]+2.35,CV-2.15,CV+2.15,6.55,6.85,mat='roof')  # pedimented portico top tier
    s.pyramid(R[1]+1.15,CV,1.25,2.25,6.85,7.85)
    for v in (CV-1.9,CV+1.9): s.column(R[1]+2.0,v,4.15,6.55,0.13)
    s.rail(((R[1]+2.15,CV-2.0),(R[1]+2.15,CV+2.0)),4.35,5.2,n=11)
    PORCH('W',1.9,0.6,3.9,cols=4,span=(0.3,0.7),r=TAIL)
    CHIM(CU+1.6,R[2]+0.55,6.6,8.8,0.62); CHIM(CU+1.6,R[3]-0.55,6.6,8.8,0.62)
    s.band(R[0],R[1],R[2],R[3],4.66,5.02,mat='trim',off=0.13); s.brackets(((R[1],R[3]),(R[1],R[2])),4.64,n=12)

    # Stage 5: two-tier portico rebuilt (Tuscan columns both tiers, pediments, spindled balcony), rear portico tier
    for v in (CV-2.05,CV-0.7,CV+0.7,CV+2.05):
        s.column(R[1]+2.2,v,0.6,4.2,0.17)  # Tuscan columns, lower tier
        s.column(R[1]+2.2,v,4.2,6.55,0.14)  # upper tier
        s.box(R[1]+1.95,R[1]+2.45,v-0.26,v+0.26,3.95,4.22,mat='trim')  # capitals
    s.box(R[1],R[1]+2.55,CV-2.45,CV+2.45,4.2,4.48,mat='trim')  # balcony floor/entablature
    s.rail(((R[1]+2.4,CV-2.35),(R[1]+2.4,CV+2.35)),4.48,5.35,n=15)  # spindled balcony
    s.pyramid(R[1]+1.25,CV,1.35,2.55,6.85,7.95,mat='roof')  # pedimented portico top
    s.box(TAIL[0]-2.15,TAIL[0],CV-1.9,CV+1.9,3.9,4.16,mat='trim')  # rear portico entablature
    for v in (CV-1.7,CV+1.7): s.column(TAIL[0]-1.95,v,4.16,6.1,0.13)
    s.box(TAIL[0]-2.15,TAIL[0],CV-1.9,CV+1.9,6.1,6.36,mat='roof')
    s.pyramid(TAIL[0]-1.05,CV,1.15,2.0,6.36,7.25,mat='roof')
    for t in (0.12,0.3,0.5,0.7,0.88):
        v=R[2]+t*(R[3]-R[2]); s.pyramid(R[1]+0.08,v,0.14,0.7,3.98,4.3,mat='trim')  # pedimented heads
    for i in range(8):
        v=R[2]+0.8+i*1.45
        for dv in (-0.2,0.2): s.box(R[1]-0.02,R[1]+0.22,v+dv-0.09,v+dv+0.09,4.22,4.66,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.0 m, steep ridge 8.4 m, two-tier portico full scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
