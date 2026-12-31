#!/usr/bin/env python3
"""Hadsell, Burgess A., House (94001531), 1001 E. Fillmore St., Phoenix.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-az8-13).
ca.1893 Gothic Revival, 1-story brick, original 15x28ft, steep gable rolled-asphalt roof, stone foundation, wraparound hip-roof veranda square wood posts, 1/1 or fixed wood windows, two off-center entries, boxed eaves/frieze, triangular gable ventilators; ca.1920 hip-roof board-and-batten east addition.
MATCH: chosen GERS de6234d0-52b5-4686-8a47-501c77e9a2bd v2 score 90.0 dist 0.0m area 132m2; identity_held: footprint 132m2 includes east Bungalow addition+veranda; modelled documented 15x28ft main + east addition within footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front at +v; model centre offset (-0.35,-1.00)m in uv so bbox stays within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94001531"; NAME='Hadsell, Burgess A., House'; GERS="de6234d0-52b5-4686-8a47-501c77e9a2bd"
ANG=0; EAVE=3.4; TOTAL=6.4; W=5.2; D=8.6; OU=-0.346; OV=-1.000
WALL=[0.55, 0.24, 0.16, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="brick"
ANCHOR=(-112.06028905,33.45466485)
FOOTPRINTS=[{'gersId': 'de6234d0-52b5-4686-8a47-501c77e9a2bd', 'version': 2, 'outline': [[-112.0603534, 33.4547147], [-112.0603537, 33.4546152], [-112.0602247, 33.454615], [-112.0602244, 33.4547145], [-112.0603534, 33.4547147]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f4cc81d4dc035cc056c15e1734ba404053ecc3d5dc035cc0db21b4d430ba4040553ab3b8da035cc0b1a206d330ba4040f51a71b7da035cc02d42b11534ba4040f4cc81d4dc035cc056c15e1734ba4040",-112.06028905,33.45466485)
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
    range_p(s,OU,OV,5.2,8.6,3.4,6.4,'gable_v')  # main documented range, every range roofed
    range_p(s,OU+4.3,OV+-0.8,3.4,6.8,3.0,4.6,'hip')  # documented secondary range, roofed, valley at junction
    # Stage 2: openings/features, open colonnade porch
    F=((OU-2.6,OV+4.3),(OU+2.6,OV+4.3)); Bk=((OU+2.6,OV-4.3),(OU-2.6,OV-4.3))
    Lf=((OU-2.6,OV-4.3),(OU-2.6,OV+4.3)); Rt=((OU+2.6,OV+4.3),(OU+2.6,OV-4.3))
    openings(s,F,[0.85],0.85,1.05,2.55)  # front rhythm, flat dark panels proud with trim backing
    openings(s,Lf,[0.22, 0.78],0.85,1.05,2.55); openings(s,Rt,[0.22, 0.78],0.85,1.05,2.55)  # secondary elevations, same rhythm
    openings(s,Bk,[0.25, 0.75],0.85,1.05,2.55)
    strip(s,F,0.22,1.05,0.18,2.45,'door'); strip(s,F,0.52,1.05,0.18,2.45,'door')  # two off-center entries
    strip(s,Bk,0.5,1.05,0.18,2.4,'door')
    porch_p(s,OU,OV+4.3,7.800000000000001,1.9,3.25,'front','hip')
    porch_p(s,OU-2.6,OV,8.6,1.7,3.25,'left','shed')
    porch_p(s,OU+2.6,OV,8.6,1.7,3.25,'right','shed')  # encircling/wraparound veranda, open colonnade
    # Stage 3: materials/refinement, documented chimneys/dormers only
    s.band(OU-2.6,OU+2.6,OV-4.3,OV+4.3,3.08,3.32,mat='trim',off=0.07)  # cornice/frieze band
    s.win(F,0.5,0.58,4.35,5.45,'gothic')  # triangular/pointed-arch gable ventilator as documented
    # Stage 5: wraparound veranda square posts/beam (superseded in detail by stage 6)
    for uu in (OU-3.55,OU-1.8,OU,OU+1.8,OU+3.55): s.column(uu,OV+6.02,0.35,3.02,0.13)
    s.box(OU-3.9,OU+3.9,OV+5.88,OV+6.16,2.92,3.10,mat='trim')
    # Stage 6 (round-2 fix): continuous wraparound veranda -- one wood deck, one
    # beam line and square posts wrapping front + west + east return (east run
    # stops at the ca.1920 addition, which replaced that veranda length), unified
    # hip/shed veranda roof at a single eave line, stone foundation, and the
    # board-and-batten east addition given battens + discrete openings.
    # Continuous deck (front, west, east return) with dark fascia edge
    s.box(OU-4.30,OU+4.30,OV+4.30,OV+6.25,0,0.42,mat='trim')
    s.box(OU-4.30,OU-2.60,OV-4.30,OV+6.25,0,0.42,mat='trim')
    s.box(OU+2.60,OU+4.30,OV+2.60,OV+6.25,0,0.42,mat='trim')
    s.box(OU-4.34,OU+4.34,OV+6.13,OV+6.29,0.10,0.46,mat='roof')
    s.box(OU-4.34,OU-4.18,OV-4.34,OV+6.29,0.10,0.46,mat='roof')
    s.box(OU+4.18,OU+4.34,OV+2.56,OV+6.29,0.10,0.46,mat='roof')
    # Continuous beam wrapping the same three runs
    s.box(OU-4.22,OU+4.22,OV+5.92,OV+6.20,2.86,3.14,mat='trim')
    s.box(OU-4.22,OU-3.94,OV-4.22,OV+6.20,2.86,3.14,mat='trim')
    s.box(OU+3.94,OU+4.22,OV+2.68,OV+6.20,2.86,3.14,mat='trim')
    # Square wood posts (documented), deck to beam, corners shared
    for uu in (OU-4.08,OU-2.04,OU,OU+2.04,OU+4.08):
        s.box(uu-0.11,uu+0.11,OV+5.95,OV+6.17,0.42,2.86,mat='trim')
    for vv in (OV-4.08,OV-2.04,OV,OV+2.04,OV+4.08):
        s.box(OU-4.19,OU-3.97,vv-0.11,vv+0.11,0.42,2.86,mat='trim')
    s.box(OU+3.97,OU+4.19,OV+2.71,OV+2.93,0.42,2.86,mat='trim')
    # Unified veranda roof: front hip + west/east shed returns, eave 3.14 throughout
    s.roof_hip(OU-4.30,OU+4.30,OV+4.15,OV+6.25,3.14,3.98,1.05,over=0.15)
    s.roof_shed_u(OU-4.30,OU-2.45,OV-4.30,OV+4.30,3.14,3.88,over=0.15)
    s.roof_shed_u(OU+2.45,OU+4.30,OV+2.60,OV+4.30,3.88,3.14,over=0.15)
    # Stone foundation bands (main + addition) and addition frieze
    s.band(OU-2.6,OU+2.6,OV-4.3,OV+4.3,0.02,0.50,mat='roof',off=0.09)
    s.band(OU+2.6,OU+6.0,OV-4.2,OV+2.6,0.02,0.50,mat='roof',off=0.09)
    s.band(OU+2.6,OU+6.0,OV-4.2,OV+2.6,2.72,2.96,mat='trim',off=0.07)
    # Board-and-batten east addition: vertical battens + discrete 1/1 windows
    for i in range(13):
        vv=OV-4.05+i*0.55; s.box(OU+5.98,OU+6.08,vv-0.045,vv+0.045,0.50,2.72,mat='trim')
    for i in range(7):
        uu=OU+2.85+i*0.52; s.box(uu-0.045,uu+0.045,OV-4.28,OV-4.18,0.50,2.72,mat='trim')
    openings(s,((OU+6.0,OV+2.6),(OU+6.0,OV-4.2)),[0.30,0.72],0.85,1.05,2.45)
    openings(s,((OU+6.0,OV-4.2),(OU+2.6,OV-4.2)),[0.38],0.85,1.05,2.45)
    # Rear triangular gable ventilator to match the front; entry steps to deck
    s.win(Bk,0.5,0.58,4.35,5.45,'gothic')
    for uu in (OU-1.456,OU+0.104):
        s.box(uu-0.55,uu+0.55,OV+6.25,OV+6.48,0,0.24,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.4m from nomination form, documented dimensions and photo proportion; Overture height not used for shrunk/merged footprints.",photo_credit="NRHP nomination Photos PDF")
def main():
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/stucco/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
