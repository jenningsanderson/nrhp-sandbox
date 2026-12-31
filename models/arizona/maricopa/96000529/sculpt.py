#!/usr/bin/env python3
"""Nohlechek, Rhoda, House (96000529), Jct. of 2nd St. and Date Ave., NW corner, Wenden.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-az8-13).
1911/1914 Nohlechek House, single-story rectangular 20x30ft straight gable galvanized-steel roof, original wood plank portion plus 1914 granite-rock-and-concrete addition, wood/concrete foundation; two-stall wagon barn and smokehouse also on property (not modelled).
MATCH: chosen GERS ae3a7148-31ef-4cdb-8fe5-4d6150702c6f v4 score 26.3 dist 13.7m area 170m2; identity_held: nearest 13.7m score 26.3, footprint 170m2 likely house+barn merged; modelled documented 20x30ft house only, barn/smokehouse flagged not modelled; Wenden is La Paz County in nomination but assigned Maricopa slug.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front at +v; model centre offset (-2.05,-6.09)m in uv so bbox stays within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96000529"; NAME='Nohlechek, Rhoda, House'; GERS="ae3a7148-31ef-4cdb-8fe5-4d6150702c6f"
ANG=0; EAVE=3.0; TOTAL=5.4; W=6.1; D=9.1; OU=-2.046; OV=-6.086
WALL=[0.72, 0.62, 0.48, 1]; ROOF=[0.6, 0.63, 0.64, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="clapboard"
ANCHOR=(-113.54157722,33.82348338)
FOOTPRINTS=[{'gersId': 'ae3a7148-31ef-4cdb-8fe5-4d6150702c6f', 'version': 4, 'outline': [[-113.5416361, 33.8235377], [-113.5416079, 33.8234947], [-113.5416286, 33.8234854], [-113.5415621, 33.823384], [-113.541467, 33.8234271], [-113.5415616, 33.8235714], [-113.5416361, 33.8235377]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000050f5752aaa625cc0f442f0ae69e9404056702eb4a9625cc0f4763a4668e9404002e5000baa625cc0e3dd36f867e94040321015f4a8625cc05b069ca564e940403f373465a7625cc0f091280f66e940403e31fcf1a8625cc0e175a2c96ae9404050f5752aaa625cc0f442f0ae69e94040",-113.54157722,33.82348338)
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
    range_p(s,OU,OV,6.1,9.1,3.0,5.4,'gable_v')  # main documented range, every range roofed
    # Stage 2: openings/features, open colonnade porch
    F=((OU-3.05,OV+4.55),(OU+3.05,OV+4.55)); Bk=((OU+3.05,OV-4.55),(OU-3.05,OV-4.55))
    Lf=((OU-3.05,OV-4.55),(OU-3.05,OV+4.55)); Rt=((OU+3.05,OV+4.55),(OU+3.05,OV-4.55))
    openings(s,F,[0.20, 0.80],0.80,0.95,2.35)  # front rhythm, flat dark panels proud with trim backing
    openings(s,Lf,[0.28, 0.72],0.80,0.95,2.35); openings(s,Rt,[0.28, 0.72],0.80,0.95,2.35)  # secondary elevations, same rhythm
    openings(s,Bk,[0.28, 0.72],0.80,0.95,2.35)
    strip(s,F,0.5,1.05,0.18,2.45,'door')
    strip(s,Bk,0.5,1.05,0.18,2.4,'door')
    porch_p(s,OU,OV+4.55,3.66,1.9,2.85,'front','shed')  # open colonnade porch
    # Stage 3: materials/refinement, documented chimneys/dormers only
    s.band(OU-3.05,OU+3.05,OV-4.55,OV+4.55,2.68,2.92,mat='trim',off=0.07)  # cornice/frieze band
    # Stage 5: 1914 granite-rock-and-concrete rear portion vs wood-plank front
    walls_p(s,OU-3.05,OU+3.05,OV-4.55,OV-0.2,0,3.0,mat='accent',sides='EW')
    s.seg((OU-3.05,OV-4.55),(OU+3.05,OV-4.55),0,3.0,'accent',off=0.04)
    for vv in (OV-3.9,OV-2.7,OV-1.5):
        s.box(OU-3.18,OU-3.02,vv,vv+0.85,0.55,1.15,mat='trim'); s.box(OU+3.02,OU+3.18,vv,vv+0.85,0.55,1.15,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0m/total 5.4m from nomination form, documented dimensions and photo proportion; Overture height not used for shrunk/merged footprints.",photo_credit="NRHP nomination Photos PDF")
def main():
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/stucco/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
