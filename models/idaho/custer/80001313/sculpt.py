#!/usr/bin/env python3
"""McKendrick House (80001313), 4th St., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). White frame/clapboard house, symmetrical facade centered panel door flanked by two-over-two sash, hip-roofed porch on thin square posts with thicker bases, scrolled bargeboards, flush corner posts/aperture frames, thin molded window heads. Photo from southwest: porch front, gable side right.
MATCH: Chosen 61c739ae v4 score38.0 dist2.0m area81m2 10.5x7.7m, margin over distant named blocks. Assumptive/score criteria met, 4th St.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5/6 judge-fixes (=candidate).
Gaps: Roof form from photo (gable, ridge E-W); porch depth estimated."""
import math, sys
from pathlib import Path
REF="80001313"; NAME='McKendrick House'; GERS="61c739ae-c81c-4371-b8fd-17f29ae95659"
ANG=0; EAVE=3.2; TOTAL=4.9; W=10.2; D=7.4; CX=0; CY=0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.234948,44.503445)
FOOTPRINTS=[
 {'gersId': '61c739ae-c81c-4371-b8fd-17f29ae95659', 'version': 4, 'outline': [[-114.235014, 44.50341], [-114.234882, 44.50341], [-114.234882, 44.50348], [-114.235014, 44.50348], [-114.235014, 44.50341]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008a0629780a8f5cc05c3d27bd6f404640d21a834e088f5cc05c3d27bd6f404640d21a834e088f5cc055185b08724046408a0629780a8f5cc055185b08724046408a0629780a8f5cc05c3d27bd6f404640",-114.234948,44.503445)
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
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.2)

def openings(s):
    win(s,FS,0.5,1.2,0.1,2.7,'door')
    for t in (0.17,0.83): win(s,FS,t,1.18,0.82,2.78)
    win(s,FE,0.42,0.95,0.95,2.65); win(s,FE,0.78,0.8,1.3,2.5)
    for t in (0.3,0.7): win(s,FN,t,1.0,0.9,2.65); win(s,FW,t,0.95,0.95,2.65)

def refinement(s):
    # Shallow low porch roof so the symmetrical facade reads beneath it.
    s.roof_hip(U0+0.5,U1-0.5,V0-1.6,V0+0.12,2.42,2.98,1.4,over=0.12)
    for u in (-4.3,-1.45,1.45,4.3):
        s.box(u-0.09,u+0.09,V0-1.54,V0-1.36,0.45,2.45,mat='trim')
        s.box(u-0.19,u+0.19,V0-1.64,V0-1.26,0,0.48,mat='trim')
    brackets(s,((U0+0.5,V0-1.6),(U1-0.5,V0-1.6)),2.45,n=6)
    for t in (0.17,0.5,0.83):
        panel(s,FS,t,1.5,2.84,3.02,'trim',0.1); panel(s,FS,t,1.5,0.62,0.78,'trim',0.1)
    # Layered bargeboard pediments on both gable ends.
    for seg in (FE,FW):
        pediment(s,seg,0.5,5.9,3.12,4.78,'roof',0.08)
        pediment(s,seg,0.5,5.5,3.18,4.66,'trim',0.15)
    band(s,U0,U1,V0,V1,0.0,0.42,'roof',0.07)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 4.9m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
