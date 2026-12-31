#!/usr/bin/env python3
"""Squaw Peak Inn (96000760), 4425 E. Horseshoe Rd., Phoenix.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-az8-13).
1938 Squaw Peak Inn/Ranch main house, Pueblo Revival stuccoed adobe, flat parapeted built-up roof, protruding vigas, steel casement windows, semi-enclosed courtyard, covered patios, fireplace/chimney; detached ca.1929 guest house also Pueblo Revival (not modelled).
MATCH: chosen GERS ef31a42c-f0af-4d08-bba1-9761abcbd466 v1 score 23.2 dist 16.8m area 725m2; identity_held: nearest 16.8m score 23.2, footprint 725m2 main-house complex; guest house (second contributing building, other candidate) not modelled, courtyard ranges shrunk within footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, front at +v; model centre offset (-6.16,9.62)m in uv so bbox stays within footprint bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96000760"; NAME='Squaw Peak Inn'; GERS="ef31a42c-f0af-4d08-bba1-9761abcbd466"
ANG=0; EAVE=3.9; TOTAL=4.5; W=18.0; D=9.0; OU=-6.160; OV=9.616
WALL=[0.78, 0.63, 0.46, 1]; ROOF=[0.78, 0.76, 0.7, 1]; ACCENT=[0.07, 0.09, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-111.98435402,33.56541317)
FOOTPRINTS=[{'gersId': 'ef31a42c-f0af-4d08-bba1-9761abcbd466', 'version': 1, 'outline': [[-111.984471, 33.5655959], [-111.9845374, 33.5652356], [-111.9843107, 33.5652066], [-111.984292, 33.5653078], [-111.9843392, 33.5653139], [-111.9843321, 33.5653523], [-111.9842994, 33.5653482], [-111.9842817, 33.5654442], [-111.9843341, 33.5654509], [-111.9843147, 33.5655566], [-111.9843697, 33.5655636], [-111.9843662, 33.5655824], [-111.984471, 33.5655959]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000001137a79201ff5bc037a04a7265c8404016ac27a902ff5bc07944e0a359c8404095664ef2fefe5bc0df3d9bb058c84040b96ddfa3fefe5bc03c9688015cc84040ee0ad869fffe5bc0b33cb4345cc84040cb79104cfffe5bc0f49bd3765dc840403c1ee9c2fefe5bc01eed6e545dc8404048e3ab78fefe5bc0405bbd7960c840409bf57354fffe5bc0347ff1b160c84040365e1503fffe5bc0bb849e2864c84040182bc5e9fffe5bc06de7566364c840406b1217dbfffe5bc0ba980b0165c840401137a79201ff5bc037a04a7265c84040",-111.98435402,33.56541317)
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
    range_p(s,OU,OV,18.0,9.0,3.9,4.5,'flat')  # main documented range, every range roofed
    range_p(s,OU+-7.0,OV+-7.0,7.0,14.0,3.7,4.3,'flat')  # documented secondary range, roofed, valley at junction
    range_p(s,OU+6.0,OV+-8.0,10.0,7.0,3.7,4.3,'flat')  # documented secondary range, roofed, valley at junction
    # Stage 2: openings/features, open colonnade porch
    F=((OU-9.0,OV+4.5),(OU+9.0,OV+4.5)); Bk=((OU+9.0,OV-4.5),(OU-9.0,OV-4.5))
    Lf=((OU-9.0,OV-4.5),(OU-9.0,OV+4.5)); Rt=((OU+9.0,OV+4.5),(OU+9.0,OV-4.5))
    openings(s,F,[0.14, 0.32, 0.68, 0.86],0.85,1.05,2.55)  # front rhythm, flat dark panels proud with trim backing
    openings(s,Lf,[0.28, 0.72],0.85,1.05,2.55); openings(s,Rt,[0.28, 0.72],0.85,1.05,2.55)  # secondary elevations, same rhythm
    openings(s,Bk,[0.16, 0.38, 0.62, 0.84],0.85,1.05,2.55)
    strip(s,F,0.5,1.05,0.18,2.45,'door')
    strip(s,Bk,0.5,1.05,0.18,2.4,'door')
    openings(s,((OU+-10.5,OV+0.0),(OU+-3.5,OV+0.0)),[],0.85,1.05,2.5)  # interior junction, no opening
    openings(s,((OU+-3.5,OV+-14.0),(OU+-10.5,OV+-14.0)),[0.50],0.85,1.05,2.5)
    openings(s,((OU+1.0,OV+-4.5),(OU+11.0,OV+-4.5)),[0.28, 0.72],0.85,1.05,2.5)
    openings(s,((OU+11.0,OV+-11.5),(OU+1.0,OV+-11.5)),[0.28, 0.72],0.85,1.05,2.5)
    porch_p(s,OU,OV+4.5,15.3,1.9,3.75,'front','shed')  # open colonnade porch
    # Stage 3: materials/refinement, documented chimneys/dormers only
    s.band(OU-9.0,OU+9.0,OV-4.5,OV+4.5,3.58,3.82,mat='trim',off=0.07)  # cornice/frieze band
    s.chimney(OU+-8.0,OV+0,2.9999999999999996,5.6,0.72)  # documented chimney, top within total
    for i in range(9): s.column(OU-8.8+i*2.2,OV+D/2+0.35,3.35,3.62,0.09,mat='trim')  # protruding vigas (short beam ends)
    s.band(OU-W/2,OU+W/2,OV-D/2,OV+D/2,4.18,4.5,mat='wall',off=0.05)  # parapet cap
    # Stage 5: protruding vigas, covered patio, semi-enclosed courtyard wall
    for i in range(9):
        uu=OU-8.0+i*2.0; s.cyl(uu,OV+4.85,0.13,3.28,3.54,mat='trim',seg=8); s.box(uu-0.11,uu+0.11,OV+4.45,OV+5.15,3.30,3.52,mat='trim')
    for i in range(5):
        uu=OU-8.0+i*4.0; s.box(uu-0.11,uu+0.11,OV-5.15,OV-4.45,3.30,3.52,mat='trim')
    porch_p(s,OU,OV-4.5,12.0,1.8,3.55,'back','shed')
    s.box(OU-3.4,OU-1.4,OV-12.2,OV-11.9,0,1.55,mat='wall')
    s.box(OU-0.2,OU+1.0,OV-12.2,OV-11.9,0,1.55,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 4.5m from nomination form, documented dimensions and photo proportion; Overture height not used for shrunk/merged footprints.",photo_credit="NRHP nomination Photos PDF")
def main():
    # wall_color_from_stage writes wall baseColorFactor=WALL (without both, brick/stucco/board render pale beige)
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
