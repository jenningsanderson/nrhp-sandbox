#!/usr/bin/env python3
"""Smith, Henry, House (80001318), 5th St., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). One-and-a-half-story rectangular white thin-clapboard house, one-story hip-roofed porch on thin square posts with broader bases sheltering paneled oval-light front door, plate-glass window with diamond-light upper pane right of door (plain sash modelled), one-over-one sash thin molded heads, asphalt roof, brick chimney single outset course. Photo from southwest: gable left, long side, porch.
MATCH: Chosen 1c50b9b6 v2 score31.5 dist8.5m area150m2 14.3x10.5m. Rejected distant courthouse/sheriff/post-office name-similarity candidates (wrong identity). Assumptive <=25m, 5th St.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5 judge-fix (=candidate).
Gaps: Porch position west/south from photo; diamond lights not modelled."""
import math, sys
from pathlib import Path
REF="80001318"; NAME='Smith, Henry, House'; GERS="1c50b9b6-2d59-42de-84c8-d13be9e678d1"
ANG=0; EAVE=3.6; TOTAL=6.2; W=13.8; D=9.8; CX=0; CY=0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.233883,44.503564499999996)
FOOTPRINTS=[
 {'gersId': '1c50b9b6-2d59-42de-84c8-d13be9e678d1', 'version': 2, 'outline': [[-114.233973, 44.503612], [-114.233973, 44.503517], [-114.233793, 44.503517], [-114.233793, 44.503612], [-114.233973, 44.503612]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000069c9e369f98e5cc0c3efa65b7640464069c9e369f98e5cc072fdbb3e734046402942ea76f68e5cc072fdbb3e734046402942ea76f68e5cc0c3efa65b7640464069c9e369f98e5cc0c3efa65b76404640",-114.233883,44.503564499999996)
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
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)

def openings(s):
    win(s,FS,0.30,1.05,0.12,2.65,'door'); win(s,FS,0.48,1.7,0.8,2.75,'shop')
    for t in (0.72,0.9): win(s,FS,t,0.95,0.95,2.65)
    win(s,FW,0.5,0.75,3.9,5.1); win(s,FW,0.35,0.9,0.95,2.6)
    for t in (0.3,0.65): win(s,FN,t,0.95,0.95,2.65); win(s,FE,t,0.9,0.95,2.6)

def refinement(s):
    s.roof_hip(U0+1.2,U0+9.2,V0-2.1,V0+0.15,2.82,3.72,1.9,over=0.2)
    for u in (U0+1.6,U0+4.2,U0+6.8,U0+8.9):
        s.box(u-0.08,u+0.08,V0-1.98,V0-1.82,0.4,2.85,mat='trim')
        s.box(u-0.18,u+0.18,V0-2.08,V0-1.72,0,0.42,mat='trim')
    _shape(s,FS,0.48,'trim',[(0,2.95),(0.34,2.62),(0,2.29),(-0.34,2.62)],0.12)
    _shape(s,FS,0.48,'accent',[(0,2.87),(0.24,2.62),(0,2.37),(-0.24,2.62)],0.14)
    _shape(s,FS,0.30,'accent',[(0.26*math.cos(a),1.92+0.4*math.sin(a)) for a in [i*math.pi/8 for i in range(16)]],0.12)
    s.chimney(3.8,0.8,5.2,7.0,0.62,mat='wall'); band(s,U0,U1,V0,V1,0.0,0.42,'trim',0.07)
    band(s,U0,U1,V0,V1,3.32,3.58,'trim',0.08)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
