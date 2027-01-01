#!/usr/bin/env python3
"""Olsen, Hans Peter, House (UT 11, Fountain Green).
Evidence: Two-story T-plan brick pioneer home 1877, symmetrical 3-bay front, Roman-arched upper bays over square lower bays, central Federal door with transom/sidelights, upper central door bay, 6/6 sash, triangular wall dormers flush with front wall, ornate moulded brick cornice, double end-wall chimneys, one-story rear addition+porch. Photos p.1 viewed (front with three dormer gables).
MATCH: Assumptive identity held: nearest 7.3 m, score 32.7, 196 m2, 14.4x13.6 m convergent T-plan size; margin 9.9 over small outbuildings rejected.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="76001834"; NAME='Olsen, Hans Peter, House'; GERS="18bd93c0-05b7-45fc-a5fd-4d16cb60aead"
ANG=0; EAVE=6.3; TOTAL=9.2
WALL=[0.74, 0.52, 0.42, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.63416752500001, 39.6266374)
FOOTPRINTS=[
 {'gersId': '18bd93c0-05b7-45fc-a5fd-4d16cb60aead', 'version': 5, 'outline': [[-111.6342515, 39.6265759], [-111.6340835, 39.6265759], [-111.6340836, 39.6266989], [-111.6342515, 39.6266989], [-111.6342515, 39.6265759]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000187c9a9397e85bc01b7b9ba333d04340badbf5d294e85bc01b7b9ba333d04340843b61d394e85bc037f867ab37d04340187c9a9397e85bc037f867ab37d04340187c9a9397e85bc01b7b9ba333d04340",-111.63416752500001,39.6266374)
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
    R=(CU-6.4,CU+6.4,CV-4.4,CV+4.4)
    s.box(R[0]-0.25,R[1]+0.25,R[2]-0.25,R[3]+0.25,0,0.65,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.65,6.3); s.roof_gable(R[0],R[1],R[2],R[3],6.3,9.2,axis='u',over=0.45)
    REAR=(CU-4.6,CU+4.6,R[3],R[3]+3.6); s.walls(REAR[0],REAR[1],REAR[2],REAR[3],0.65,3.6)
    s.roof_shed_v(REAR[0],REAR[1],REAR[2],REAR[3],4.5,3.6)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('S',[0.5],1.35,0.65,3.55,'door'); WIN('S',[0.18,0.82],1.2,1.25,3.85)
    WIN('S',[0.18,0.82],1.15,4.55,6.95,'arch'); WIN('S',[0.5],1.15,4.35,6.85,'door')
    WIN('N',[0.2,0.5,0.8],1.1,4.55,6.8); WIN('E',[0.5],1.1,1.25,3.85); WIN('W',[0.5],1.1,1.25,3.85)
    WIN('E',[0.5],1.0,4.6,6.7); WIN('W',[0.5],1.0,4.6,6.7); WIN('N',[0.3,0.7],1.05,1.2,3.2,r=REAR)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    for t in (0.18,0.5,0.82):  # triangular wall dormers flush with front wall, full scale
        u=R[0]+t*(R[1]-R[0]); s.walls(u-1.15,u+1.15,R[2]-0.12,R[2]+1.5,6.0,7.15)
        s.roof_gable(u-1.15,u+1.15,R[2]-0.12,R[2]+1.5,7.15,8.35,axis='v',over=0.18)
    s.band(R[0],R[1],R[2],R[3],5.92,6.32,mat='trim',off=0.16)  # ornate moulded cornice read
    CHIM(R[0]+0.55,CV,7.4,9.7,0.66); CHIM(R[1]-0.55,CV,7.4,9.7,0.66)
    PORCH('N',1.7,0.65,3.3,cols=4,span=(0.15,0.85),r=REAR)

    # Stage 5: Federal door sidelights, moulded cornice dentils, dormer arch windows, rear porch rail
    for dv in (-0.95,0.95): W(((CU+dv-0.28,R[2]),(CU+dv+0.28,R[2])),[0.5],0.42,0.9,3.3)
    s.brackets(((R[0],R[2]),(R[1],R[2])),5.9,n=16)  # dentils under moulded cornice
    for t in (0.18,0.5,0.82):
        u=R[0]+t*(R[1]-R[0]); W(((u-1.15,R[2]-0.12),(u+1.15,R[2]-0.12)),[0.5],0.95,6.25,7.6,'arch')
    s.rail(((CU-3.6,REAR[3]+1.65),(CU+3.6,REAR[3]+1.65)),1.05,1.9,n=13)
    for u in (R[0]+0.55,R[1]-0.55): s.box(u-0.48,u+0.48,CV-0.48,CV+0.48,8.9,9.18,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.3 m two-story, ridge 9.2 m; wall dormers break eave full height per photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
