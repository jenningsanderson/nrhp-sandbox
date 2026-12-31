#!/usr/bin/env python3
"""Laveen School Auditorium (96000040), 5001 W. Dobbins Rd., Laveen.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-az8-13).
1940 Laveen School Auditorium, adobe with stucco walls, concrete foundation, wood-shingle roof with asphalt over, tall auditorium volume, main entrance with inconspicuous hipped-gable porch roof on campus elevation, replacement solid doors at ends, wooden/metal casement windows, basement casements, flue/chimney in photo.
MATCH: chosen GERS 295039c6-d92b-4644-9090-af41c0e51fb5 v3 score 64.3 dist 0.7m area 251m2; named footprint score 64.3; entrance orientation inferred from photo/campus elevation.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front at +v; model centre offset (0.22,-0.77)m in uv so bbox stays within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96000040"; NAME='Laveen School Auditorium'; GERS="295039c6-d92b-4644-9090-af41c0e51fb5"
ANG=0; EAVE=4.8; TOTAL=7.4; W=10.6; D=19.0; OU=0.221; OV=-0.766
WALL=[0.78, 0.63, 0.46, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-112.16824405,33.36251843)
FOOTPRINTS=[{'gersId': '295039c6-d92b-4644-9090-af41c0e51fb5', 'version': 3, 'outline': [[-112.1681836, 33.3626187], [-112.1683051, 33.3626159], [-112.1683066, 33.3624183], [-112.1681809, 33.3624208], [-112.1681836, 33.3626187]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004f6e2585c30a5cc082b5204a6aae40400010c182c50a5cc03bc1a3326aae4040dcac0b89c50a5cc068fc0cb963ae4040f553d279c30a5cc0f1b105ce63ae40404f6e2585c30a5cc082b5204a6aae4040",-112.16824405,33.36251843)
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
    range_p(s,OU,OV,10.6,19.0,4.8,7.4,'gable_v')  # main documented range, every range roofed
    # Stage 2: openings/features, open colonnade porch
    F=((OU-5.3,OV+9.5),(OU+5.3,OV+9.5)); Bk=((OU+5.3,OV-9.5),(OU-5.3,OV-9.5))
    Lf=((OU-5.3,OV-9.5),(OU-5.3,OV+9.5)); Rt=((OU+5.3,OV+9.5),(OU+5.3,OV-9.5))
    openings(s,F,[0.20, 0.80],0.85,1.55,3.15)  # front rhythm, flat dark panels proud with trim backing
    openings(s,Lf,[0.18, 0.42, 0.66, 0.88],0.85,1.55,3.15); openings(s,Rt,[0.18, 0.42, 0.66, 0.88],0.85,1.55,3.15)  # secondary elevations, same rhythm
    openings(s,Bk,[0.28, 0.72],0.85,1.55,3.15)
    strip(s,F,0.5,1.05,0.18,2.45,'door')
    strip(s,Bk,0.5,1.05,0.18,2.4,'door')
    porch_p(s,OU,OV+9.5,4.45,1.9,3.6,'front','hip')  # hipped-gable porch  # open colonnade porch
    # Stage 3: materials/refinement, documented chimneys/dormers only
    s.band(OU-5.3,OU+5.3,OV-9.5,OV+9.5,4.4799999999999995,4.72,mat='trim',off=0.07)  # cornice/frieze band
    s.chimney(OU+3.8,OV+-8.6,4.800000000000001,7.4,0.72)  # documented chimney, top within total
    # Stage 5: basement casements, eyebrow dormers, volume band
    openings(s,Lf,[0.30,0.62],0.75,0.35,1.05); openings(s,Rt,[0.30,0.62],0.75,0.35,1.05)
    for vv in (OV-6.0,OV-2.0,OV+2.0,OV+6.0): s.dormer(OU-5.3+0.45,vv,'E',4.35,w=1.15,h=0.85,depth=1.15)
    s.band(OU-5.3,OU+5.3,OV-9.5,OV+9.5,3.55,3.75,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 7.4m from nomination form, documented dimensions and photo proportion; Overture height not used for shrunk/merged footprints.",photo_credit="NRHP nomination Photos PDF")
def main():
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/stucco/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
