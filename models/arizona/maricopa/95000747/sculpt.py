#!/usr/bin/env python3
"""Civil Engineering Maintenance Shop (95000747), Jct. of 11th and A Sts., NE corner, Williams AFB, Mesa.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-az8-13).
1941 Civil Engineering Maintenance Shop S-735, rectangular 1-story wood 50x300ft, concrete foundation, wood shiplap, gable asphalt-shingle main roof, intersecting gable corrugated-metal addition from north wall near centre, 8/8 double-hung windows evenly spaced north/south, numerous south doors.
MATCH: chosen GERS 41b49acd-fbba-4001-8a35-1d5da521e9d0 v1 score 90.0 dist 0.0m area 6831m2; identity_held: point-in-footprint is 6831m2 Interdisciplinary Science and Technology Building 12 (replacement/merged); shrunk to documented 50x300ft shop + north intersecting-gable addition within footprint bbox.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front at +v; model centre offset (-17.21,-5.65)m in uv so bbox stays within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95000747"; NAME='Civil Engineering Maintenance Shop'; GERS="41b49acd-fbba-4001-8a35-1d5da521e9d0"
ANG=0; EAVE=4.2; TOTAL=7.4; W=88.0; D=15.2; OU=-17.205; OV=-5.647
WALL=[0.76, 0.7, 0.58, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="clapboard"
ANCHOR=(-111.67984976,33.30411799)
FOOTPRINTS=[{'gersId': '41b49acd-fbba-4001-8a35-1d5da521e9d0', 'version': 1, 'outline': [[-111.679588, 33.3042224], [-111.6796157, 33.3044845], [-111.6805729, 33.304403], [-111.680562, 33.3037541], [-111.679558, 33.303761], [-111.6795644, 33.3040523], [-111.6796594, 33.3040508], [-111.6796777, 33.3042158], [-111.679588, 33.3042224]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000042b0aa5e7eeb5bc0f65a75c2f0a640404856d9d27eeb5bc0c8d11c59f9a64040cf02a3818eeb5bc0f3e670adf6a640409f39eb538eeb5bc051c3126ae1a640400d6fd6e07deb5bc06f66f4a3e1a64040a861aefb7deb5bc005638e2feba64040d1da238a7feb5bc04c29f922eba640408354e5d67feb5bc097f6178bf0a6404042b0aa5e7eeb5bc0f65a75c2f0a64040",-111.67984976,33.30411799)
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
    range_p(s,OU,OV,88.0,15.2,4.2,7.4,'gable_u')  # main documented range, every range roofed
    range_p(s,OU+0,OV+10.5,14.0,6.0,4.0,6.8,'gable_v')  # documented secondary range, roofed, valley at junction
    # Stage 2: openings/features, open colonnade porch
    F=((OU-44.0,OV+7.6),(OU+44.0,OV+7.6)); Bk=((OU+44.0,OV-7.6),(OU-44.0,OV-7.6))
    Lf=((OU-44.0,OV-7.6),(OU-44.0,OV+7.6)); Rt=((OU+44.0,OV+7.6),(OU+44.0,OV-7.6))
    openings(s,F,[0.06,0.14,0.22,0.30,0.38,0.46,0.54,0.62,0.70,0.78,0.86,0.94],0.95,1.35,3.15); openings(s,Bk,[0.10,0.22,0.34,0.50,0.66,0.82,0.94],0.95,1.35,3.15)  # 8/8 windows evenly spaced
    for t in (0.08,0.24,0.42,0.58,0.76,0.92): strip(s,Bk,t,1.05,0.15,2.6,'door')  # numerous south doors
    openings(s,Lf,[0.25, 0.50, 0.75],0.95,1.35,3.15); openings(s,Rt,[0.25, 0.50, 0.75],0.95,1.35,3.15)
    # Stage 3: materials/refinement, documented chimneys/dormers only
    s.band(OU-44.0,OU+44.0,OV-7.6,OV+7.6,3.8800000000000003,4.12,mat='trim',off=0.07)  # cornice/frieze band
    # Stage 5: north intersecting-gable addition eave brackets
    s.brackets(((OU-7.0,OV+13.55),(OU+7.0,OV+13.55)),3.75,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.4m from nomination form, documented dimensions and photo proportion; Overture height not used for shrunk/merged footprints.",photo_credit="NRHP nomination Photos PDF")
def main():
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/stucco/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
