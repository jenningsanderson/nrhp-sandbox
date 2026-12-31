#!/usr/bin/env python3
"""Phoenix Elementary School District No. 1 Administration Building (95001076), 331 N. First Ave., Phoenix.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-az8-13).
1917 Neo-Classical Revival Board of Education Building, 2-story rectangular brick main body ~40x75ft, hard-faced yellow-ochre clay brick facade/sides, red brick rear, hip roof behind blocking course over metal enclosed cornice, 1-story rear storeroom extended with loading dock/garage under parapet/gabled roof, central entry up three semicircular steps, paired double casements symmetric each side both floors, 8-lite wood casements, 2nd-floor double doors in semicircular arch.
MATCH: chosen GERS ce344164-a40d-41e8-8968-ed45a3d155a2 v2 score 34.4 dist 5.6m area 3948m2; identity_held: nearest footprint is 3948m2/113.6m The Maeve Central Station tower (replacement/merged), score 34.4; shrunk to documented 40x75ft 2-story block + 1-story rear storeroom/garage within footprint, offset toward NRHP point.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90deg, front at +v; model centre offset (24.45,1.54)m in uv so bbox stays within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95001076"; NAME='Phoenix Elementary School District No. 1 Administration Building'; GERS="ce344164-a40d-41e8-8968-ed45a3d155a2"
ANG=90; EAVE=8.0; TOTAL=10.4; W=12.2; D=22.9; OU=24.450; OV=1.539
WALL=[0.72, 0.54, 0.3, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="brick"
ANCHOR=(-112.07430043,33.45191020)
FOOTPRINTS=[{'gersId': 'ce344164-a40d-41e8-8968-ed45a3d155a2', 'version': 2, 'outline': [[-112.0745704, 33.4522636], [-112.0745773, 33.4515605], [-112.0740304, 33.4515567], [-112.0740236, 33.45226], [-112.0745704, 33.4522636]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fa4fedc2c5045cc0eb950dc6e3b940408921dedfc5045cc02cd505bcccb940403aba00eabc045cc01465259cccb9404076487bcdbc045cc0fda4daa7e3b94040fa4fedc2c5045cc0eb950dc6e3b94040",-112.07430043,33.45191020)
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
    range_p(s,OU,OV,12.2,22.9,8.0,10.4,'hip')  # main documented range, every range roofed
    range_p(s,OU+0,OV+-19.0,10.0,15.8,4.4,6.2,'gable_v')  # documented secondary range, roofed, valley at junction
    # Stage 2: openings/features, open colonnade porch
    F=((OU-6.1,OV+11.45),(OU+6.1,OV+11.45)); Bk=((OU+6.1,OV-11.45),(OU-6.1,OV-11.45))
    Lf=((OU-6.1,OV-11.45),(OU-6.1,OV+11.45)); Rt=((OU+6.1,OV+11.45),(OU+6.1,OV-11.45))
    openings(s,F,[0.16, 0.30, 0.70, 0.84],0.80,1.0,2.6)  # front rhythm, flat dark panels proud with trim backing
    openings(s,Lf,[0.14, 0.32, 0.50, 0.68, 0.86],0.85,1.0,2.6); openings(s,Rt,[0.14, 0.32, 0.50, 0.68, 0.86],0.85,1.0,2.6)  # secondary elevations, same rhythm
    openings(s,Bk,[0.22, 0.50, 0.78],0.85,1.0,2.6)
    openings(s,F,[0.16, 0.30, 0.70, 0.84],0.80,4.1,5.9)  # front rhythm, flat dark panels proud with trim backing
    openings(s,Lf,[0.14, 0.32, 0.50, 0.68, 0.86],0.85,4.1,5.9); openings(s,Rt,[0.14, 0.32, 0.50, 0.68, 0.86],0.85,4.1,5.9)  # secondary elevations, same rhythm
    openings(s,Bk,[0.22, 0.50, 0.78],0.85,4.1,5.9)
    strip(s,F,0.465,0.82,0.18,2.45,'door'); strip(s,F,0.535,0.82,0.18,2.45,'door')  # central double entry, leaves <=1.1m
    strip(s,Bk,0.5,1.05,0.18,2.4,'door')
    openings(s,((OU+-5.0,OV+-11.1),(OU+5.0,OV+-11.1)),[],0.85,1.05,2.5)  # interior junction, no opening
    openings(s,((OU+5.0,OV+-26.9),(OU+-5.0,OV+-26.9)),[0.28, 0.72],0.85,1.05,2.5)
    # Stage 3: materials/refinement, documented chimneys/dormers only
    s.band(OU-6.1,OU+6.1,OV-11.45,OV+11.45,7.68,7.92,mat='trim',off=0.07)  # cornice/frieze band
    s.steps(F,0.5,w=3.2,top=0.55,n=3)  # semicircular entry steps simplified
    s.band(OU-6.1,OU+6.1,OV-11.45,OV+11.45,7.35,7.95,mat='trim',off=0.12)  # enclosed Neo-Classical cornice/blocking course
    # Stage 5: blocking course/metal cornice hiding hip, central arch, semicircular steps
    s.band(OU-6.1,OU+6.1,OV-11.45,OV+11.45,7.95,8.75,mat='wall',off=0.16)
    s.band(OU-6.1,OU+6.1,OV-11.45,OV+11.45,8.75,8.95,mat='trim',off=0.20)
    s.win(F,0.5,1.05,4.05,6.05,'arch')
    s.cyl(OU,OV+11.45,1.85,0,0.28,mat='trim',seg=16); s.cyl(OU,OV+11.45,1.45,0.28,0.52,mat='trim',seg=16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 10.4m from nomination form, documented dimensions and photo proportion; Overture height not used for shrunk/merged footprints.",photo_credit="NRHP nomination Photos PDF")
def main():
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/stucco/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
