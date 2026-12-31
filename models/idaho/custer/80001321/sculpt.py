#!/usr/bin/env python3
"""Twin Peaks Sports (80001321), Main Ave., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). Two-story gable-roofed commercial structure, stepped false front molded cornice, hooded corner entrance, rows of one-over-one sash upper story, lower rear apartment entrances + multi-paned front window, matching one-story east section with cornice/transomed paneled door, grey shiplap white trim, shingled awning/sign alterations. Photo from southwest: stepped false front south, long west side, one-story section right/east.
MATCH: Chosen 87d384c7 v2 score28.3 dist11.7m area256m2 11.5x22.2m long N-S main block. Rejected 580c0b2b/d8de4486 west neighbours. East one-story section modelled as front-east subdivision within footprint (no separate east footprint). Assumptive <=25m, Main Ave.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5 judge-fix (=candidate).
Gaps: East section may extend beyond footprint / be demolished; capped within footprint."""
import math, sys
from pathlib import Path
REF="80001321"; NAME='Twin Peaks Sports'; GERS="87d384c7-5e33-4a16-8721-7d0c84b7a321"
ANG=0; EAVE=6.3; TOTAL=8.2; W=11.3; D=21.8; CX=0; CY=0
WALL=[0.52, 0.53, 0.52, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.2337745,44.5053485)
FOOTPRINTS=[
 {'gersId': '87d384c7-5e33-4a16-8721-7d0c84b7a321', 'version': 2, 'outline': [[-114.233847, 44.505248], [-114.233702, 44.505248], [-114.233702, 44.505449], [-114.233847, 44.505449], [-114.233847, 44.505248]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000022516859f78e5cc0492f6af7ab404640a0c03bf9f48e5cc0492f6af7ab404640a0c03bf9f48e5cc0e065868db240464022516859f78e5cc0e065868db240464022516859f78e5cc0492f6af7ab404640",-114.2337745,44.5053485)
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
    s.walls(U0,U1-3.4,V0,V1,0,EAVE); s.roof_gable(U0,U1-3.4,V0,V1,EAVE,TOTAL,axis='v',over=0.32)
    s.box(U0-0.12,U1-3.3,V0-0.32,V0+0.12,0,7.6,mat='wall')
    s.walls(U1-3.6,U1,V0,V0+9.5,0,3.5); s.roof_shed_v(U1-3.6,U1,V0,V0+9.5,3.85,3.5,over=0.22)

def openings(s):
    FF=((U0,V0-0.32),(U1-3.3,V0-0.32)); win(s,FF,0.16,1.15,0.15,2.85,'door'); win(s,FF,0.62,3.4,0.6,2.95,'shop')
    for t in (0.18,0.52,0.86): win(s,FF,t,0.95,4.1,6.0)
    win(s,((U1-3.6,V0),(U1,V0)),0.35,1.0,0.15,2.85,'door'); panel(s,((U1-3.6,V0),(U1,V0)),0.35,1.0,2.55,2.85,'accent',0.11)
    win(s,((U1-3.6,V0),(U1,V0)),0.78,1.5,0.85,2.6,'shop')
    for t in (0.16,0.34,0.52,0.70,0.88): win(s,FW,t,0.92,4.1,6.0)
    for t in (0.22,0.48,0.74): win(s,FW,t,0.95,0.95,2.75); win(s,FE,t,0.92,4.1,6.0)

def refinement(s):
    s.box(U0+0.9,U1-4.2,V0-0.46,V0+0.05,7.6,8.4,mat='wall')
    s.box(U0+2.2,U1-5.5,V0-0.52,V0+0.02,8.4,8.95,mat='wall')
    s.box(U0-0.24,U1-3.18,V0-0.48,V0+0.1,7.32,7.62,mat='trim')
    band(s,U0,U1-3.4,V0,V1,6.02,6.3,'trim',0.10); band(s,U1-3.6,U1,V0,V0+9.5,3.28,3.55,'trim',0.10)
    s.roof_shed_v(U0-0.5,U0+2.3,V0-1.35,V0+0.05,2.95,3.4,over=0.12)
    for u in (U0+0.05,U0+1.95): s.box(u-0.09,u+0.09,V0-1.28,V0-1.1,0,2.98,mat='trim')
    s.chimney(U0+2.2,V1-4.5,7.0,9.0,0.62,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 8.2m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
