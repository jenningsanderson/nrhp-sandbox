#!/usr/bin/env python3
"""Faux, Jabez, House And Barn (UT 132, Moroni).
Evidence: Two-story stone/brick residence, rectangular plan, broadside west entry, full-length one-story front porch, symmetrical front central door flanked by windows + three upper windows, segmental-arch bays, 1/1 sash, bracket cornice, scalloped bargeboards, end chimneys, rear one-story addition+porch; barn also listed (not modelled). Photos p.1 viewed (front porch + gable end).
MATCH: Assumptive identity held: two equal 156 m2 candidates (house+barn pair); chosen northern 20.3 m, score 19.7, as house by proximity/frontage, southern 26.1 m rejected as likely barn. Identity held explicitly.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="76001835"; NAME='Faux, Jabez, House And Barn'; GERS="fb8d7f8a-31b1-49f0-9711-16872191b737"
ANG=0; EAVE=6.4; TOTAL=9.0
WALL=[0.78, 0.64, 0.5, 1]; ROOF=[0.45, 0.36, 0.28, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.590828525, 39.533082925)
FOOTPRINTS=[
 {'gersId': 'fb8d7f8a-31b1-49f0-9711-16872191b737', 'version': 5, 'outline': [[-111.5908345, 39.5329899], [-111.5907445, 39.533017], [-111.5908226, 39.5331759], [-111.5909125, 39.5331489], [-111.5908345, 39.5329899]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004eb6813bd0e55bc095cc560339c44340aef204c2cee55bc0249babe639c44340362f9809d0e55bc0f8c19e1b3fc443400c93a982d1e55bc0feb220393ec443404eb6813bd0e55bc095cc560339c44340",-111.590828525,39.533082925)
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
    R=(CU-5.2,CU+5.2,CV-6.8,CV+6.8)
    s.box(R[0]-0.25,R[1]+0.25,R[2]-0.25,R[3]+0.25,0,0.6,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.6,6.4); s.roof_gable(R[0],R[1],R[2],R[3],6.4,9.0,axis='v',over=0.45)
    REAR=(R[1],R[1]+3.4,CV-4.2,CV+4.2); s.walls(REAR[0],REAR[1],REAR[2],REAR[3],0.6,3.5)
    s.roof_shed_u(REAR[0],REAR[1],REAR[2],REAR[3],4.3,3.5)
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('W',[0.5],1.3,0.6,3.5,'door'); WIN('W',[0.2,0.8],1.15,1.25,3.85,'arch')
    WIN('W',[0.2,0.5,0.8],1.1,4.55,6.85,'arch')
    WIN('N',[0.3],1.05,1.25,3.8); WIN('N',[0.72],1.0,4.6,6.8); WIN('S',[0.7],1.05,1.25,3.8); WIN('S',[0.28],1.0,4.6,6.8)
    WIN('E',[0.3,0.7],1.05,1.2,3.2,r=REAR)
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    PORCH('W',2.2,0.6,3.85,cols=7,span=(0.03,0.97))
    s.band(R[0],R[1],R[2],R[3],6.02,6.42,mat='trim',off=0.13); s.brackets(((R[0],R[3]),(R[0],R[2])),6.0,n=12)
    CHIM(CU,R[2]+0.55,7.6,9.55,0.66); CHIM(CU,R[3]-0.55,7.6,9.55,0.66)

    # Stage 5: segmental-arch heads, scalloped bargeboards, porch spindle rail, rear porch
    for t in (0.2,0.5,0.8):
        v=R[2]+t*(R[3]-R[2]); s.box(R[0]-0.14,R[0]+0.02,v-0.72,v+0.72,6.88,7.12,mat='trim')
    for vv in (R[2],R[3]):  # scalloped bargeboards on N/S gable ends (stepped read)
        for sgn in (-1,1):
            for i in range(5):
                u=CU+sgn*(0.6+i*0.95); hh=8.8-i*0.48
                s.box(u-0.42,u+0.42,vv-0.16,vv+0.16,hh,hh+0.15,mat='trim')
    s.rail(((R[0]-2.15,R[2]+0.7),(R[0]-2.15,R[3]-0.7)),1.0,1.85,n=17)
    PORCH('E',1.7,0.6,3.25,cols=5,span=(0.1,0.9),r=REAR)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4 m two-story, ridge 9.0 m from photo.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
