#!/usr/bin/env python3
"""Sirrine House (95001082), 160 N. Center St., Mesa.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-az8-13).
1896 Sirrine House, 1-story brick Queen Anne T-plan, 14ft ceilings, large wooden encircling veranda on posts with balusters/lattice base, cross-gable wood-shingle roof, three brick chimneys, arched brick lintels, transoms over doors, porthole gable ventilators, diagonal/fish-scale gable shingles, 1/1 sash.
MATCH: chosen GERS ccb4c5c9-5108-41bd-81fb-169efede02a9 v1 score 18.5 dist 21.5m area 126m2; identity_held: rejected Mesa Convention Center road-name candidates 217-224m away; chosen nearest 126m2 footprint 21.5m north, score 18.5, size fits house+encircling veranda.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -90deg, front at +v; model centre offset (0.03,-1.00)m in uv so bbox stays within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95001082"; NAME='Sirrine House'; GERS="ccb4c5c9-5108-41bd-81fb-169efede02a9"
ANG=-90; EAVE=4.5; TOTAL=7.6; W=8.0; D=9.0; OU=0.028; OV=-1.000
WALL=[0.52, 0.26, 0.18, 1]; ROOF=[0.44, 0.33, 0.23, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="brick"
ANCHOR=(-111.83246600,33.41973875)
FOOTPRINTS=[{'gersId': 'ccb4c5c9-5108-41bd-81fb-169efede02a9', 'version': 1, 'outline': [[-111.832406, 33.419688], [-111.83241, 33.419793], [-111.832526, 33.41979], [-111.832522, 33.419684], [-111.832406, 33.419688]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a1bfd02346f55bc007431d56b8b5404041b7973446f55bc07c0bebc6bbb5404076c4211b48f55bc00b98c0adbbb54040d5cc5a0a48f55bc0c5538f34b8b54040a1bfd02346f55bc007431d56b8b54040",-111.83246600,33.41973875)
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
    range_p(s,OU,OV,8.0,9.0,4.5,7.6,'gable_v')  # main documented range, every range roofed
    range_p(s,OU+0,OV+-1.0,9.4,5.2,4.5,7.6,'gable_u')  # documented secondary range, roofed, valley at junction
    # Stage 2: openings/features, open colonnade porch
    F=((OU-4.0,OV+4.5),(OU+4.0,OV+4.5)); Bk=((OU+4.0,OV-4.5),(OU-4.0,OV-4.5))
    Lf=((OU-4.0,OV-4.5),(OU-4.0,OV+4.5)); Rt=((OU+4.0,OV+4.5),(OU+4.0,OV-4.5))
    openings(s,F,[0.20, 0.80],0.85,1.05,2.85)  # front rhythm, flat dark panels proud with trim backing
    openings(s,Lf,[0.26, 0.62],0.85,1.05,2.85); openings(s,Rt,[0.26, 0.62],0.85,1.05,2.85)  # secondary elevations, same rhythm
    openings(s,Bk,[0.28, 0.72],0.85,1.05,2.85)
    strip(s,F,0.5,1.05,0.18,2.45,'door')
    strip(s,Bk,0.5,1.05,0.18,2.4,'door')
    openings(s,((OU+-4.7,OV+1.6),(OU+4.7,OV+1.6)),[],0.85,1.05,2.5)  # interior junction, no opening
    openings(s,((OU+4.7,OV+-3.6),(OU+-4.7,OV+-3.6)),[],0.85,1.05,2.5)  # interior junction, no opening
    porch_p(s,OU,OV+4.5,10.6,1.9,4.05,'front','hip')
    porch_p(s,OU-4.0,OV,9.0,1.7,4.05,'left','shed')
    porch_p(s,OU+4.0,OV,9.0,1.7,4.05,'right','shed')  # encircling/wraparound veranda, open colonnade
    # Stage 3: materials/refinement, documented chimneys/dormers only
    s.band(OU-4.0,OU+4.0,OV-4.5,OV+4.5,4.18,4.42,mat='trim',off=0.07)  # cornice/frieze band
    s.chimney(OU+-2.8,OV+-2.6,5.0,7.6,0.72)  # documented chimney, top within total
    s.chimney(OU+2.8,OV+-2.6,5.0,7.6,0.72)  # documented chimney, top within total
    s.chimney(OU+0,OV+1.5,5.0,7.6,0.72)  # documented chimney, top within total
    s.win(F,0.5,0.62,5.2,6.0,'disc')  # gable ventilator/porthole as documented
    # Stage 5: veranda balusters/lattice, transom, lintel course
    s.rail(((OU-5.05,OV+6.32),(OU+5.05,OV+6.32)),0.42,1.18,n=17)
    s.box(OU-5.3,OU+5.3,OV+6.18,OV+6.38,0.35,0.48,mat='trim')
    strip(s,F,0.5,1.0,2.50,2.82,'rect')
    s.brackets(((OU-4.0,OV+4.52),(OU+4.0,OV+4.52)),3.95,n=7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.5m/total 7.6m from nomination form, documented dimensions and photo proportion; Overture height not used for shrunk/merged footprints.",photo_credit="NRHP nomination Photos PDF")
def main():
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/stucco/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
