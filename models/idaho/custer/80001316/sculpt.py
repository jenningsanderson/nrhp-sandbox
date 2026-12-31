#!/usr/bin/env python3
"""Penwell House (80001316), North Ave., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). Two-story Italianate/Queen Anne house, half-Georgian facade, cross gables, one-story hipped rear section, Italianate-roofed porch on square posts with scrolled/leaf brackets, west bracketed paneled bay under Italianate roof, upper gables with diamond lath designs (not modelled as star/X), corner eave brackets, thin clapboards white with black shutters, asphalt roof, central mansard balustrade removed, one-story side addition. Photo from southwest: porch front, bay left, addition right.
MATCH: Chosen 75ad3086 v1 score25.9 dist14.1m area164m2 17.0x14.1m north of North Ave. Rejected nearest c843a48c 39m2 fragment (too small for two-story house) and 4058138e south-of-street neighbour. Assumptive <=25m, North Ave.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5/6 judge-fixes (=candidate).
Gaps: Cross-gable/mansard centre approximated; shutters as dark side panels only."""
import math, sys
from pathlib import Path
REF="80001316"; NAME='Penwell House'; GERS="75ad3086-5f65-434e-9462-e19807ba5ade"
ANG=0; EAVE=6.2; TOTAL=8.8; W=14.6; D=11.8; CX=-0.8; CY=0.4
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.23167483333333,44.506597666666664)
FOOTPRINTS=[
 {'gersId': '75ad3086-5f65-434e-9462-e19807ba5ade', 'version': 1, 'outline': [[-114.231572, 44.506537], [-114.231577, 44.506662], [-114.231666, 44.506661], [-114.231664, 44.506597], [-114.231786, 44.506595], [-114.231784, 44.506534], [-114.231572, 44.506537]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d6aa5d13d28e5cc0639b5434d64046405f605628d28e5cc01f10e84cda4046401766a19dd38e5cc04f948444da40464046ea3d95d38e5cc038a0a52bd8404640ec6af294d58e5cc097a8de1ad84046401cef8e8cd58e5cc0f2272a1bd6404640d6aa5d13d28e5cc0639b5434d6404640",-114.23167483333333,44.506597666666664)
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
    s.walls(U0+2.6,U1-2.2,V0,V1,0,EAVE); s.roof_gable(U0+2.6,U1-2.2,V0,V1,EAVE,TOTAL,axis='u',over=0.22)
    s.walls(U0+5.0,U1-5.0,V0-0.3,V0+5.5,0,EAVE); s.roof_gable(U0+5.0,U1-5.0,V0-0.3,V0+5.5,EAVE,8.9,axis='v',over=0.2)
    s.walls(U0+2.6,U1-2.2,V1-2.4,V1+0.6,0,3.3); s.roof_hip(U0+2.6,U1-2.2,V1-2.4,V1+0.6,3.3,4.3,1.6,over=0.15)
    s.walls(U1-2.4,U1+1.2,V0+0.8,V1-2.6,0,3.1); s.roof_hip(U1-2.4,U1+1.2,V0+0.8,V1-2.6,3.1,4.2,1.5,over=0.15)
    s.walls(U0-0.6,U0+2.7,V0+2.0,V1-2.0,0,3.4); s.box(U0-0.85,U0+2.85,V0+1.8,V1-1.8,3.4,3.64,mat='roof')

def openings(s):
    win(s,FS,0.5,1.2,0.12,2.8,'door')
    for t in (0.24,0.76): win(s,FS,t,1.1,0.85,2.85); win(s,FS,t,1.1,3.9,5.85)
    win(s,FS,0.5,1.1,3.9,5.85)
    win(s,((U0-0.6,V1-2.0),(U0-0.6,V0+2.0)),0.5,2.6,0.85,2.9,'shop')
    win(s,((U0-0.6,V0+2.0),(U0+2.7,V0+2.0)),0.5,1.1,0.85,2.85)
    win(s,((U1-2.4,V0+0.8),(U1+1.2,V0+0.8)),0.5,1.1,0.85,2.8)
    for t in (0.3,0.65): win(s,FE,t,1.0,0.9,2.75); win(s,FN,t,1.0,3.9,5.85)

def refinement(s):
    s.roof_hip(U0+2.4,U1-2.0,V0-1.85,V0+0.15,2.92,3.5,1.7,over=0.12)
    for u in (U0+3.0,U0+6.2,U0+9.4,U1-2.6):
        s.box(u-0.12,u+0.12,V0-1.77,V0-1.53,0,2.95,mat='trim')
        s.box(u-0.22,u+0.22,V0-1.87,V0-1.43,2.62,2.95,mat='trim')
    brackets(s,((U0+2.4,V0-1.85),(U1-2.0,V0-1.85)),2.95,n=8)
    # Black shutters, enlarged, both floors + bay/addition south faces.
    for t in (0.24,0.76):
        for h0,h1 in ((0.85,2.85),(3.9,5.85)):
            for du in (-0.95,0.95): panel(s,FS,t+du/W,0.58,h0,h1,'accent',0.1)
    for du in (-0.95,0.95): panel(s,FS,0.5+du/W,0.58,3.9,5.85,'accent',0.1)
    bay=((U0-0.6,V0+2.0),(U0+2.7,V0+2.0)); add=((U1-2.4,V0+0.8),(U1+1.2,V0+0.8))
    for seg,L in ((bay,3.3),(add,3.6)):
        for du in (-0.95,0.95): panel(s,seg,0.5+du/L,0.58,0.85,2.85,'accent',0.1)
    # Bracketed bay: corbels under its flat Italianate roof, south + west.
    for u in (U0-0.2,U0+1.05,U0+2.3): s.box(u-0.16,u+0.16,V0+1.72,V0+2.05,2.95,3.42,mat='trim')
    for v in (V0+2.6,CY+0.4,V1-2.6): s.box(U0-0.88,U0-0.55,v-0.16,v+0.16,2.95,3.42,mat='trim')
    pediment(s,((U0+5.0,V0-0.3),(U1-5.0,V0-0.3)),0.5,4.4,6.2,8.8,'trim',0.14)
    # Plain lath gable panel (dark outline, light field; no X/star).
    panel(s,((U0+5.0,V0-0.3),(U1-5.0,V0-0.3)),0.5,2.0,6.5,7.95,'accent',0.18)
    panel(s,((U0+5.0,V0-0.3),(U1-5.0,V0-0.3)),0.5,1.6,6.65,7.8,'trim',0.22)
    for u in (U0+2.8,U1-2.4): s.box(u-0.2,u+0.2,V0-0.2,V0+0.2,5.4,6.2,mat='trim')
    band(s,U0+2.6,U1-2.2,V0,V1,5.88,6.2,'trim',0.1); s.chimney(0.5,CY+1.5,7.2,9.15,0.7,mat='roof')

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.8m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
