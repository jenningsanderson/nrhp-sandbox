#!/usr/bin/env python3
"""Bessey, Anthonv W., House (Off U.S. 89, Manti).
Evidence: 1.5-story square-cabin stone house 22x17 ft, oolite limestone coursed ashlar facade, simple gable, stone north fireplace/chimney, asymmetrical facade central door windows only north side + half window above, blank south of door, one-story plastered adobe rear west room gabled. Photos p.1 viewed (asymmetrical facade + gable end).
MATCH: REASSIGNED identity held: point-in candidate 359 m2 rectangle 26x14.4 m rejected oversize/merged vs documented 22x17 ft + rear room (~55 m2); chosen 100 m2 candidate 15.3 m north, 11.7x8.5 m, convergent with house+rear room. Duplicate/merged trace flagged.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="80003947"; NAME='Bessey, Anthonv W., House'; GERS="47e18f9a-144f-4f34-96e8-4b22699b7521"
ANG=0; EAVE=4.3; TOTAL=6.9
WALL=[0.82, 0.76, 0.63, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="ashlar"
ANCHOR=(-111.643237475, 39.271692375)
FOOTPRINTS=[
 {'gersId': '47e18f9a-144f-4f34-96e8-4b22699b7521', 'version': 5, 'outline': [[-111.6433054, 39.2716539], [-111.6431695, 39.2716539], [-111.6431695, 39.2717309], [-111.6433055, 39.2717308], [-111.6433054, 39.2716539]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c69569ea2be95bc0592a148ec5a24340381268b029e95bc0592a148ec5a24340381268b029e95bc005680014c8a2434090f5d4ea2be95bc070a82913c8a24340c69569ea2be95bc0592a148ec5a24340",-111.643237475,39.271692375)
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
    R=(CU-1.2,CU+5.4,CV-3.4,CV+3.4)  # 22x17 ft main cabin approx
    s.box(CU-5.8,CU+5.8,R[2]-0.2,R[3]+0.2,0,0.5,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.5,4.3); s.roof_gable(R[0],R[1],R[2],R[3],4.3,6.9,axis='u',over=0.4)
    REAR=(CU-5.6,R[0],CV-2.7,CV+2.7); s.walls(REAR[0],REAR[1],REAR[2],REAR[3],0.5,3.3,mat='trim')  # plastered adobe rear vs stone cabin
    s.roof_gable(REAR[0],REAR[1],REAR[2],REAR[3],3.3,5.1,axis='u',over=0.32)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('S',[0.5],1.25,0.5,3.25,'door'); WIN('S',[0.78],1.05,1.25,3.5); WIN('S',[0.78],0.85,4.55,5.55)
    WIN('N',[0.3,0.7],1.0,1.25,3.45); WIN('E',[0.5],1.0,1.25,3.45); WIN('W',[0.5],1.0,1.2,3.1,r=REAR)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    CHIM(CU+2.1,R[3]-0.45,3.4,7.05,0.68); CHIM(REAR[0]+0.7,CV,4.2,5.75,0.55)  # stone north chimney, seated/scaled
    s.box(CU+1.15,CU+3.05,R[2]-1.15,R[2],3.35,3.58,mat='roof')  # door canopy
    s.band(R[0],R[1],R[2],R[3],4.0,4.32,mat='trim',off=0.1)

    # Stage 5: asymmetrical piercing emphasis (blank south), stone fireplace breast, lintels
    s.box(CU+1.45,CU+2.75,R[3]-0.95,R[3]+0.05,0.5,4.3,mat='wall')  # north fireplace breast
    for t in (0.5,0.78):
        u=R[0]+t*(R[1]-R[0]); s.box(u-0.75,u+0.75,R[2]-0.16,R[2]+0.02,3.52,3.78,mat='trim')
    s.band(REAR[0],REAR[1],REAR[2],REAR[3],3.02,3.32,mat='wall',off=0.09)
    WIN('S',[0.5],0.9,1.2,3.0,r=REAR)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.3 m, ridge 6.9 m 1.5-story square cabin.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
