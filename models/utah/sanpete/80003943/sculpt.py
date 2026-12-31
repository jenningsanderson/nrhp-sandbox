#!/usr/bin/env python3
"""Hansen, Hans A., House (75 W. 100 North, Ephraim).
Evidence: 1.5-story adobe central-passage house facing north, plastered scored as ashlar (now plain plaster), three facade wall dormers, symmetrical 3-over-5 piercing, two corbelled brick gable chimneys + internal flue, one-story rear T adobe extension south, pedimented window heads, front porch/balcony. Photos p.1 viewed (north front, three dormers, porch balcony).
MATCH: Assumptive identity held: nearest 19.6 m, score 20.4, 92 m2, 14.1x6.5 m main-block fragment (rear T absent); 479 m2 candidate rejected oversize. Rear T modelled south of fragment, flagged.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="80003943"; NAME='Hansen, Hans A., House'; GERS="1426de66-8c24-4fd8-a4c6-43806a9a76dc"
ANG=0; EAVE=4.6; TOTAL=7.6
WALL=[0.82, 0.72, 0.58, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-111.588532875, 39.3612295)
FOOTPRINTS=[
 {'gersId': '1426de66-8c24-4fd8-a4c6-43806a9a76dc', 'version': 2, 'outline': [[-111.5886147, 39.3612591], [-111.5886149, 39.3612002], [-111.588451, 39.3611999], [-111.5884509, 39.3612588], [-111.5886147, 39.3612591]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000789cfddcabe55bc0f2f0f9bc3dae43400d5cd4ddabe55bc08227e3ce3bae43401b13622ea9e55bc0c4e85ecc3bae434050b3f62da9e55bc034b275ba3dae4340789cfddcabe55bc0f2f0f9bc3dae4340",-111.588532875,39.3612295)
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
    R=(CU-6.8,CU+6.8,CV-3.1,CV+3.1)
    s.box(R[0]-0.2,R[1]+0.2,R[2]-0.2,R[3]+0.2,0,0.55,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.55,4.6); s.roof_gable(R[0],R[1],R[2],R[3],4.6,7.6,axis='u',over=0.45)
    TAIL=(CU-3.2,CU+3.2,R[2]-4.6,R[2]); s.walls(TAIL[0],TAIL[1],TAIL[2],TAIL[3],0.55,3.5)
    s.roof_gable(TAIL[0],TAIL[1],TAIL[2],TAIL[3],3.5,5.6,axis='v',over=0.35)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('N',[0.5],1.3,0.55,3.4,'door'); WIN('N',[0.12,0.3,0.7,0.88],1.1,1.25,3.65)
    WIN('N',[0.18,0.5,0.82],1.0,4.85,6.55)
    WIN('E',[0.5],1.05,1.25,3.6); WIN('W',[0.5],1.05,1.25,3.6); WIN('S',[0.3,0.7],1.0,1.2,3.2,r=TAIL)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    for t in (0.18,0.5,0.82):
        u=R[0]+t*(R[1]-R[0]); s.walls(u-1.05,u+1.05,R[3]-1.4,R[3]+0.12,4.35,5.65)
        s.roof_gable(u-1.05,u+1.05,R[3]-1.4,R[3]+0.12,5.65,6.85,axis='v',over=0.18)
    PORCH('N',1.9,0.55,3.55,cols=4,span=(0.34,0.66))
    s.rail(((CU-2.4,R[3]+1.85),(CU+2.4,R[3]+1.85)),3.75,4.55,n=11)
    CHIM(R[0]+0.55,CV,6.0,8.05,0.62); CHIM(R[1]-0.55,CV,6.0,8.05,0.62); CHIM(CU,CV-1.2,6.4,8.1,0.55)
    s.band(R[0],R[1],R[2],R[3],4.28,4.62,mat='trim',off=0.12)

    # Stage 5: pedimented heads, corbelled gable chimneys, dormer windows, rear-T band
    for t in (0.12,0.3,0.5,0.7,0.88):
        u=R[0]+t*(R[1]-R[0]); s.pyramid(u,R[3]+0.08,0.72,0.14,3.68,4.02,mat='trim')
    for t in (0.18,0.5,0.82):
        u=R[0]+t*(R[1]-R[0]); W(((u-1.05,R[3]+0.12),(u+1.05,R[3]+0.12)),[0.5],0.9,4.65,5.95)
    for u in (R[0]+0.55,R[1]-0.55):
        s.box(u-0.46,u+0.46,CV-0.46,CV+0.46,7.25,7.55,mat='trim')  # corbel band
    s.band(TAIL[0],TAIL[1],TAIL[2],TAIL[3],3.22,3.52,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6 m, ridge 7.6 m, wall dormers full scale.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
