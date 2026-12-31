#!/usr/bin/env python3
"""Building at 247 Pleasant Avenue (80001301), 247 Pleasant Ave., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). One-story hip-roofed classic cottage, three gabled/hipped extensions, pedimented front gable, white shiplap, mint-green trim (modelled trim), offset hip-roofed front porch, panel door + one-over-one window, grey asphalt roof, brick chimney, matching gable garage to rear. Photo from north: front gable right, porch left.
MATCH: Chosen 8f440167 v2 score24.9 dist15.1m area268m2 10.7x28.7m south of Pleasant Ave: long N-S footprint = house (north) + rear garage (south), both nominated, modelled as two masses. Rejected 11cacea7 north of street (wrong side/front) and smaller neighbours. Assumptive nearest-defensible <=25m, road Pleasant Ave.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5 judge-fix (=candidate).
Gaps: House/garage split within merged footprint estimated from photo; mint trim approximated by pale trim material."""
import math, sys
from pathlib import Path
REF="80001301"; NAME='Building at 247 Pleasant Avenue'; GERS="8f440167-82cb-4f90-94b2-5cc7bdbdd05e"
ANG=0; EAVE=3.2; TOTAL=4.9; W=10.4; D=11.5; CX=0; CY=8.2
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.2367935,44.50341)
FOOTPRINTS=[
 {'gersId': '8f440167-82cb-4f90-94b2-5cc7bdbdd05e', 'version': 2, 'outline': [[-114.236742, 44.50354], [-114.236861, 44.503536], [-114.236845, 44.50328], [-114.236726, 44.503284], [-114.236742, 44.50354]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bde5eac7268f5cc02a1dacff73404640aa2c0abb288f5cc0e82d1ede73404640274eee77288f5cc08d5da27a6b4046403a07cf84268f5cc0cf4c309c6b404640bde5eac7268f5cc02a1dacff73404640",-114.2367935,44.50341)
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
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.2,over=0.35)
    s.walls(-0.6,4.8,V1-3.2,V1+0.9,0,3.5); s.roof_gable(-0.6,4.8,V1-3.2,V1+0.9,3.5,5.3,axis='v',over=0.25)
    s.walls(U1-0.2,U1+0.9,V0+2.0,V0+5.4,0,2.9); s.roof_gable(U1-0.2,U1+0.9,V0+2.0,V0+5.4,2.9,4.0,axis='u',over=0.2)
    s.walls(-3.4,3.4,-7.5,-2.0,0,2.7); s.roof_gable(-3.4,3.4,-7.5,-2.0,2.7,4.1,axis='v',over=0.25)

def openings(s):
    win(s,(( -0.6,V1+0.9),(4.8,V1+0.9)),0.68,1.5,0.95,2.7)
    win(s,FN,0.16,1.05,0.15,2.5,'door'); win(s,FN,0.34,1.0,0.95,2.6)
    win(s,FS,0.35,1.0,0.95,2.45); win(s,FS,0.70,1.0,0.95,2.45)
    for t in (0.3,0.65): win(s,FE,t,0.95,0.95,2.5); win(s,FW,t,0.95,0.95,2.5)
    win(s,((-3.4,-2.0),(3.4,-2.0)),0.5,2.6,0.1,2.3,'door')

def refinement(s):
    s.roof_hip(U0-0.2,-0.2,V1-0.2,V1+2.1,2.75,3.6,1.5,over=0.2)
    for u in (-4.9,-3.3,-1.7,-0.45): s.box(u-0.09,u+0.09,V1+1.72,V1+1.9,0,2.78,mat='trim')
    for u in (-0.6,4.8): s.box(u-0.11,u+0.11,V1+0.82,V1+1.02,0,3.5,mat='trim')
    pediment(s,((-0.6,V1+0.9),(4.8,V1+0.9)),0.5,5.2,3.5,5.25,'trim',0.16)
    band(s,U0,U1,V0,V1,3.02,3.22,'trim',0.08); s.chimney(1.8,CY+1.5,4.0,5.7,0.65,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.2m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
