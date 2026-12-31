#!/usr/bin/env python3
"""Housing Storage Supply Warehouse (95000746), Jct. of 11th and A Sts., NW corner, Williams AFB, Mesa.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-az8-13).
1941 Housing Storage Supply Warehouse S-726, rectangular 1-story wood frame 150x60ft, raised floor concrete foundation/piers, gable rolled-asphalt roof, wood shiplap (T1-11 south), eight sliding loading-dock doors (four wood batten north, four metal south with wood docks), 6/6 wood windows.
MATCH: chosen GERS c628f7c4-b6b9-4c89-8ab9-e1ce588e50f5 v1 score 90.0 dist 0.0m area 934m2; defensible match.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front at +v; model centre offset (0.79,0.08)m in uv so bbox stays within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95000746"; NAME='Housing Storage Supply Warehouse'; GERS="c628f7c4-b6b9-4c89-8ab9-e1ce588e50f5"
ANG=0; EAVE=4.4; TOTAL=7.6; W=45.7; D=18.3; OU=0.790; OV=0.082
WALL=[0.76, 0.7, 0.58, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="clapboard"
ANCHOR=(-111.68117475,33.30401730)
FOOTPRINTS=[{'gersId': 'c628f7c4-b6b9-4c89-8ab9-e1ce588e50f5', 'version': 1, 'outline': [[-111.6809201, 33.3041091], [-111.6814326, 33.3041026], [-111.6814294, 33.3039255], [-111.6809169, 33.303932], [-111.6809201, 33.3041091]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000192ce63194eb5bc03f75070ceda6404068db7a979ceb5bc075d080d5eca640401be20e8a9ceb5bc0d175e107e7a64040cc327a2494eb5bc09c1a683ee7a64040192ce63194eb5bc03f75070ceda64040",-111.68117475,33.30401730)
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
    range_p(s,OU,OV,45.7,18.3,4.4,7.6,'gable_u')  # main documented range, every range roofed
    # Stage 2: openings/features, open colonnade porch
    F=((OU-22.85,OV+9.15),(OU+22.85,OV+9.15)); Bk=((OU+22.85,OV-9.15),(OU-22.85,OV-9.15))
    Lf=((OU-22.85,OV-9.15),(OU-22.85,OV+9.15)); Rt=((OU+22.85,OV+9.15),(OU+22.85,OV-9.15))
    for t in (0.14,0.38,0.62,0.86): strip(s,F,t,3.4,0.35,3.3); strip(s,Bk,t,3.4,0.35,3.3)  # 4+4 sliding loading doors, sub-panels <=1.05m
    openings(s,F,[0.26, 0.5, 0.74],1.0,1.5,3.0); openings(s,Bk,[0.26, 0.5, 0.74],1.0,1.5,3.0)
    openings(s,Lf,[0.049, 0.178, 0.307, 0.436, 0.564, 0.693, 0.822, 0.951],1.0,1.5,3.0); openings(s,Rt,[0.049, 0.178, 0.307, 0.436, 0.564, 0.693, 0.822, 0.951],1.0,1.5,3.0)
    # Stage 3: materials/refinement, documented chimneys/dormers only
    for t in (0.14,0.38,0.62,0.86): s.box(OU-W/2+W*t-2.0,OU-W/2+W*t+2.0,OV-D/2-1.7,OV-D/2,0,0.55,mat='trim')  # south wood loading docks
    s.band(OU-22.85,OU+22.85,OV-9.15,OV+9.15,4.08,4.32,mat='trim',off=0.07)  # cornice/frieze band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.6m from nomination form, documented dimensions and photo proportion; Overture height not used for shrunk/merged footprints.",photo_credit="NRHP nomination Photos PDF")
def main():
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/stucco/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=3,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
