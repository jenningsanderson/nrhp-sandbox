#!/usr/bin/env python3
"""Swindall Tourist Inn (95001081), 1021 E. Washington St., Phoenix.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-az8-13).
1913 Swindall Tourist Inn, 1-1/2-story Bungalow stuccoed brick, intersecting/cross gable asphalt roof roughly rectangular plan, front gable over full-width veranda porch, symmetric facade central entry flanked wide double-hung windows, gable dormer central tripartite window with decorative balcony, spatter-dash stucco, cast-stone urns/brackets, 1950 second-story rear expansion.
MATCH: chosen GERS 8102d3e6-a3ce-4c4a-9d3d-44febabb836a v1 score 35.8 dist 4.2m area 823m2; identity_held: footprint 823m2 merged/commercial, score 35.8; shrunk to documented house (cross-gable, front gable over veranda, rear 2-story addition) at north part near point within footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front at +v; model centre offset (-0.91,5.81)m in uv so bbox stays within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95001081"; NAME='Swindall Tourist Inn'; GERS="8102d3e6-a3ce-4c4a-9d3d-44febabb836a"
ANG=0; EAVE=3.9; TOTAL=7.4; W=13.0; D=11.0; OU=-0.913; OV=5.810
WALL=[0.84, 0.76, 0.6, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-112.05926920,33.44795113)
FOOTPRINTS=[{'gersId': '8102d3e6-a3ce-4c4a-9d3d-44febabb836a', 'version': 1, 'outline': [[-112.0594314, 33.4478276], [-112.0591059, 33.4478285], [-112.059107, 33.4480747], [-112.0594325, 33.4480737], [-112.0594314, 33.4478276]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c0d65bb9cd035cc0821f306a52b940400be01c64c8035cc0bedbbc7152b94040bdfdb968c8035cc01f5503835ab9404073f4f8bdcd035cc04fd99f7a5ab94040c0d65bb9cd035cc0821f306a52b94040",-112.05926920,33.44795113)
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
    range_p(s,OU,OV,13.0,11.0,3.9,7.4,'gable_u')  # main documented range, every range roofed
    range_p(s,OU+0,OV+3.8,7.0,4.6,3.9,7.4,'gable_v')  # documented secondary range, roofed, valley at junction
    range_p(s,OU+0,OV+-7.6,10.0,4.2,6.4,8.0,'gable_u')  # documented secondary range, roofed, valley at junction
    # Stage 2: openings/features, open colonnade porch
    F=((OU-6.5,OV+5.5),(OU+6.5,OV+5.5)); Bk=((OU+6.5,OV-5.5),(OU-6.5,OV-5.5))
    Lf=((OU-6.5,OV-5.5),(OU-6.5,OV+5.5)); Rt=((OU+6.5,OV+5.5),(OU+6.5,OV-5.5))
    openings(s,F,[0.20, 0.80],1.05,1.05,2.55)  # front rhythm, flat dark panels proud with trim backing
    openings(s,Lf,[0.24, 0.52, 0.80],0.85,1.05,2.55); openings(s,Rt,[0.24, 0.52, 0.80],0.85,1.05,2.55)  # secondary elevations, same rhythm
    openings(s,Bk,[0.28, 0.72],0.85,1.05,2.55)
    strip(s,F,0.5,1.05,0.18,2.45,'door')
    strip(s,Bk,0.5,1.05,0.18,2.4,'door')
    openings(s,((OU+-3.5,OV+6.1),(OU+3.5,OV+6.1)),[],0.85,1.05,2.5)  # interior junction, no opening
    openings(s,((OU+3.5,OV+1.5),(OU+-3.5,OV+1.5)),[],0.85,1.05,2.5)  # interior junction, no opening
    openings(s,((OU+-5.0,OV+-5.5),(OU+5.0,OV+-5.5)),[0.28, 0.72],0.85,1.05,2.5)
    openings(s,((OU+5.0,OV+-9.7),(OU+-5.0,OV+-9.7)),[0.28, 0.72],0.85,1.05,2.5)
    openings(s,((OU+-5.0,OV+-5.5),(OU+5.0,OV+-5.5)),[0.28, 0.72],0.85,4.1,5.9)
    porch_p(s,OU,OV+5.5,13.0,1.9,3.75,'front','shed')  # open colonnade porch
    # Stage 3: materials/refinement, documented chimneys/dormers only
    s.band(OU-6.5,OU+6.5,OV-5.5,OV+5.5,3.58,3.82,mat='trim',off=0.07)  # cornice/frieze band
    s.dormer(OU+0,OV+5.5-0.35,'N',3.55,w=2.7,h=1.75,depth=2.0)  # central dormer enlarged  # documented dormer, closed on front slope
    s.rail(((OU-0.9,OV+5.5-0.9),(OU+0.9,OV+5.5-0.9)),4.35,5.05,n=6)  # dormer decorative balcony rail
    # Stage 5: front gable over full-width veranda, tripartite/balcony, urns/brackets
    s.roof_gable(OU-3.6,OU+3.6,OV+3.4,OV+7.55,4.05,6.35,axis='v',over=0.25)
    for uu in (OU-6.1,OU-3.05,OU+3.05,OU+6.1): s.column(uu,OV+7.28,0.35,3.55,0.14)
    s.box(OU-6.5,OU+6.5,OV+7.14,OV+7.42,3.45,3.65,mat='trim')
    for tt in (0.36,0.5,0.64): strip(s,((OU-1.35,OV+7.34),(OU+1.35,OV+7.34)),tt,0.62,4.25,5.35,'rect')
    s.box(OU-1.35,OU+1.35,OV+7.34,OV+8.05,4.02,4.20,mat='trim'); s.rail(((OU-1.35,OV+7.98),(OU+1.35,OV+7.98)),4.20,5.00,n=7)
    for uu in (OU-1.35,OU+1.35): s.cyl(uu,OV+7.55,0.34,0,0.95,mat='trim',seg=10); s.cyl(uu,OV+7.55,0.24,0.95,1.30,mat='trim',seg=10)
    s.brackets(((OU-6.5,OV+5.52),(OU+6.5,OV+5.52)),3.55,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 7.4m from nomination form, documented dimensions and photo proportion; Overture height not used for shrunk/merged footprints.",photo_credit="NRHP nomination Photos PDF")
def main():
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/stucco/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
