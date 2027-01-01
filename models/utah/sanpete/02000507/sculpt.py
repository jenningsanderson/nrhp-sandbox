#!/usr/bin/env python3
"""Fairview Amusement Hall (75 S. State St., Fairview).
Evidence: One-story brick amusement/dance hall c.1927, bow-truss roof hidden behind rectangular west parapet + stepped rear parapet; west facade three bays divided by brick pilasters, center bay narrower/taller with recessed double doors + transom, flanking bays two windows each with concrete false-window frames above, Greek-cross pilaster caps; N/S sides seven bays with six pilasters, factory sash windows, front pilasters rise as chimneys; rear blank with central corbelled chimney. Photos p.1 viewed (west facade).
MATCH: Named 'Peterson Dance Hall', score 90, point-in-footprint, 886 m2, margin 67; accepted. Trace 53.1x24.3 m includes rear pavilions; hall modelled at documented open-hall scale inset, pavilions omitted.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow the documented bay rhythm;
gaps/inference labelled in Evidence."""
import math, sys
from pathlib import Path
REF="02000507"; NAME='Fairview Amusement Hall'; GERS="6b9a5881-db07-44da-894d-cb97428268ae"
ANG=0; EAVE=7.6; TOTAL=8.6
WALL=[0.62, 0.42, 0.34, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.08, 0.12, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-111.43870128666667, 39.62706745333333)
FOOTPRINTS=[
 {'gersId': '6b9a5881-db07-44da-894d-cb97428268ae', 'version': 2, 'outline': [[-111.4387693, 39.6271408], [-111.4391499, 39.627142], [-111.4391506, 39.627012], [-111.4387663, 39.6270107], [-111.4387665, 39.6269703], [-111.4386144, 39.6269698], [-111.4386143, 39.6269945], [-111.438551, 39.6269943], [-111.4385327, 39.6269943], [-111.4385313, 39.6270963], [-111.4385504, 39.6270963], [-111.4385504, 39.6271062], [-111.4386018, 39.6271064], [-111.4386013, 39.6271887], [-111.4387691, 39.6271892], [-111.4387693, 39.6271408]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000497fd4cb14dc5bc05ffe542646d04340aba22e081bdc5bc059f9653046d0434034411e0b1bdc5bc08b19e1ed41d0434090453fbf14dc5bc0fc5ef9e241d04340250516c014dc5bc01b08139040d0434080e3214212dc5bc0324ae18b40d04340b583b64112dc5bc0cd22145b41d0434033a8363811dc5bc0a3a3665941d04340802e75eb10dc5bc0a3a3665941d043406ef195e510dc5bc0a7f809b144d043407469b23511dc5bc0a7f809b144d043407469b23511dc5bc0360f160445d04340dfbd480d12dc5bc0608ec30545d04340ebde2f0b12dc5bc0db7525b847d04340b4bffdca14dc5bc0c33357bc47d04340497fd4cb14dc5bc05ffe542646d04340",-111.43870128666667,39.62706745333333)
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
    R=(CU-19.0,CU+19.0,CV-10.5,CV+10.5)
    s.box(R[0]-0.25,R[1]+0.25,R[2]-0.25,R[3]+0.25,0,0.7,mat='trim')
    s.walls(R[0],R[1],R[2],R[3],0.7,7.6)
    s.box(R[0]-0.15,R[1]+0.15,R[2]-0.15,R[3]+0.15,7.35,7.65,mat='roof')  # bow roof hidden behind parapet, flat read
    s.walls(R[0]-0.65,R[0],CV-4.2,CV+4.2,0.7,9.0)  # taller center west bay
    # Stage 2: openings/features (dense regular documented bay rhythm, dark glass)
    WIN('W',[0.5],2.2,0.7,4.0,'door')
    for t in (0.16,0.28,0.72,0.84): WIN('W',[t],1.5,1.6,4.4); WIN('W',[t],1.5,5.2,7.0)
    for i in range(7):
        t=0.095+i*0.135; WIN('N',[t],1.45,2.0,5.6); WIN('S',[t],1.45,2.0,5.6)  # seven side bays
    WIN('S',[0.72],1.15,0.7,3.4,'door')
    # Stage 3: materials/refinement (wall baseColorFactor in main, trim/brackets/chimneys)
    for v in (R[2],CV-4.2,CV+4.2,R[3]): s.box(R[0]-0.78,R[0]+0.05,v-0.55,v+0.55,0.7,8.35,mat='wall')  # proud west pilasters
    for i in range(7):
        u=R[0]+2.0+i*5.7; s.box(u-0.4,u+0.4,R[2]-0.35,R[2]+0.1,0.7,7.9,mat='wall'); s.box(u-0.4,u+0.4,R[3]-0.1,R[3]+0.35,0.7,7.9,mat='wall')
    CHIM(R[0]+2.0,R[2]+0.2,6.5,8.9,0.62); CHIM(R[0]+2.0,R[3]-0.2,6.5,8.9,0.62); CHIM(R[1]-0.2,CV,3.0,8.8,0.7)
    s.band(R[0],R[1],R[2],R[3],7.25,7.62,mat='trim',off=0.1)
    s.steps(((R[0]-0.5,CV-2.4),(R[0]-0.5,CV+2.4)),0.5,w=2.6,top=0.7,n=4)

    # Stage 5: Greek-cross pilaster caps, concrete false-window frames, stepped rear parapet
    for v in (R[2],CV-4.2,CV+4.2,R[3]):
        s.box(R[0]-0.85,R[0]-0.55,v-0.16,v+0.16,8.3,9.15,mat='trim')
        s.box(R[0]-0.85,R[0]-0.55,v-0.52,v+0.52,8.62,8.9,mat='trim')  # cross arm
    for t in (0.16,0.28,0.72,0.84):
        v=R[2]+t*(R[3]-R[2])
        s.box(R[0]-0.34,R[0]-0.2,v-0.92,v+0.92,5.05,7.15,mat='trim')  # false-window frame panel
        s.box(R[0]-0.42,R[0]-0.32,v-0.68,v+0.68,5.3,6.9,mat='wall')
    for i,hh in enumerate((8.7,8.25,7.85)):
        for sgn in (-1,1):
            a=CV+sgn*i*3.4; b=CV+sgn*(i+1)*3.4
            s.box(R[1]-0.45,R[1]+0.08,min(a,b),max(a,b),7.6,hh,mat='wall')  # stepped rear parapet
    s.box(R[0]-0.72,R[0]-0.55,CV-4.2,CV+4.2,8.55,9.0,mat='trim')  # center-bay cap band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet eave 7.6 m, center bay 8.6 m from photo proportion vs hall length; bow roof below parapet.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    # near-white wall texture + baseColorFactor=WALL: wall colour reads with/without texture sampling
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
