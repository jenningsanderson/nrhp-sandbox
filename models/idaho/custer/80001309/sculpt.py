#!/usr/bin/env python3
"""Custer County Jail (80001309), Main Ave., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). Custer County Jail: three coursed rock-faced rhyolitic stone walls, rear random rubble to courses, concrete cap stepping down sides hiding shallow tarred lean-to roof, deep-set modern windows/door, original barred side windows, heavy stone lintels. Photo from northwest: long low stone block, arched quonset neighbour left (not modelled).
MATCH: Chosen a3f42e90 v1 score22.2 dist17.8m area84m2 12.2x7.6m behind/southwest of courthouse. Rejected a69b5e43 Custer County Courthouse and 90faf7ef school (wrong identity, duplicate claims) and sheriff/merged blocks. Assumptive <=25m, Main Ave rear of courthouse.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5 judge-fix (=candidate).
Gaps: Photo length suggests longer than 12.2m footprint; modelled to footprint, held for judge."""
import math, sys
from pathlib import Path
REF="80001309"; NAME='Custer County Jail'; GERS="a3f42e90-67b7-448c-ac6a-b2d3bc1b640f"
ANG=0; EAVE=3.6; TOTAL=4.1; W=12.0; D=7.4; CX=0; CY=0
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"
ANCHOR=(-114.230934225,44.50475265)
FOOTPRINTS=[
 {'gersId': 'a3f42e90-67b7-448c-ac6a-b2d3bc1b640f', 'version': 1, 'outline': [[-114.2308573, 44.5047229], [-114.230862, 44.5047872], [-114.2310106, 44.5047824], [-114.231007, 44.5047181], [-114.2308573, 44.5047229]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000be62b25dc68e5cc069858ec29a404640e8f86871c68e5cc03fb8f1dd9c404640e101afe0c88e5cc057ccadb59c4046406a8995d1c88e5cc081994a9a9a404640be62b25dc68e5cc069858ec29a404640",-114.230934225,44.50475265)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2; U0,U1,V0,V1=CX-W2,CX+W2,CY-D2,CY+D2
FS=((U0,V0),(U1,V0)); FN=((U1,V1),(U0,V1)); FE=((U1,V0),(U1,V1)); FW=((U0,V1),(U0,V0))

# Plain openings: single-quad dark glazing (accent), simple trim frame,
# meeting rail only for sash. Segment order gives outward normal
# (FS L->R, FN R->L, FE bottom->top, FW top->bottom).
def _pt(seg,t,along,h,off):
    a,b=seg; du,dv=b[0]-a[0],b[1]-a[1]; L=math.hypot(du,dv) or 1
    cu=a[0]+du*t+du/L*along+dv/L*off; cv=a[1]+dv*t+dv/L*along-du/L*off
    x,y=T(cu,cv); return [x,h,-y]
def _quad(s,seg,t,mat,a0,a1,h0,h1,off=0.07):
    s.B.g.quad(mat,_pt(seg,t,a0,h0,off),_pt(seg,t,a1,h0,off),_pt(seg,t,a1,h1,off),_pt(seg,t,a0,h1,off),u=1,v=1)
def _shape(s,seg,t,mat,outline,off=0.07):
    pts=[_pt(seg,t,a,h,off) for a,h in outline]
    for i in range(1,len(pts)-1): s.B.g.triangle(mat,pts[0],pts[i],pts[i+1])
def win(s,seg,t,w,h0,h1,kind='sash',mat='accent',frame='trim'):
    if kind=='arch':
        def out(ww,hh0,hh1):
            r=ww/2; sp=hh1-r; o=[(-r,hh0),(r,hh0),(r,sp)]
            for i in range(1,8):
                ang=math.pi*i/8; o.append((r*math.cos(ang),sp+r*math.sin(ang)))
            o.append((-r,sp)); return o
        _shape(s,seg,t,frame,out(w+0.30,h0-0.07,h1+0.15),0.055)
        _shape(s,seg,t,mat,out(w,h0,h1),0.075)
        _quad(s,seg,t,frame,-w/2,w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,0.09)
        _quad(s,seg,t,frame,-w/2-0.15,w/2+0.15,h0-0.17,h0-0.03,0.09); return
    _quad(s,seg,t,frame,-w/2-0.09,w/2+0.09,h0-0.08,h1+0.08,0.055)
    _quad(s,seg,t,mat,-w/2,w/2,h0,h1,0.075)
    if kind=='sash':
        _quad(s,seg,t,frame,-w/2,w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,0.09)
    elif kind=='shop':
        n=max(1,int(w/1.15))
        for i in range(1,n): _quad(s,seg,t,frame,-w/2+w*i/n-0.035,-w/2+w*i/n+0.035,h0,h1,0.09)
        _quad(s,seg,t,frame,-w/2,w/2,h1-0.58,h1-0.50,0.09)
    elif kind=='door':
        _quad(s,seg,t,'accent',-w*0.32,w*0.32,h1-0.88,h1-0.20,0.09)
        if w>1.3: _quad(s,seg,t,frame,-0.04,0.04,h0,h1,0.095)
def panel(s,seg,t,w,h0,h1,mat='trim',off=0.06): _quad(s,seg,t,mat,-w/2,w/2,h0,h1,off)
def pediment(s,seg,t,w,h0,h1,mat='trim',off=0.12):
    _shape(s,seg,t,mat,[(-w/2,h0),(w/2,h0),(0,h1)],off)
    panel(s,seg,t,w+0.3,h0-0.28,h0,mat,off)
def band(s,u0,u1,v0,v1,h0,h1,mat='trim',off=0.06):
    for seg in (((u0,v0),(u1,v0)),((u1,v1),(u0,v1)),((u0,v1),(u0,v0)),((u1,v0),(u1,v1))):
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]); _quad(s,seg,0.5,mat,-L/2,L/2,h0,h1,off)
def brackets(s,seg,h,n=8,mat='trim'):
    a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1])
    _quad(s,seg,0.5,mat,-L/2,L/2,h-0.54,h-0.40,0.06)
    for i in range(n):
        t=(i+0.5)/n; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
        s.box(u-0.10,u+0.10,v-0.10,v+0.10,h-0.52,h,mat=mat)

