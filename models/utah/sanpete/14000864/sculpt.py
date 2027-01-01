#!/usr/bin/env python3
"""Shomaker, Ezra and Abigail, House (194 W. 400 North, Manti).
Evidence: 1.5-story stone+brick H/double-cross-wing house, west hall-parlor wing cream limestone 36x19 ft, ridge parallel 200 West, symmetrical west facade full-width hipped porch on square columns, c.1880 stone rear ell, c.1895 brick wing, grey shingles. Photos PDF placeholder not digitized; Text Section 7 read.
MATCH: Assumptive identity held: nearest 41 m2 diamond is outbuilding fragment rejected; chosen 278 m2 irregular H-plan trace 20.4 m, score 19.6, convergent with H plan+porches; west complex 248 m2 rejected as garage/workshop cluster. Trace oversize, house modelled inset.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="14000864"; NAME='Shomaker, Ezra and Abigail, House'; GERS="f95eeed4-fa89-4bb7-b643-2b2d6f109638"
ANG=0; EAVE=4.4; TOTAL=7.0
WALL=[0.66, 0.42, 0.34, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="ashlar"
ANCHOR=(-111.63961193333334, 39.26938403333333)
FOOTPRINTS=[
 {'gersId': 'f95eeed4-fa89-4bb7-b643-2b2d6f109638', 'version': 2, 'outline': [[-111.6394496, 39.2693614], [-111.6396046, 39.269505], [-111.6397416, 39.2694165], [-111.6396746, 39.2693547], [-111.6396446, 39.2693742], [-111.6395566, 39.2692924], [-111.6394496, 39.2693614]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000002edc03beece85bc003e7316f7aa24340c1d72148efe85bc0e38dcc237fa243400179c086f1e85bc05b40683d7ca243403ec5bb6df0e85bc00fc3fd367aa243400884e7efefe85bc06eb191da7aa24340393cce7eeee85bc0da87612c78a243402edc03beece85bc003e7316f7aa24340",-111.63961193333334,39.26938403333333)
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
    R=(CU-7.6,CU-2.0,CV-5.5,CV+5.5)  # west limestone wing, ridge N-S
    s.box(R[0]-0.2,R[1]+0.2,R[2]-0.2,R[3]+0.2,0,0.55,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.55,4.4,mat='trim'); s.roof_gable(R[0],R[1],R[2],R[3],4.4,7.0,axis='v',over=0.4)  # cream limestone west vs brick WALL east
    ELL=(R[1],CU+2.6,CV-2.2,CV+2.2); s.walls(ELL[0],ELL[1],ELL[2],ELL[3],0.55,3.7)
    s.roof_gable(ELL[0],ELL[1],ELL[2],ELL[3],3.7,5.9,axis='u',over=0.35)
    BR=(CU+2.6,CU+7.4,CV-5.0,CV+5.0); s.walls(BR[0],BR[1],BR[2],BR[3],0.55,4.4)
    s.roof_gable(BR[0],BR[1],BR[2],BR[3],4.4,7.0,axis='v',over=0.4)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('W',[0.5],1.25,0.55,3.25,'door'); WIN('W',[0.2,0.8],1.05,1.3,3.45); WIN('W',[0.2,0.5,0.8],0.9,4.75,5.95)
    WIN('S',[0.5],1.05,1.3,3.45); WIN('N',[0.5],1.05,1.3,3.45)
    WIN('E',[0.25,0.75],1.05,1.3,3.45,r=BR); WIN('E',[0.5],0.9,4.75,5.95,r=BR)
    WIN('S',[0.5],1.0,1.25,3.25,r=ELL); WIN('N',[0.5],1.1,0.55,3.15,'door',r=ELL)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('W',2.5,0.55,3.6,cols=6,span=(0.02,0.98))
    PORCH('N',1.8,0.55,3.3,cols=4,span=(0.1,0.9),r=ELL)
    CHIM(CU+0.4,CV,4.6,7.5,0.75); CHIM(BR[0]+1.0,CV+3.4,5.4,7.6,0.7)
    s.band(R[0],R[1],R[2],R[3],4.08,4.42,mat='trim',off=0.11)

    # Stage 5: hipped porch roof read, square columns, wing bands distinguishing stone/brick
    s.roof_hip(R[0]-2.7,R[0]+0.15,R[2]-0.25,R[3]+0.25,3.72,4.55,1.1,over=0.12)
    for v in (R[2]+0.5,CV-2.6,CV,CV+2.6,R[3]-0.5):
        s.box(R[0]-2.45,R[0]-2.1,v-0.18,v+0.18,0.55,3.6,mat='trim')  # square porch columns
    s.band(BR[0],BR[1],BR[2],BR[3],4.08,4.42,mat='trim',off=0.11)
    s.band(ELL[0],ELL[1],ELL[2],ELL[3],3.4,3.72,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4 m, ridge 7.0 m 1.5-story west wing 19 ft depth.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
