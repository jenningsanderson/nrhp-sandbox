#!/usr/bin/env python3
"""Centerfield School and Meetinghouse (140 S. Main St., Centerfield).
Evidence: One-story oolitic limestone T-plan school/meetinghouse facing east to Main St; 1897 east wing with concave mansard (Second Empire), symmetrical five-bay east facade, arched windows/central double door, wide cornice, gablet over door, two bays on N/S sides of east wing; older west stem with steep E-W gable, three openings each N/S side, brick chimney at west end. Photos p.1 viewed (east front, mansard + gablet).
MATCH: Score 39.9, dist 0.1 m, 398 m2, margin 15.4 over City Hall candidate; accepted. T-plan trace 28.4x19.4 m; model volumes inset to documented T, not filling trace corners.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="00001068"; NAME='Centerfield School and Meetinghouse'; GERS="d7c067ea-9d50-49b6-b462-ac41dbc36243"
ANG=0; EAVE=4.6; TOTAL=7.2
WALL=[0.82, 0.76, 0.63, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="stone"
ANCHOR=(-111.81981327999999, 39.12361288)
FOOTPRINTS=[
 {'gersId': 'd7c067ea-9d50-49b6-b462-ac41dbc36243', 'version': 2, 'outline': [[-111.8197632, 39.1235525], [-111.8196521, 39.1235507], [-111.8196481, 39.1237067], [-111.8197714, 39.1237087], [-111.8197725, 39.1236671], [-111.8199038, 39.1236691], [-111.8199056, 39.1236018], [-111.8199753, 39.1236029], [-111.8199771, 39.1235363], [-111.8197637, 39.123533], [-111.8197632, 39.1235525]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000b79d110077f45bc0666b7d91d08f434041e6142e75f45bc0eff26382d08f4340a0ee4d1d75f45bc0e665039fd58f43408d4c762277f45bc0875dcaafd58f4340406a132777f45bc0ab0bd352d48f43406fb7c94d79f45bc04c039a63d48f4340aa73565579f45bc0065d0c2fd28f4340c741ae797af45bc06b984638d28f434003fe3a817af45bc0362f9809d08f4340ab7c2a0277f45bc0077de9edcf8f4340b79d110077f45bc0666b7d91d08f4340",-111.81981327999999,39.12361288)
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
    R=(CU+1.0,CU+11.0,CV-7.5,CV+7.5)  # 1897 east wing, mansard
    s.box(R[0]-0.2,R[1]+0.2,R[2]-0.2,R[3]+0.2,0,0.55,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.55,4.6)
    s.B.mansard_rect(R[0]-0.35,R[1]+0.35,R[2]-0.35,R[3]+0.35,4.6,7.2,2.6,mat='roof',bell=True)
    WING=(CU-13.0,CU+1.2,CV-4.6,CV+4.6)  # 1886 west stem
    s.walls(WING[0],WING[1],WING[2],WING[3],0.55,4.3)
    s.roof_gable(WING[0],WING[1],WING[2],WING[3],4.3,6.9,axis='u',over=0.35)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('E',[0.5],1.9,0.55,3.6,'door'); WIN('E',[0.14,0.32,0.68,0.86],1.05,1.15,3.55,'arch')
    WIN('N',[0.3,0.7],1.05,1.15,3.55,'arch'); WIN('S',[0.3,0.7],1.05,1.15,3.55,'arch')
    WIN('N',[0.2,0.5,0.8],0.95,1.2,3.3,r=WING); WIN('S',[0.2,0.5],0.95,1.2,3.3,r=WING)
    WIN('S',[0.82],1.05,0.55,3.1,'door',r=WING)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    s.band(R[0],R[1],R[2],R[3],4.25,4.62,mat='trim',off=0.14)  # wide Second Empire cornice
    s.pyramid(R[1]+0.1,CV,0.55,1.5,4.6,6.1)  # gablet over entry
    CHIM(WING[0]+0.7,CV,5.2,7.6,0.8); CHIM(CU+5.0,CV-5.6,5.4,7.8,0.7); CHIM(CU+5.0,CV+5.6,5.4,7.8,0.7)
    s.steps(((R[1],CV-2.0),(R[1],CV+2.0)),0.5,w=2.2,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6 m one-story walls; mansard top 7.2 m from photo proportion vs trace width.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
