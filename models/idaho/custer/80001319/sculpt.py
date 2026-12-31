#!/usr/bin/env python3
"""Stone Building (80001319), 3rd St., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). Rubble stone building behind Cold Storage along Third Street, long gabled one-and-a-half stories, iron doors/windows in tuff-quoined round arches with heavy outset keystones, later paneled wooden doors with flat tuff lintels, uncoursed rhyolitic rubble adobe/lime mortar, iron-sheet roof raised on south wall to longer shallower slope in lighter tuff. Photos SW/NW: long stone block, big timber doors, arched openings.
MATCH: Chosen 7a857470 v4 score90 point-in area160m2 13.4x12.7m. Modelled long E-W gabled block within footprint; photo length may exceed footprint, held. Rejected Cold Storage merged footprint south.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5/6 judge-fixes (=candidate).
Gaps: Footprint near-square vs long photo building; orientation E-W from photos, length capped to footprint."""
import math, sys
from pathlib import Path
REF="80001319"; NAME='Stone Building'; GERS="7a857470-158a-4d54-a84a-49dc5952e2b4"
ANG=0; EAVE=3.9; TOTAL=6.1; W=13.2; D=9.6; CX=0; CY=0
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"
ANCHOR=(-114.2362155,44.5054795)
FOOTPRINTS=[
 {'gersId': '7a857470-158a-4d54-a84a-49dc5952e2b4', 'version': 4, 'outline': [[-114.2363, 44.505533], [-114.236295, 44.505422], [-114.236131, 44.505426], [-114.236136, 44.505537], [-114.2363, 44.505533]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000de02098a1f8f5cc03e062b4eb5404640554d10751f8f5cc0e75608abb140464098a432c51c8f5cc0284696ccb1404640215a2bda1c8f5cc07ff5b86fb5404640de02098a1f8f5cc03e062b4eb5404640",-114.2362155,44.5054795)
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
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.walls(U0,U1,V0,V0+1.3,EAVE-0.7,EAVE+0.55)
    s.roof_shed_v(U0,U1,V0-0.1,CY+0.8,4.5,6.1,over=0.14)
    s.roof_shed_v(U0,U1,V1,CY+0.8,4.3,6.1,over=0.14)
    # Solid gable-end walls closing the asymmetric profile (no fins).
    _shape(s,FE,0.5,'wall',[(-4.8,3.8),(4.8,3.8),(4.8,4.32),(0.8,6.08),(-4.8,4.52)],0.04)
    _shape(s,FW,0.5,'wall',[(-4.8,3.8),(4.8,3.8),(4.8,4.52),(-0.8,6.08),(-4.8,4.32)],0.04)

def openings(s):
    win(s,FS,0.30,2.9,0.1,3.2,'door',mat='trim',frame='accent')
    win(s,FS,0.68,1.25,0.1,2.85,'arch',mat='accent',frame='trim')
    win(s,FS,0.88,1.1,0.9,2.75,'arch',mat='accent',frame='trim'); win(s,FS,0.08,1.1,0.2,2.65,'arch',mat='accent',frame='trim')
    win(s,FN,0.28,2.6,0.1,3.0,'door',mat='trim',frame='accent'); win(s,FN,0.62,1.8,0.75,2.8,'shop',frame='accent')
    win(s,FN,0.88,1.15,0.2,2.75,'arch',mat='accent',frame='trim')
    win(s,FE,0.5,1.0,1.05,2.7,frame='accent'); win(s,FW,0.5,1.0,1.05,2.7,frame='accent')

def refinement(s):
    # Corner quoins only (small blocks at corners, no striped end slabs).
    for u in (U0+0.24,U1-0.24):
        for v in (V0+0.24,V1-0.24):
            for h in (0.35,1.55,2.75): s.box(u-0.28,u+0.28,v-0.28,v+0.28,h,h+0.65,mat='trim')
    # Enlarged outset keystones over the arches.
    for t in (0.08,0.68,0.88):
        u=U0+W*t; s.box(u-0.19,u+0.19,V0-0.2,V0+0.02,2.62,3.3,mat='trim')
    u=U0+W*0.12; s.box(u-0.19,u+0.19,V1-0.02,V1+0.2,2.62,3.3,mat='trim')
    # Timber door divisions on the big south/north doors.
    for t in (0.30-1.45/W,0.30,0.30+1.45/W): panel(s,FS,t,0.12,0.15,3.15,'accent',0.12)
    for t in (0.28-1.3/W,0.28,0.28+1.3/W): panel(s,FN,t,0.12,0.15,2.95,'accent',0.12)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.1m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
