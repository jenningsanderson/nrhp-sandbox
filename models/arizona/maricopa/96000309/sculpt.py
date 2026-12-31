#!/usr/bin/env python3
"""Tovrea Castle (96000309), 5041 E. Van Buren, Phoenix.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-az8-13).
1928-30 Tovrea Castle, four-story octagonal tower in stepped tiers each smaller than below, crenelated/battlement parapets, roof decks, plaster-on-wood-frame smooth walls, simple wood casement windows, granite fieldstone/river cobble terraces, copper dome with flagpole.
MATCH: chosen GERS a1c837d3-d398-4ed1-85fd-094c629de1cf v2 score 55.0 dist 62.9m area 159m2; named Tovrea Castle footprint score 55.0 polygon-overlap; outbuildings/cottages/terraces not modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front at +v; model centre offset (0.02,2.06)m in uv so bbox stays within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96000309"; NAME='Tovrea Castle'; GERS="a1c837d3-d398-4ed1-85fd-094c629de1cf"
ANG=0; EAVE=11.2; TOTAL=14.6; W=11.6; D=16.1; OU=0.015; OV=2.057
WALL=[0.86, 0.8, 0.68, 1]; ROOF=[0.36, 0.54, 0.47, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-111.97172996,33.44816016)
FOOTPRINTS=[{'gersId': 'a1c837d3-d398-4ed1-85fd-094c629de1cf', 'version': 2, 'outline': [[-111.9717041, 33.4480879], [-111.9716753, 33.4481078], [-111.9716675, 33.4482041], [-111.9716914, 33.4482311], [-111.9717555, 33.4482335], [-111.9717843, 33.4482106], [-111.9717921, 33.4481143], [-111.9717695, 33.448092], [-111.9717041, 33.4480879]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e7b8646630fe5bc0dd1dbef15ab940402ff598ed2ffe5bc0900aad985bb9404082c5e1cc2ffe5bc070b77fc05eb940407c33203130fe5bc06ac6fda25fb94040520dfb3d31fe5bc05ebc1fb75fb940400ad1c6b631fe5bc03b5c06f75eb94040b7007ed731fe5bc05aaf33cf5bb940400470b37831fe5bc0b4cc22145bb94040e7b8646630fe5bc0dd1dbef15ab94040",-111.97172996,33.44816016)
T,_th=uv_transform(ANG)

def _panels(a,b,step=1.7):
    L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,math.ceil(L/step))
    return [((a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n),(a[0]+(b[0]-a[0])*(i+1)/n,a[1]+(b[1]-a[1])*(i+1)/n)) for i in range(n)]
def walls_p(s,u0,u1,v0,v1,h0,h1,mat="wall",sides="NESW"):
    segs=[]
    if "N" in sides: segs.append(((u0,v1),(u1,v1)))
    if "S" in sides: segs.append(((u1,v0),(u0,v0)))
    if "E" in sides: segs.append(((u1,v0),(u1,v1)))
    if "W" in sides: segs.append(((u0,v1),(u0,v0)))
    for a,b in segs:
        for p,q in _panels(a,b): s.seg(p,q,h0,h1,mat)
def strip(s,seg,t,w,h0,h1,kind="rect"):
    # flat dark opening, trim backing via win(); wide openings split <=1.05m sub-panels
    L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
    if kind=="door" or w<=1.1: s.win(seg,t,w,h0,h1,kind); return
    n=math.ceil(w/1.05); sw=w/n
    for i in range(n):
        tt=t+((i+0.5)/n-0.5)*w/L; s.win(seg,tt,sw-0.07,h0,h1)
def openings(s,seg,tt,w,h0,h1):
    for t in tt: strip(s,seg,t,w,h0,h1)
def roof_p(s,u0,u1,v0,v1,eave,total,kind):
    if kind=="flat":
        walls_p(s,u0,u1,v0,v1,eave,total,"wall")  # parapet
        n=max(1,math.ceil((u1-u0)/1.7))
        for i in range(n):
            a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
            s.box(a+0.10,b-0.10,v0+0.28,v1-0.28,total-0.22,total-0.08,mat="roof")  # pale inset flat roof
    elif kind in ("hip","thip"):
        inset=min(u1-u0,v1-v0)/2 if kind=="hip" else min(u1-u0,v1-v0)*0.34
        s.roof_hip(u0,u1,v0,v1,eave,total,inset,over=0.32)
        if kind=="thip": s.box((u0+u1)/2-inset*0.34,(u0+u1)/2+inset*0.34,(v0+v1)/2-inset*0.34,(v0+v1)/2+inset*0.34,total-0.1,total,mat="roof")
    elif kind=="shed":
        s.roof_shed_v(u0,u1,v0,v1,total,eave,over=0.25)
    else:
        s.roof_gable(u0,u1,v0,v1,eave,total,axis="u" if kind=="gable_u" else "v",over=0.32)
def range_p(s,cu,cv,w,d,eave,total,kind):
    walls_p(s,cu-w/2,cu+w/2,cv-d/2,cv+d/2,0,eave)
    roof_p(s,cu-w/2,cu+w/2,cv-d/2,cv+d/2,eave,total,kind)
def porch_p(s,cu,cv,w,depth,eave,side="front",roof="shed"):
    # open colonnade only: deck, columns, beam, roof; no porch walls
    if side=="front": u0,u1,v0,v1=cu-w/2,cu+w/2,cv,cv+depth
    elif side=="back": u0,u1,v0,v1=cu-w/2,cu+w/2,cv-depth,cv
    elif side=="left": u0,u1,v0,v1=cu-depth,cu,cv-w/2,cv+w/2
    else: u0,u1,v0,v1=cu,cu+depth,cv-w/2,cv+w/2
    s.box(u0,u1,v0,v1,0,0.35,mat="trim")
    if side in ("front","back"):
        vv=v1-0.18 if side=="front" else v0+0.18
        n=max(2,math.ceil(w/2.4)+1)
        for i in range(n): s.column(u0+0.25+(w-0.5)*i/(n-1),vv,0.35,eave-0.25,0.11)
        s.box(u0,u1,vv-0.14,vv+0.14,eave-0.42,eave-0.18,mat="trim")
        if roof=="hip": s.roof_hip(u0,u1,v0,v1,eave-0.18,eave+0.75,min(w,depth)*0.42,over=0.22)
        elif side=="front": s.roof_shed_v(u0,u1,v0,v1,eave+0.55,eave-0.15,over=0.22)
        else: s.roof_shed_v(u0,u1,v0,v1,eave-0.15,eave+0.55,over=0.22)
    else:
        uu=u0+0.18 if side=="left" else u1-0.18
        n=max(2,math.ceil(w/2.4)+1)
        for i in range(n): s.column(uu,v0+0.25+(w-0.5)*i/(n-1),0.35,eave-0.25,0.11)
        s.box(uu-0.14,uu+0.14,v0,v1,eave-0.42,eave-0.18,mat="trim")
        if side=="left": s.roof_shed_u(u0,u1,v0,v1,eave-0.15,eave+0.55,over=0.22)
        else: s.roof_shed_u(u0,u1,v0,v1,eave+0.55,eave-0.15,over=0.22)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.7)
    s.B.c=T(OU,OV)  # outward-normal centre = modelled building centre (shrunk/offset models)
    # Stage 1: footprint lock + massing, panelized walls/roofs
    # four octagonal stepped tiers, battlement parapets, pale terrace roofs, copper dome+flagpole
    tiers=[(5.4,0,3.1),(4.7,3.1,6.0),(3.8,6.0,8.8),(2.8,8.8,11.4)]
    for r,h0,h1 in tiers:
        pts=[(OU+r*math.cos(math.pi/8+i*math.pi/4),OV+r*math.sin(math.pi/8+i*math.pi/4)) for i in range(8)]
        s.prism(pts,h0,h1,mat='wall',cap='trim')
        for i in range(8):
            a=pts[i]; b=pts[(i+1)%8]
            for k in range(3):
                uu=a[0]+(b[0]-a[0])*(k+0.5)/3; vv=a[1]+(b[1]-a[1])*(k+0.5)/3
                s.box(uu-0.28,uu+0.28,vv-0.28,vv+0.28,h1,h1+0.42,mat='wall')  # battlement
    s.cone(OU,OV,2.0,11.4,13.9,mat='roof',seg=12)  # copper dome
    s.column(OU,OV,13.7,14.6,0.045,mat='trim')  # flagpole, within total
    # Stage 2: openings/features, open colonnade porch
    for r,h0,h1 in [(5.4,0,3.1),(4.7,3.1,6.0),(3.8,6.0,8.8),(2.8,8.8,11.4)]:
        pts=[(OU+r*math.cos(math.pi/8+i*math.pi/4),OV+r*math.sin(math.pi/8+i*math.pi/4)) for i in range(8)]
        for i in range(8): strip(s,(pts[i],pts[(i+1)%8]),0.5,0.85,h0+1.0,h0+2.3)
    strip(s,((OU-1.4,OV+5.15),(OU+1.4,OV+5.15)),0.5,1.2,0.15,2.5,'door')
    # Stage 3: materials/refinement, documented chimneys/dormers only

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.2m/total 14.6m from nomination form, documented dimensions and photo proportion; Overture height not used for shrunk/merged footprints.",photo_credit="NRHP nomination Photos PDF")
def main():
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/stucco/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
