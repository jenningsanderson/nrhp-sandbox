#!/usr/bin/env python3
"""Peck, Bill, House (80001315), 16 Main Ave., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). One-story classic cottage, truncated hip roof over cubical massing, hip-roofed porches south/north/west, front porch turned pillars + scroll brackets, centered corbelled brick chimney, narrow white shiplap, red window frames/porch brackets (pale trim modelled), three openings each south/east/west, south door flanked by windows. Photo from southeast: hip roof, chimney, bluff behind.
MATCH: Chosen 4ffab3da v2 score90 point-in area106m2 8.6x15.3m. Modelled cubical main block + porches within long footprint; north extension demoted as porch/addition.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5/6 judge-fixes (=candidate).
Gaps: Footprint longer than cubical house; main-block position estimated."""
import math, sys
from pathlib import Path
REF="80001315"; NAME='Peck, Bill, House'; GERS="4ffab3da-2e11-4ca8-af43-0a17a53fe38f"
ANG=0; EAVE=3.3; TOTAL=5.3; W=8.4; D=8.4; CX=0; CY=-2.5
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.52, 0.5, 0.47, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.2390285,44.5050628)
FOOTPRINTS=[
 {'gersId': '4ffab3da-2e11-4ca8-af43-0a17a53fe38f', 'version': 2, 'outline': [[-114.2389744, 44.5049996], [-114.238992, 44.5051321], [-114.2390826, 44.505126], [-114.239065, 44.5049935], [-114.2389744, 44.5049996]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003325485b4b8f5cc01d3fafd3a34046405c001aa54b8f5cc074d42c2ba8404640bb021b214d8f5cc0fd2d01f8a7404640912749d74c8f5cc0a69883a0a34046403325485b4b8f5cc01d3fafd3a3404640",-114.2390285,44.5050628)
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
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,2.9,over=0.22)
    s.walls(U0+0.8,U1-0.8,V1+0.1,V1+2.6,0,2.55); s.roof_shed_v(U0+0.8,U1-0.8,V1+2.6,V1+0.1,2.55,2.85,over=0.12)

def openings(s):
    # Documented red frames: no red material in palette, so wide dark-accent
    # frames (legible against white shiplap, as in the photo) proxy them.
    win(s,FS,0.5,1.1,0.12,2.6,'door',frame='accent')
    for t in (0.16,0.84): win(s,FS,t,1.0,0.9,2.65,frame='accent')
    for t in (0.2,0.5,0.8): win(s,FE,t,0.95,0.9,2.65,frame='accent'); win(s,FW,t,0.95,0.9,2.65,frame='accent')
    win(s,FN,0.5,1.0,0.9,2.65,frame='accent')

def refinement(s):
    # Low, shallow porch roofs (not slabs); dark brackets/capitals proxy red.
    s.roof_hip(U0+0.4,U1-0.4,V0-1.55,V0+0.1,2.55,3.08,1.3,over=0.12)
    s.roof_hip(U0-1.45,U0+0.1,V0+1.2,V1-1.2,2.55,3.05,1.1,over=0.12)
    for u in (-3.7,-1.25,1.25,3.7):
        s.cyl(u,V0-1.35,0.11,0,2.58,mat='trim'); s.box(u-0.2,u+0.2,V0-1.55,V0-1.15,2.3,2.6,mat='accent')
    for v in (V0+1.6,CY,V1-1.6):
        s.cyl(U0-1.25,v,0.11,0,2.58,mat='trim'); s.box(U0-1.45,U0-1.05,v-0.2,v+0.2,2.3,2.6,mat='accent')
    brackets(s,((U0+0.4,V0-1.55),(U1-0.4,V0-1.55)),2.58,n=7,mat='accent')
    brackets(s,((U0-1.45,V1-1.2),(U0-1.45,V0+1.2)),2.58,n=5,mat='accent')
    band(s,U0,U1,V0,V1,3.06,3.3,'accent',0.08)
    # Corbelled brick chimney: dark stacked sections widening to a cap.
    s.box(-0.48,0.48,CY-0.48,CY+0.48,4.5,5.72,mat='accent')
    s.box(-0.6,0.6,CY-0.6,CY+0.6,5.72,5.94,mat='accent')
    s.box(-0.52,0.52,CY-0.52,CY+0.52,5.94,6.14,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.3m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
