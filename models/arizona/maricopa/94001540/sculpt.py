#!/usr/bin/env python3
"""Doughterty, J. B., and C. W. Peterson House (94001540), 2141--2143 W. Washington St., Phoenix.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-az8-13).
1899 Queen Anne, 2-story red brick 25x40ft shallow rectangular plan, random stone foundation, high-pitched hip-gable asphalt roof, facade corner turret with open 2nd-story balcony on wood columns and conical cap, facade verandah supporting 2nd-story balcony on turned posts, hipped ventilator dormer, intersecting gable with false half-timbering/stucco.
MATCH: chosen GERS 39b489bd-84d9-4585-8847-44a83c911cad v2 score 26.8 dist 13.2m area 383m2; identity_held: nearest footprint 383m2/32m long is merged lot building(s), score 26.8; shrunk to documented 25x40ft at front (north) end near point, turret modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front at +v; model centre offset (-1.13,7.69)m in uv so bbox stays within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94001540"; NAME='Doughterty, J. B., and C. W. Peterson House'; GERS="39b489bd-84d9-4585-8847-44a83c911cad"
ANG=0; EAVE=6.8; TOTAL=9.6; W=7.6; D=12.2; OU=-1.132; OV=7.689
WALL=[0.55, 0.24, 0.16, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="brick"
ANCHOR=(-112.10423550,33.44772500)
FOOTPRINTS=[{'gersId': '39b489bd-84d9-4585-8847-44a83c911cad', 'version': 2, 'outline': [[-112.1041717, 33.447579], [-112.1041717, 33.447871], [-112.1042993, 33.447871], [-112.1042993, 33.447579], [-112.1041717, 33.447579]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cc2ac7bfaa065cc02db0c7444ab94040cc2ac7bfaa065cc0d5e940d653b94040b99ff8d6ac065cc0d5e940d653b94040b99ff8d6ac065cc02db0c7444ab94040cc2ac7bfaa065cc02db0c7444ab94040",-112.10423550,33.44772500)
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
    range_p(s,OU,OV,7.6,12.2,6.8,9.6,'hip')  # main documented range, every range roofed
    range_p(s,OU+-1.2,OV+4.2,5.0,4.6,6.8,9.6,'gable_v')  # documented secondary range, roofed, valley at junction
    # Stage 2: openings/features, open colonnade porch
    F=((OU-3.8,OV+6.1),(OU+3.8,OV+6.1)); Bk=((OU+3.8,OV-6.1),(OU-3.8,OV-6.1))
    Lf=((OU-3.8,OV-6.1),(OU-3.8,OV+6.1)); Rt=((OU+3.8,OV+6.1),(OU+3.8,OV-6.1))
    openings(s,F,[0.16],0.85,1.0,2.6)  # front rhythm, flat dark panels proud with trim backing
    openings(s,Lf,[0.22, 0.50, 0.78],0.85,1.0,2.6); openings(s,Rt,[0.22, 0.50, 0.78],0.85,1.0,2.6)  # secondary elevations, same rhythm
    openings(s,Bk,[0.28, 0.72],0.85,1.0,2.6)
    openings(s,F,[0.16, 0.42],0.85,4.1,5.9)  # front rhythm, flat dark panels proud with trim backing
    openings(s,Lf,[0.22, 0.50, 0.78],0.85,4.1,5.9); openings(s,Rt,[0.22, 0.50, 0.78],0.85,4.1,5.9)  # secondary elevations, same rhythm
    openings(s,Bk,[0.28, 0.72],0.85,4.1,5.9)
    strip(s,F,0.42,1.05,0.18,2.45,'door')
    strip(s,Bk,0.5,1.05,0.18,2.4,'door')
    openings(s,((OU+-3.7,OV+6.5),(OU+1.3,OV+6.5)),[0.18, 0.82],0.85,1.05,2.5)
    openings(s,((OU+-3.7,OV+6.5),(OU+1.3,OV+6.5)),[0.18, 0.82],0.85,4.1,5.9)
    porch_p(s,OU-0.7,OV+6.1,5.93,1.9,3.45,'front','shed')  # verandah
    # Stage 3: materials/refinement, documented chimneys/dormers only
    s.box(OU-0.7-2.964,OU-0.7+2.964,OV+6.1,OV+6.1+1.9,3.55,3.72,mat='trim')  # balcony deck over verandah
    s.rail(((OU-0.7-2.964,OV+6.1+1.82),(OU-0.7+2.964,OV+6.1+1.82)),3.72,4.55,n=9)
    for uu in (OU-0.7-2.964+0.25,OU-0.7,OU-0.7+2.964-0.25): s.column(uu,OV+6.1+1.68,3.72,6.55,0.10)
    s.roof_shed_v(OU-0.7-2.964,OU-0.7+2.964,OV+6.1,OV+6.1+1.95,6.9,6.45,over=0.2)
    s.cyl(OU+3.8-0.4,OV+6.1-0.4,1.55,0,3.6,mat='wall',seg=12)  # facade corner turret, lower
    for a in (0.3,1.1,1.9): s.column(OU+3.8-0.4+1.35*math.cos(a),OV+6.1-0.4+1.35*math.sin(a),3.6,6.3,0.10)  # open 2nd-story turret balcony
    s.box(OU+3.8-1.95,OU+3.8+1.15,OV+6.1-1.95,OV+6.1+1.15,3.5,3.68,mat='trim')
    s.cone(OU+3.8-0.4,OV+6.1-0.4,1.95,6.3,9.6,mat='roof',seg=12)  # conical turret cap within total
    s.band(OU-3.8,OU+3.8,OV-6.1,OV+6.1,6.4799999999999995,6.72,mat='trim',off=0.07)  # cornice/frieze band
    s.dormer(OU+1.8,OV+6.1-1.15,'N',6.25,w=1.5,h=1.45,depth=1.7)  # documented dormer, closed on front slope
    # Stage 5: turret balcony, verandah/2nd balcony, false half-timber gable, chimney
    s.cyl(OU+3.4,OV+5.7,1.70,3.68,4.05,mat='trim',seg=12)
    s.rail(((OU+1.85,OV+7.25),(OU+4.95,OV+7.25)),4.05,4.95,n=7)
    for a in (0.2,0.9,1.6): s.column(OU+3.4+1.55*math.cos(a),OV+5.7+1.55*math.sin(a),4.05,6.35,0.11)
    s.cone(OU+3.4,OV+5.7,2.05,6.30,9.55,mat='roof',seg=12)
    for uu in (OU-3.35,OU-0.7,OU+1.95): s.column(uu,OV+7.82,0.35,3.35,0.11)
    s.rail(((OU-3.6,OV+7.92),(OU+2.2,OV+7.92)),3.72,4.60,n=11)
    for uu in (OU-2.9,OU-1.2,OU+0.5): s.box(uu-0.09,uu+0.09,OV+6.52,OV+6.62,6.85,8.55,mat='trim')
    s.box(OU-3.55,OU+1.15,OV+6.52,OV+6.62,7.62,7.80,mat='trim')
    s.chimney(OU,OV-2.5,6.8,9.6,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.6m from nomination form, documented dimensions and photo proportion; Overture height not used for shrunk/merged footprints.",photo_credit="NRHP nomination Photos PDF")
def main():
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/stucco/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
