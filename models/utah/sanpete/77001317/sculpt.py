#!/usr/bin/env python3
"""Rasmussen, Morten, House (417 W. Main St., Mount Pleasant).
Evidence: Two-story T-plan red brick Federal house 1875, symmetrical front each level central door flanked by two windows, 6/6 sash Federal lintel caps, square-post bracketed front porch, roofed porch along T trunk east, one-story kitchen west, boxed moulded cornice paired brackets, steep 12/12 roof, southern gable chimney remains. Photos p.1 viewed (front + porch, ivy).
MATCH: REASSIGNED identity held: nearest west candidate 261 m2 plain rectangle rejected as neighbour/merged; chosen east candidate 182 m2, 13.1 m, whose stepped T-shaped outline converges with documented T plan. Score 26.9 vs 28.2, shape convergence governs.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="77001317"; NAME='Rasmussen, Morten, House'; GERS="da65b8fc-ed59-4802-8e78-654aa073e451"
ANG=0; EAVE=6.5; TOTAL=9.6
WALL=[0.66, 0.42, 0.34, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.46330138333333, 39.54642818333333)
FOOTPRINTS=[
 {'gersId': 'da65b8fc-ed59-4802-8e78-654aa073e451', 'version': 2, 'outline': [[-111.4632418, 39.5464111], [-111.463215, 39.5464117], [-111.4632191, 39.5465316], [-111.4633612, 39.5465287], [-111.463359, 39.5464666], [-111.4633135, 39.5464676], [-111.4633115, 39.5464118], [-111.4633678, 39.5464106], [-111.463367, 39.5463879], [-111.4633108, 39.546389], [-111.4633098, 39.5463601], [-111.4632401, 39.5463615], [-111.4632418, 39.5464111]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000f948efc0a5dd5bc0f05586ccf0c5434011018750a5dd5bc06dd38ed1f0c543407c58b961a5dd5bc0831d5abff4c543400f0fbcb5a7dd5bc0a76906a7f4c54340aad381aca7dd5bc09cad179ef2c54340e692aaeda6dd5bc06c297ba6f2c54340161747e5a6dd5bc0029365d2f0c543403fc16ad1a7dd5bc0089854c8f0c54340ecc20fcea7dd5bc00eb7e809f0c543408d7857e2a6dd5bc073f22213f0c54340a5ba25dea6dd5bc06eabb420efc5434087eccdb9a5dd5bc09225732cefc54340f948efc0a5dd5bc0f05586ccf0c54340",-111.46330138333333,39.54642818333333)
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
    R=(CU-5.6,CU+5.6,CV-3.6,CV+3.6)  # front bar of T
    s.box(R[0]-0.25,R[1]+0.25,R[2]-0.25,R[3]+0.25,0,0.65,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.65,6.5); s.roof_gable(R[0],R[1],R[2],R[3],6.5,9.6,axis='u',over=0.45)
    TAIL=(CU-3.4,CU+3.4,R[3],R[3]+6.4); s.walls(TAIL[0],TAIL[1],TAIL[2],TAIL[3],0.65,6.2)
    s.roof_gable(TAIL[0],TAIL[1],TAIL[2],TAIL[3],6.2,9.2,axis='v',over=0.4)
    K=(R[0]-3.6,R[0],CV-2.6,CV+2.6); s.walls(K[0],K[1],K[2],K[3],0.65,3.4)
    s.roof_gable(K[0],K[1],K[2],K[3],3.4,5.2,axis='u',over=0.3)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('S',[0.5],1.35,0.65,3.65,'door'); WIN('S',[0.14,0.32,0.68,0.86],1.1,1.3,4.0)
    WIN('S',[0.5],1.2,4.5,6.9,'door'); WIN('S',[0.14,0.32,0.68,0.86],1.05,4.65,6.95)
    WIN('E',[0.3,0.7],1.05,1.3,4.0,r=TAIL); WIN('W',[0.3,0.7],1.05,1.3,4.0,r=TAIL); WIN('N',[0.5],1.05,4.6,6.9,r=TAIL)
    WIN('W',[0.5],1.05,1.2,3.1,r=K)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('S',2.0,0.65,3.95,cols=4,span=(0.36,0.64))
    s.rail(((CU-1.7,R[2]-1.95),(CU+1.7,R[2]-1.95)),4.15,4.95,n=9)
    PORCH('E',1.8,0.65,3.7,cols=5,span=(0.08,0.92),r=TAIL)
    s.band(R[0],R[1],R[2],R[3],6.12,6.52,mat='trim',off=0.14); s.brackets(((R[0],R[2]),(R[1],R[2])),6.1,n=12)
    CHIM(CU,R[2]+0.55,7.8,9.95,0.66)

    # Stage 5: Federal lintel caps, paired-bracket cornice, T-trunk porch rail, kitchen read
    for t in (0.14,0.32,0.5,0.68,0.86):
        u=R[0]+t*(R[1]-R[0])
        s.box(u-0.72,u+0.72,R[2]-0.18,R[2]+0.02,4.02,4.28,mat='trim')
    for i in range(9):
        u=R[0]+0.8+i*1.3
        for dv in (-0.22,0.22): s.box(u+dv-0.09,u+dv+0.09,R[2]-0.24,R[2]-0.02,5.68,6.12,mat='trim')
    s.rail(((TAIL[1]+1.75,TAIL[2]+0.7),(TAIL[1]+1.75,TAIL[3]-0.7)),1.05,1.9,n=13)
    s.band(K[0],K[1],K[2],K[3],3.12,3.42,mat='trim',off=0.1)
    WIN('S',[0.5],1.0,1.2,3.0,r=K); WIN('N',[0.5],1.0,1.2,3.0,r=K)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.5 m two-story high ceilings, ridge 9.6 m 12/12 pitch.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
