#!/usr/bin/env python3
"""Chivers, Bill, House (80001306), 3rd St., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). One-story Queen Anne / colonial revival house, white clapboard, lateral facade, pedimented gable over forward ell with diagonal corners, porch with turned/carved brackets, Queen Anne upper panes in ell window, one-over-one and six-over-six sash with molded heads, dark green trim (pale trim modelled), stone foundation, asphalt roof. Photo from southwest: ell left, porch centre-right, chimney.
MATCH: Chosen 873eda59 v4 score28 dist12.0m area99m2 10.6x9.3m. Rejected nearest 213fa36c 35.8m2 fragment (too small for house, part of Hosford cluster) and f530c7b9 named Emmett Hosford House (separate ref). Assumptive <=25m, 3rd St.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5 judge-fix (=candidate).
Gaps: Ell/porch split estimated from photo within footprint bbox."""
import math, sys
from pathlib import Path
REF="80001306"; NAME='Chivers, Bill, House'; GERS="873eda59-8be9-4977-a557-b6362f6d39d1"
ANG=0; EAVE=3.3; TOTAL=5.0; W=10.4; D=8.8; CX=0; CY=0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.23604900000001,44.506044)
FOOTPRINTS=[
 {'gersId': '873eda59-8be9-4977-a557-b6362f6d39d1', 'version': 4, 'outline': [[-114.236116, 44.506086], [-114.236116, 44.506002], [-114.235982, 44.506002], [-114.235982, 44.506086], [-114.236116, 44.506086]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fd8348861c8f5cc0537b116dc7404640fd8348861c8f5cc0f5da6cacc4404640761c3f541a8f5cc0f5da6cacc4404640761c3f541a8f5cc0537b116dc7404640fd8348861c8f5cc0537b116dc7404640",-114.23604900000001,44.506044)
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
    s.walls(-0.8,U1,V0,V1,0,EAVE); s.roof_gable(-0.8,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    s.prism([(U0+0.9,V0-0.5),(-1.7,V0-0.5),(-0.8,V0+0.5),(-0.8,V1-1.6),(U0,V1-1.6),(U0,V0+0.5)],0,3.3)
    s.roof_gable(U0,-0.8,V0-0.5,V1-1.6,3.3,4.8,axis='v',over=0.3)

def openings(s):
    win(s,((-5.2,-4.9),(-0.8,-4.9)),0.5,1.5,0.9,2.75,'shop',frame='roof')
    win(s,FS,0.22,1.05,0.15,2.55,'door',frame='roof')
    for t in (0.48,0.78): win(s,FS,t,1.0,0.95,2.65,frame='roof')
    win(s,FE,0.5,0.9,1.1,2.6,frame='roof'); win(s,FN,0.4,0.95,0.95,2.6,frame='roof'); win(s,FN,0.75,0.95,0.95,2.6,frame='roof')

def refinement(s):
    s.roof_shed_v(-0.6,U1-0.2,V0-1.85,V0-0.05,2.42,2.92,over=0.18)
    for u in (-0.3,1.9,4.7): s.box(u-0.09,u+0.09,V0-1.74,V0-1.56,0,2.46,mat='roof')
    brackets(s,((-0.6,V0-1.85),(U1-0.2,V0-1.85)),2.46,n=6,mat='roof')
    pediment(s,((-5.2,-4.9),(-0.8,-4.9)),0.5,4.2,3.3,4.05,'trim')
    panel(s,((-5.2,-4.9),(-0.8,-4.9)),0.5,1.5,2.28,2.38,'roof',0.11)
    s.chimney(3.4,1.2,4.2,5.9,0.62,mat='wall'); band(s,U0,U1,V0,V1,0.0,0.45,'roof',0.07)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.6m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
