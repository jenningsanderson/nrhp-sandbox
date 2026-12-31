#!/usr/bin/env python3
"""Pratt, Charles H., House (96001274), 4979 E. Camelback Rd., Phoenix.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-az8-13).
Charles H. Pratt House, one- and two-story Monterey Revival L-plan, 18-inch brick walls painted stucco, Spanish clay-tile gable roofs open timbered eaves, two-story gable front with central wrought-iron balcony and offset recessed entry, large hooded chimney at front wall of one-story ell, regular 6/6, 4/4, 2/2 double-hung and small casement windows, enclosed rear courtyard.
MATCH: chosen GERS 7a2fc5f3-a5ef-4918-88bd-735da6c183fd v2 score 23.3 dist 16.7m area 666m2; identity_held: rejected 18m2 nearest shed; chosen 666m2 merged house/garage footprint 16.7m score 23.3, shrunk to documented L-plan house within footprint, garage/workshop not modelled.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front at +v; model centre offset (5.93,9.22)m in uv so bbox stays within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96001274"; NAME='Pratt, Charles H., House'; GERS="7a2fc5f3-a5ef-4918-88bd-735da6c183fd"
ANG=0; EAVE=6.8; TOTAL=9.2; W=12.0; D=9.0; OU=5.933; OV=9.221
WALL=[0.88, 0.83, 0.72, 1]; ROOF=[0.62, 0.32, 0.2, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-111.97320233,33.50558008)
FOOTPRINTS=[{'gersId': '7a2fc5f3-a5ef-4918-88bd-735da6c183fd', 'version': 2, 'outline': [[-111.973227, 33.505819], [-111.973329, 33.505652], [-111.973278, 33.505631], [-111.973312, 33.505576], [-111.973272, 33.505558], [-111.973321, 33.505477], [-111.973138, 33.505399], [-111.973096, 33.505468], [-111.97313, 33.505483], [-111.973086, 33.505555], [-111.973169, 33.505591], [-111.97307, 33.505752], [-111.973227, 33.505819]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000006325e65949fe5bc004594fadbec04040e6cfb7054bfe5bc018946934b9c04040a4face2f4afe5bc0016c4084b8c040407b336abe4afe5bc03dd2e0b6b6c040403387a4164afe5bc0971de21fb6c04040a4e029e44afe5bc0aaf06778b3c04040ac1f9be447fe5bc02e3718eab0c0404094f7713447fe5bc05796e82cb3c040406a300dc347fe5bc08cd7bcaab3c04040828c800a47fe5bc026aab706b6c04040c91ea16648fe5bc07313b534b7c0404000ae64c746fe5bc07cf1457bbcc040406325e65949fe5bc004594fadbec04040",-111.97320233,33.50558008)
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
    range_p(s,OU,OV,12.0,9.0,6.8,9.2,'gable_u')  # main documented range, every range roofed
    range_p(s,OU+-8.5,OV+-6.5,7.0,13.0,3.7,6.0,'gable_v')  # documented secondary range, roofed, valley at junction
    # Stage 2: openings/features, open colonnade porch
    F=((OU-6.0,OV+4.5),(OU+6.0,OV+4.5)); Bk=((OU+6.0,OV-4.5),(OU-6.0,OV-4.5))
    Lf=((OU-6.0,OV-4.5),(OU-6.0,OV+4.5)); Rt=((OU+6.0,OV+4.5),(OU+6.0,OV-4.5))
    openings(s,F,[0.18, 0.82],0.85,1.0,2.6)  # front rhythm, flat dark panels proud with trim backing
    openings(s,Lf,[0.26, 0.62],0.85,1.0,2.6); openings(s,Rt,[0.26, 0.62],0.85,1.0,2.6)  # secondary elevations, same rhythm
    openings(s,Bk,[0.22, 0.50, 0.78],0.85,1.0,2.6)
    openings(s,F,[0.18, 0.82],0.85,4.1,5.9)  # front rhythm, flat dark panels proud with trim backing
    openings(s,Lf,[0.26, 0.62],0.85,4.1,5.9); openings(s,Rt,[0.26, 0.62],0.85,4.1,5.9)  # secondary elevations, same rhythm
    openings(s,Bk,[0.22, 0.50, 0.78],0.85,4.1,5.9)
    strip(s,F,0.62,1.05,0.18,2.45,'door')
    strip(s,Bk,0.5,1.05,0.18,2.4,'door')
    openings(s,((OU+-12.0,OV+0.0),(OU+-5.0,OV+0.0)),[0.20],0.85,1.05,2.5)  # clear of hooded chimney
    openings(s,((OU+-5.0,OV+-13.0),(OU+-12.0,OV+-13.0)),[0.50],0.85,1.05,2.5)
    # Stage 3: materials/refinement, documented chimneys/dormers only
    s.band(OU-6.0,OU+6.0,OV-4.5,OV+4.5,6.4799999999999995,6.72,mat='trim',off=0.07)  # cornice/frieze band
    s.chimney(OU+-8.5,OV+1.8,4.6,7.2,0.72)  # documented chimney, top within total
    s.box(OU-1.1,OU+1.1,OV+4.5,OV+4.5+0.85,3.65,3.82,mat='trim'); s.rail(((OU-1.1,OV+4.5+0.8),(OU+1.1,OV+4.5+0.8)),3.82,4.65,n=7)  # wrought-iron balcony
    s.box(OU-8.5-0.65,OU-8.5+0.65,OV+1.8-0.65,OV+1.8+0.65,6.55,7.2,mat='wall')  # hooded chimney cap
    # Stage 5: iron balcony, recessed entry, hooded ell-front chimney, timbered eaves
    s.box(OU-1.55,OU+1.55,OV+4.5,OV+5.65,3.60,3.80,mat='trim')
    s.rail(((OU-1.55,OV+5.58),(OU+1.55,OV+5.58)),3.80,4.75,n=9)
    s.rail(((OU-1.55,OV+4.55),(OU-1.55,OV+5.58)),3.80,4.75,n=4); s.rail(((OU+1.55,OV+4.55),(OU+1.55,OV+5.58)),3.80,4.75,n=4)
    strip(s,F,0.5,1.05,3.85,5.95,'door')
    s.box(OU+0.72,OU+0.94,OV+4.5,OV+5.10,0,3.05,mat='wall'); s.box(OU+1.94,OU+2.16,OV+4.5,OV+5.10,0,3.05,mat='wall'); s.box(OU+0.72,OU+2.16,OV+4.95,OV+5.10,2.78,3.05,mat='wall')
    s.chimney(OU-8.5,OV+0.35,0,7.35,1.25)
    s.box(OU-9.35,OU-7.65,OV-0.45,OV+1.15,6.55,7.35,mat='wall')
    s.pyramid(OU-8.5,OV+0.35,1.0,0.95,7.35,7.95,mat='roof')
    s.brackets(((OU-6.0,OV+4.55),(OU+6.0,OV+4.55)),6.55,n=11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.2m from nomination form, documented dimensions and photo proportion; Overture height not used for shrunk/merged footprints.",photo_credit="NRHP nomination Photos PDF")
def main():
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/stucco/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
