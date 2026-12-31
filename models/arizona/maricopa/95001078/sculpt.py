#!/usr/bin/env python3
"""Verde Park Pumphouse (95001078), Jct. of 9th St. and Van Buren Ave., Phoenix.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-az8-13).
1937 Verde Park Pumphouse, 1-story red brick Period Revival, flat built-up roof with surrounding parapet, concrete slab, common bond with recessed header courses surrounding building, entrance about ground level, simple rectangular plan.
MATCH: chosen GERS c9e4c8af-d707-4fba-83ee-30d1a596cacf v2 score 13.0 dist 27.0m area 37m2; identity_held: rejected name-similar Grand Pyramid House 342m away; chosen nearest small 37m2 footprint 27m west, score 13.0, size fits pumphouse; identity unverified.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90deg, front at +v; model centre offset (0.00,0.00)m in uv so bbox stays within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95001078"; NAME='Verde Park Pumphouse'; GERS="c9e4c8af-d707-4fba-83ee-30d1a596cacf"
ANG=90; EAVE=4.2; TOTAL=4.7; W=5.6; D=5.9; OU=0.003; OV=0.000
WALL=[0.55, 0.24, 0.16, 1]; ROOF=[0.78, 0.76, 0.7, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="brick"
ANCHOR=(-112.06138345,33.45245843)
FOOTPRINTS=[{'gersId': 'c9e4c8af-d707-4fba-83ee-30d1a596cacf', 'version': 2, 'outline': [[-112.0613515, 33.4524865], [-112.0614152, 33.4524867], [-112.0614154, 33.4524303], [-112.0613517, 33.4524302], [-112.0613515, 33.4524865]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e083d72eed035cc0d5b0df13ebb940408cde043aee035cc0ff2f8d15ebb94040219edb3aee035cc0181c6f3ce9b940407543ae2fed035cc0835c983be9b94040e083d72eed035cc0d5b0df13ebb94040",-112.06138345,33.45245843)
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
    range_p(s,OU,OV,5.6,5.9,4.2,4.7,'flat')  # main documented range, every range roofed
    # Stage 2: openings/features, open colonnade porch
    F=((OU-2.8,OV+2.95),(OU+2.8,OV+2.95)); Bk=((OU+2.8,OV-2.95),(OU-2.8,OV-2.95))
    Lf=((OU-2.8,OV-2.95),(OU-2.8,OV+2.95)); Rt=((OU+2.8,OV+2.95),(OU+2.8,OV-2.95))
    openings(s,F,[],0.85,1.05,2.55)  # front rhythm, flat dark panels proud with trim backing
    openings(s,Lf,[0.50],0.80,1.05,2.25); openings(s,Rt,[0.50],0.80,1.05,2.25)  # secondary elevations, same rhythm
    openings(s,Bk,[0.50],0.80,1.05,2.25)
    strip(s,F,0.5,1.05,0.18,2.45,'door')
    strip(s,Bk,0.5,1.05,0.18,2.4,'door')
    # Stage 3: materials/refinement, documented chimneys/dormers only
    s.band(OU-2.8,OU+2.8,OV-2.95,OV+2.95,3.8800000000000003,4.12,mat='trim',off=0.07)  # cornice/frieze band
    for hh in (1.35,2.65): s.band(OU-2.8,OU+2.8,OV-2.95,OV+2.95,hh,hh+0.10,mat='trim',off=0.03)  # header courses subdued  # recessed header courses
    # Stage 5: parapet cap, ground-level entry steps
    s.band(OU-2.8,OU+2.8,OV-2.95,OV+2.95,4.18,4.42,mat='wall',off=0.10)
    s.steps(F,0.5,w=1.7,top=0.32,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 4.7m from nomination form, documented dimensions and photo proportion; Overture height not used for shrunk/merged footprints.",photo_credit="NRHP nomination Photos PDF")
def main():
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/stucco/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
