#!/usr/bin/env python3
"""False-Front Commercial Building (80001310), Main Ave., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). One-story commercial building, shiplapped false front with molded cornice, symmetrical facade: paneled transom door flanked by shiplapped-over windows, gable roof metal sheeting, rear lean-to with paneled door/single-light window, recent east door/window. Photo from northeast: tall pale false front, long gable side, cinder neighbour right.
MATCH: Chosen 79bfe505 v4 score23.8 dist16.2m area74m2 11.3x6.5m: size/orientation fit narrow false-front store. Rejected 927b6406 384m2 merged block east and deda460c N-S long block (wrong orientation). Assumptive <=25m, Main Ave.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5/6 judge-fixes (=candidate).
Gaps: False-front orientation east inferred from photo view; held for judge."""
import math, sys
from pathlib import Path
REF="80001310"; NAME='False-Front Commercial Building'; GERS="79bfe505-dc18-404a-a71e-60fb3f49dd5f"
ANG=0; EAVE=3.4; TOTAL=5.1; W=11.0; D=6.2; CX=0; CY=0
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.23711499999999,44.5044685)
FOOTPRINTS=[
 {'gersId': '79bfe505-dc18-404a-a71e-60fb3f49dd5f', 'version': 4, 'outline': [[-114.237044, 44.504498], [-114.237186, 44.504498], [-114.237186, 44.504439], [-114.237044, 44.504439], [-114.237044, 44.504498]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a2ed98ba2b8f5cc0de72f563934046406b44300e2e8f5cc0de72f563934046406b44300e2e8f5cc0d9e9077591404640a2ed98ba2b8f5cc0d9e9077591404640a2ed98ba2b8f5cc0de72f56393404640",-114.23711499999999,44.5044685)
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
    _quad(s,seg,t,frame,-w/2-0.16,w/2+0.16,h0-0.13,h1+0.13,0.055)
    _quad(s,seg,t,mat,-w/2,w/2,h0,h1,0.075)
    if kind=='sash':
        _quad(s,seg,t,'trim',-w/2,w/2,(h0+h1)/2-0.045,(h0+h1)/2+0.045,0.09)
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
        s.box(u-0.14,u+0.14,v-0.14,v+0.14,h-0.52,h,mat=mat)

def massing(s):
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.22)
    s.box(U1-0.2,U1+0.18,V0-0.15,V1+0.15,0,5.35,mat='wall')
    s.walls(U0-1.7,U0+0.2,V0+0.7,V1-0.7,0,2.6); s.roof_shed_u(U0-1.7,U0+0.2,V0+0.7,V1-0.7,2.45,3.0,over=0.12)

def openings(s):
    # Symmetrical boarded facade: centred door, mirrored boarded windows.
    FF=((U1+0.18,V0),(U1+0.18,V1))
    win(s,FF,0.5,1.3,0.12,3.0,'door',mat='trim',frame='accent')
    panel(s,FF,0.5,1.05,2.5,2.92,'accent',0.13)
    panel(s,FF,0.5,0.12,0.15,2.45,'accent',0.13)
    for t in (0.18,0.82):
        panel(s,FF,t,1.65,0.7,2.92,'accent',0.09)
        panel(s,FF,t,1.4,0.82,2.8,'trim',0.12)
        for h in (1.12,1.52,1.92,2.32): panel(s,FF,t,1.4,h,h+0.12,'accent',0.15)
        panel(s,FF,t,1.8,2.92,3.12,'roof',0.12)
    for t in (0.3,0.62): win(s,FN,t,0.95,1.0,2.65); win(s,FS,t,0.95,1.0,2.65)
    win(s,((U0-1.7,V0+0.7),(U0-1.7,V1-0.7)),0.5,1.0,0.12,2.4,'door')

def refinement(s):
    s.box(U1-0.3,U1+0.42,V0-0.22,V1+0.22,5.0,5.42,mat='roof')
    band(s,U1-0.25,U1+0.25,V0,V1,3.18,3.44,'roof',0.1)
    for v in (V0+0.25,V1-0.25): s.box(U1+0.08,U1+0.38,v-0.16,v+0.16,0,5.05,mat='roof')

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.1m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
