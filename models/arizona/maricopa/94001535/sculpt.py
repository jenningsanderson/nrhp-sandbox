#!/usr/bin/env python3
"""Sharp, M. J., House (94001535), 1012 S. 1st Ave., Phoenix.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-az8-13).
ca.1900 vernacular Victorian, rectangular 1-story brick 15x25ft, high-pitched gable asbestos-tile roof, stone foundation, pitched-roof veranda, two symmetric 1/1 windows about central entry, single window each gable wall, panel door with transom, pent roofs/decorative shingles/attic ventilators at gable heads, segmental-arch windows, early rear shed addition.
MATCH: chosen GERS c3c85aad-5f7e-4860-8012-d5d6e3ad4ec8 v1 score 20.6 dist 19.4m area 117m2; identity_held: assumptive nearest 19.4m west of point (faces east), score 20.6, margin small over neighbours; shrunk to documented 15x25ft.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90deg, front at +v; model centre offset (-2.37,0.91)m in uv so bbox stays within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94001535"; NAME='Sharp, M. J., House'; GERS="c3c85aad-5f7e-4860-8012-d5d6e3ad4ec8"
ANG=-90; EAVE=3.4; TOTAL=6.2; W=4.6; D=7.6; OU=-2.375; OV=0.915
WALL=[0.55, 0.24, 0.16, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="brick"
ANCHOR=(-112.07535975,33.43754834)
FOOTPRINTS=[{'gersId': 'c3c85aad-5f7e-4860-8012-d5d6e3ad4ec8', 'version': 1, 'outline': [[-112.0752847, 33.4375656], [-112.0753022, 33.4375653], [-112.0753028, 33.4375938], [-112.0753715, 33.4375927], [-112.0753711, 33.4375786], [-112.0754084, 33.4375781], [-112.075408, 33.4375614], [-112.0754434, 33.4375609], [-112.0754425, 33.4375196], [-112.0754016, 33.4375202], [-112.0754011, 33.4374983], [-112.0753075, 33.4374997], [-112.075308, 33.4375211], [-112.0752837, 33.4375215], [-112.0752847, 33.4375656]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000e818eb76d1045cc064ed4a2602b84040479451c0d1045cc0a6aec62302b8404006d3d5c2d1045cc058f7d91203b840403be3fbe2d2045cc0f3bb9f0903b8404011644ee1d2045cc0f936589302b84040fff5c07dd3045cc01179268f02b84040d576137cd3045cc0f97e0f0302b84040bdec8d10d4045cc011c1ddfe01b840409f8ec70cd4045cc0f4ad6aa400b840403b843b61d3045cc0712b73a900b8404046a5225fd3045cc01e47bdf1ffb740402f698cd6d1045cc041c17bfdffb740402448a5d8d1045cc0ace7ffb000b84040005bb972d1045cc000e65ab400b84040e818eb76d1045cc064ed4a2602b84040",-112.07535975,33.43754834)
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
    range_p(s,OU,OV,4.6,7.6,3.4,6.2,'gable_v')  # main documented range, every range roofed
    range_p(s,OU+0,OV+-5.2,4.2,2.8,2.8,3.4,'shed')  # documented secondary range, roofed, valley at junction
    # Stage 2: openings/features, open colonnade porch
    F=((OU-2.3,OV+3.8),(OU+2.3,OV+3.8)); Bk=((OU+2.3,OV-3.8),(OU-2.3,OV-3.8))
    Lf=((OU-2.3,OV-3.8),(OU-2.3,OV+3.8)); Rt=((OU+2.3,OV+3.8),(OU+2.3,OV-3.8))
    openings(s,F,[0.20, 0.80],0.85,1.05,2.55)  # front rhythm, flat dark panels proud with trim backing
    openings(s,Lf,[0.50],0.85,1.05,2.55); openings(s,Rt,[0.50],0.85,1.05,2.55)  # secondary elevations, same rhythm
    openings(s,Bk,[0.25, 0.75],0.85,1.05,2.55)
    strip(s,F,0.5,1.05,0.18,2.45,'door')
    strip(s,Bk,0.5,1.05,0.18,2.4,'door')
    porch_p(s,OU,OV+3.8,4.6,1.9,3.25,'front','shed')  # open colonnade porch
    # Stage 3: materials/refinement, documented chimneys/dormers only
    s.band(OU-2.3,OU+2.3,OV-3.8,OV+3.8,3.08,3.32,mat='trim',off=0.07)  # cornice/frieze band
    s.win(F,0.5,0.62,4.1,4.9,'disc')  # gable ventilator/porthole as documented
    # Stage 5: pent roof, transom, brackets; duplicate-GERS cap unchanged
    s.roof_shed_v(OU-2.3,OU+2.3,OV+3.8,OV+4.55,4.55,4.15,over=0.15)
    strip(s,F,0.5,1.0,2.48,2.78,'rect')
    s.brackets(((OU-1.1,OV+3.82),(OU+1.1,OV+3.82)),4.05,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.2m from nomination form, documented dimensions and photo proportion; Overture height not used for shrunk/merged footprints.",photo_credit="NRHP nomination Photos PDF")
def main():
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/stucco/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
