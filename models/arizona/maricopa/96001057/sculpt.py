#!/usr/bin/env python3
"""Bartlett, Samuel L., House (96001057), 325 W. Northern Ave., Phoenix.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-az8-13).
c.1929 Samuel L. Bartlett House, 1-1/2-story Craftsman Bungalow frame narrow clapboard, medium-pitch hipped asphalt roof, flat roofs over rear additions, eaves project ~2ft exposed rafters, 3/4-length front porch on four wood pillars, three-window attic dormer centred on facade, original brick chimney offset rear of ridge, gable trellis/louvered openings.
MATCH: chosen GERS cad28b26-d985-4c58-a9ef-a942318436a9 v1 score 36.2 dist 3.8m area 494m2; footprint 494m2 includes flat-roof rear additions; modelled historic hip-roof bungalow + rear flat range within footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front at +v; model centre offset (3.18,-0.65)m in uv so bbox stays within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96001057"; NAME='Bartlett, Samuel L., House'; GERS="cad28b26-d985-4c58-a9ef-a942318436a9"
ANG=0; EAVE=4.0; TOTAL=7.0; W=14.0; D=11.0; OU=3.185; OV=-0.655
WALL=[0.86, 0.8, 0.66, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="clapboard"
ANCHOR=(-112.08087633,33.55319108)
FOOTPRINTS=[{'gersId': 'cad28b26-d985-4c58-a9ef-a942318436a9', 'version': 1, 'outline': [[-112.081051, 33.553299], [-112.081052, 33.553132], [-112.080905, 33.553131], [-112.080905, 33.553051], [-112.080796, 33.55305], [-112.080796, 33.553176], [-112.080753, 33.553175], [-112.080752, 33.553258], [-112.080836, 33.553258], [-112.080836, 33.553232], [-112.080917, 33.553232], [-112.080917, 33.553299], [-112.081051, 33.553299]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000b89388f02f055cc06bf46a80d2c64040a051baf42f055cc07f2f8507cdc640404e452a8c2d055cc0afb321ffccc640404e452a8c2d055cc093020b60cac640407369fcc22b055cc0c286a757cac640407369fcc22b055cc04f779e78cec640407383a10e2b055cc07ffb3a70cec640408bc56f0a2b055cc00c207c28d1c64040ba15c26a2c055cc00c207c28d1c64040ba15c26a2c055cc0e38c614ed0c64040302c7fbe2d055cc0e38c614ed0c64040302c7fbe2d055cc06bf46a80d2c64040b89388f02f055cc06bf46a80d2c64040",-112.08087633,33.55319108)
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
    range_p(s,OU,OV,14.0,11.0,4.0,7.0,'hip')  # main documented range, every range roofed
    range_p(s,OU+2.0,OV+-8.2,12.0,5.6,3.4,3.9,'flat')  # documented secondary range, roofed, valley at junction
    # Stage 2: openings/features, open colonnade porch
    F=((OU-7.0,OV+5.5),(OU+7.0,OV+5.5)); Bk=((OU+7.0,OV-5.5),(OU-7.0,OV-5.5))
    Lf=((OU-7.0,OV-5.5),(OU-7.0,OV+5.5)); Rt=((OU+7.0,OV+5.5),(OU+7.0,OV-5.5))
    openings(s,F,[0.14, 0.66, 0.88],0.85,1.05,2.55)  # front rhythm, flat dark panels proud with trim backing
    openings(s,Lf,[0.24, 0.52, 0.80],0.85,1.05,2.55); openings(s,Rt,[0.24, 0.52, 0.80],0.85,1.05,2.55)  # secondary elevations, same rhythm
    openings(s,Bk,[0.24, 0.52, 0.80],0.85,1.05,2.55)
    strip(s,F,0.38,1.05,0.18,2.45,'door')
    strip(s,Bk,0.5,1.05,0.18,2.4,'door')
    openings(s,((OU+-4.0,OV+-5.3999999999999995),(OU+8.0,OV+-5.3999999999999995)),[],0.85,1.05,2.5)  # interior junction, no opening
    openings(s,((OU+8.0,OV+-11.0),(OU+-4.0,OV+-11.0)),[0.28, 0.72],0.85,1.05,2.5)
    porch_p(s,OU-1.75,OV+5.5,10.5,1.9,3.85,'front','shed')  # 3/4 porch  # open colonnade porch
    # Stage 3: materials/refinement, documented chimneys/dormers only
    s.band(OU-7.0,OU+7.0,OV-5.5,OV+5.5,3.68,3.92,mat='trim',off=0.07)  # cornice/frieze band
    s.chimney(OU+2.2,OV+-2.4,4.4,7.0,0.72)  # documented chimney, top within total
    s.dormer(OU+0,OV+5.5-0.45,'N',3.65,w=2.9,h=1.65,depth=1.9)  # three-window dormer  # documented dormer, closed on front slope
    # Stage 5: four porch pillars, three dormer windows, rafter tails
    for uu in (OU-6.7,OU-3.35,OU,OU+3.35): s.column(uu,OV+7.22,0.35,3.60,0.16)
    s.box(OU-7.0,OU+3.6,OV+7.08,OV+7.36,3.50,3.70,mat='trim')
    for tt in (0.30,0.5,0.70): strip(s,((OU-1.45,OV+5.07),(OU+1.45,OV+5.07)),tt,0.68,3.95,5.05,'rect')
    s.brackets(((OU-7.0,OV+5.55),(OU+7.0,OV+5.55)),3.95,n=13)
    # Stage 6 (round-2 fix): centred three-window attic dormer rebuilt proud of
    # the facade plane and centred on the ridge (OU), wider/taller cheeks and
    # gable so it reads as one centred feature; documented side rafter tails,
    # gable trellis/louver panels, brick chimney shaft, square porch pillars.
    # Dormer body: front wall flush with facade, cheeks back into the hip slope
    walls_p(s,OU-1.8,OU+1.8,OV+3.35,OV+5.55,3.55,5.45,sides="NEW")
    s.roof_gable(OU-1.8,OU+1.8,OV+3.35,OV+5.55,5.45,6.55,axis="v",over=0.16)
    s.box(OU-1.95,OU+1.95,OV+5.50,OV+5.66,5.38,5.56,mat='trim')  # dormer eave band
    s.box(OU-1.95,OU+1.95,OV+5.50,OV+5.66,3.78,3.94,mat='trim')  # dormer sill band
    for uu in (OU-1.15,OU,OU+1.15):  # three discrete attic windows, centred
        strip(s,((uu-0.45,OV+5.57),(uu+0.45,OV+5.57)),0.5,0.72,4.02,5.24,'rect')
    # Exposed rafter tails on the sides (documented) as well as the front
    s.brackets(((OU+7.05,OV+5.5),(OU+7.05,OV-5.5)),3.95,n=9)
    s.brackets(((OU-7.05,OV-5.5),(OU-7.05,OV+5.5)),3.95,n=9)
    # Gable trellis/louvered openings: dark panel + horizontal slats, both ends
    for sgn in (1,-1):
        uu=OU+sgn*7.02
        strip(s,((uu,OV-0.65),(uu,OV+0.65)),0.5,1.05,2.82,3.66,'rect')
        for i in range(4):
            zz=2.94+i*0.20; s.box(uu-0.05,uu+0.05,OV-0.58,OV+0.58,zz,zz+0.07,mat='trim')
    # Original brick chimney: darker shaft + cap over the stage-3 chimney
    s.box(OU+1.80,OU+2.60,OV-2.80,OV-2.00,4.40,6.92,mat='accent')  # dark brick vs asphalt roof
    s.box(OU+1.70,OU+2.70,OV-2.90,OV-1.90,6.92,7.00,mat='trim')
    # Four square wood porch pillars with capitals, continuous beam, deck fascia
    for uu in (OU-6.7,OU-3.35,OU,OU+3.35):
        s.box(uu-0.15,uu+0.15,OV+7.07,OV+7.37,0.35,3.52,mat='trim')
        s.box(uu-0.24,uu+0.24,OV+6.98,OV+7.46,3.30,3.52,mat='trim')
    s.box(OU-7.05,OU+3.65,OV+7.04,OV+7.40,3.52,3.78,mat='trim')
    s.box(OU-7.05,OU+3.65,OV+7.28,OV+7.44,0.08,0.42,mat='roof')
    # Partly-excavated basement / foundation band
    s.band(OU-7.0,OU+7.0,OV-5.5,OV+5.5,0.02,0.46,mat='roof',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.0m/total 7.0m from nomination form, documented dimensions and photo proportion; Overture height not used for shrunk/merged footprints.",photo_credit="NRHP nomination Photos PDF")
def main():
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/stucco/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