def massing(s):
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_shed_v(U0,U1,V0,V1,4.05,3.55,over=0.22)
    s.box(U0-0.12,U1+0.12,V1-0.3,V1+0.12,EAVE,4.25,mat='wall')

def openings(s):
    win(s,FN,0.5,1.05,0.15,2.55,'door',frame='roof')
    for t in (0.16,0.34,0.68,0.86): win(s,FN,t,0.78,1.15,2.75,frame='roof')
    for t in (0.3,0.7): win(s,FE,t,0.72,1.25,2.65,frame='roof'); win(s,FW,t,0.72,1.25,2.65,frame='roof'); win(s,FS,t,0.78,1.15,2.75,frame='roof')

def refinement(s):
    band(s,U0,U1,V0,V1,3.45,3.68,'trim',0.10)
    for h in (0.85,1.7,2.55): band(s,U0,U1,V0,V1,h,h+0.07,'trim',0.045)
    for t in (0.16,0.34,0.68,0.86):
        u=U0+W*(1-t)
        for du in (-0.24,0.0,0.24): s.box(u+du-0.035,u+du+0.035,V1+0.02,V1+0.14,1.15,2.75,mat='roof')
        s.box(u-0.55,u+0.55,V1-0.02,V1+0.16,2.78,3.02,mat='trim')
    for v in (V0+2.2,V0+5.2):
        for dv in (-0.2,0.0,0.2): s.box(U0-0.14,U0-0.02,v+dv-0.035,v+dv+0.035,1.25,2.65,mat='roof')
    s.box(U0-0.12,U1+0.12,V0-0.12,V0+0.3,EAVE,4.18,mat='wall')
    for u in (U0+0.3,U1-0.3): s.box(u-0.3,u+0.3,V0-0.05,V1+0.05,0,3.7,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.1m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
