#!/usr/bin/env python3
"""House at 818 South 1st Avenue (94001538), 818 S. 1st Ave., Phoenix.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-az8-13).
ca.1885 vernacular Victorian Gothic, rectangular 1-story wood frame 20x24ft, gable asphalt roof, wood foundation, wide shiplap siding, hip-roof veranda square posts, four principal-facade openings, off-center entry, boxed cornice/frieze, porthole gable ventilator, bracketed porch corbells, historic rear addition.
MATCH: chosen GERS 12a238fd-b9c3-42e1-8f49-8ebf6721a050 v2 score 20.5 dist 19.5m area 125m2; identity_held: assumptive nearest 19.5m west of point (faces east), score 20.5; shrunk to documented 20x24ft + rear addition.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90deg, front at +v; model centre offset (1.61,-0.60)m in uv so bbox stays within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94001538"; NAME='House at 818 South 1st Avenue'; GERS="12a238fd-b9c3-42e1-8f49-8ebf6721a050"
ANG=-90; EAVE=3.3; TOTAL=6.0; W=6.1; D=7.3; OU=1.613; OV=-0.597
WALL=[0.88, 0.85, 0.76, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="clapboard"
ANCHOR=(-112.07537177,33.43952463)
FOOTPRINTS=[{'gersId': '12a238fd-b9c3-42e1-8f49-8ebf6721a050', 'version': 2, 'outline': [[-112.0753306, 33.4395549], [-112.0754712, 33.4395539], [-112.0754704, 33.4394751], [-112.0753136, 33.4394762], [-112.0753143, 33.4395439], [-112.0753305, 33.4395438], [-112.0753306, 33.4395549]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d6d86f37d2045cc0f525c05543b840408df22785d4045cc025aa5c4d43b840403af4cc81d4045cc003f456b840b840406b3c22f0d1045cc0682f91c140b84040f4da11f3d1045cc001d479f942b840400c790437d2045cc06d14a3f842b84040d6d86f37d2045cc0f525c05543b84040",-112.07537177,33.43952463)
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
    range_p(s,OU,OV,6.1,7.3,3.3,6.0,'gable_v')  # main documented range, every range roofed
    range_p(s,OU+0,OV+-5.0,5.4,2.8,2.8,3.4,'shed')  # documented secondary range, roofed, valley at junction
    # Stage 2: openings/features, open colonnade porch
    F=((OU-3.05,OV+3.65),(OU+3.05,OV+3.65)); Bk=((OU+3.05,OV-3.65),(OU-3.05,OV-3.65))
    Lf=((OU-3.05,OV-3.65),(OU-3.05,OV+3.65)); Rt=((OU+3.05,OV+3.65),(OU+3.05,OV-3.65))
    openings(s,F,[0.16, 0.40, 0.90],0.80,1.05,2.55)  # front rhythm, flat dark panels proud with trim backing
    openings(s,Lf,[0.28, 0.72],0.85,1.05,2.55); openings(s,Rt,[0.28, 0.72],0.85,1.05,2.55)  # secondary elevations, same rhythm
    openings(s,Bk,[0.28, 0.72],0.85,1.05,2.55)
    strip(s,F,0.68,1.05,0.18,2.45,'door')
    strip(s,Bk,0.5,1.05,0.18,2.4,'door')
    porch_p(s,OU,OV+3.65,6.1,1.9,3.15,'front','hip')  # open colonnade porch
    # Stage 3: materials/refinement, documented chimneys/dormers only
    s.band(OU-3.05,OU+3.05,OV-3.65,OV+3.65,2.98,3.2199999999999998,mat='trim',off=0.07)  # cornice/frieze band
    s.win(F,0.5,0.62,4.0,4.8,'disc')  # gable ventilator/porthole as documented
    # Stage 5: bracketed corbells + square-post hip veranda
    s.brackets(((OU-3.05,OV+5.42),(OU+3.05,OV+5.42)),2.95,n=7)
    for uu in (OU-2.8,OU,OU+2.8): s.column(uu,OV+5.38,0.35,2.92,0.13)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 6.0m from nomination form, documented dimensions and photo proportion; Overture height not used for shrunk/merged footprints.",photo_credit="NRHP nomination Photos PDF")
def main():
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/stucco/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
