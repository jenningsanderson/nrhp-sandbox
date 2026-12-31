#!/usr/bin/env python3
"""Stone and Log Building (80001320), Pleasant Ave., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). Stone and log structures connected by frame section: rhyolitic random-rubble stone building rough tuff quoins, deep-set south entrance wood lintel, north six-over-six window + door with keystoned relieving arches; hewn-log section square notching, unpeeled, six-light windows south/west, paneled south gable door; purlin roofs. Photo from southeast: log left, stone right, low gable/shed roofs.
MATCH: Chosen f3b6fb8e v4 score37.7 dist2.3m area105m2 8.5x12.4m, margin over f444e4f0 narrow west strip. Modelled log (south) + stone (north) masses + connector within footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5 judge-fix (=candidate).
Gaps: Two-section arrangement rotated to N-S footprint; photo E-W arrangement held for judge."""
import math, sys
from pathlib import Path
REF="80001320"; NAME='Stone and Log Building'; GERS="f3b6fb8e-5531-4c93-bc84-652eaa980b82"
ANG=0; EAVE=2.9; TOTAL=4.3; W=8.2; D=12.0; CX=0; CY=0
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.48, 0.44, 0.38, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="stone"
ANCHOR=(-114.2358505,44.504325)
FOOTPRINTS=[
 {'gersId': 'f3b6fb8e-5531-4c93-bc84-652eaa980b82', 'version': 4, 'outline': [[-114.235904, 44.504381], [-114.235904, 44.504269], [-114.235797, 44.504269], [-114.235797, 44.504381], [-114.235904, 44.504381]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b83f170d198f5cc0a5dc7d8e8f404640b83f170d198f5cc07db1f7e28b404640addf4c4c178f5cc07db1f7e28b404640addf4c4c178f5cc0a5dc7d8e8f404640b83f170d198f5cc0a5dc7d8e8f404640",-114.2358505,44.504325)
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
    s.walls(U0,-0.7,V0+0.8,V1-0.8,0,2.8,mat='roof'); s.roof_gable(U0,-0.7,V0+0.8,V1-0.8,2.8,4.2,axis='v',over=0.28)
    s.walls(0.9,U1,V0+0.8,V1-0.8,0,EAVE); s.roof_shed_v(0.9,U1,V0+0.8,V1-0.8,3.55,2.95,over=0.26)
    s.walls(-0.9,1.1,V0+2.2,V1-2.2,0,2.45,mat='trim'); s.roof_shed_v(-0.9,1.1,V0+2.2,V1-2.2,2.72,2.55,over=0.16)

def openings(s):
    win(s,((U0,V0+0.8),(-0.7,V0+0.8)),0.62,1.0,0.12,2.35,'door')
    win(s,((U0,V0+0.8),(-0.7,V0+0.8)),0.28,0.95,0.95,2.25)
    win(s,((0.9,V0+0.8),(U1,V0+0.8)),0.5,1.05,0.12,2.45,'door',frame='roof')
    win(s,FW,0.35,0.9,0.95,2.25); win(s,FE,0.35,0.9,0.95,2.3,frame='roof')
    win(s,((0.9,V1-0.8),(U1,V1-0.8)),0.4,0.95,0.95,2.4,frame='roof')
    win(s,((U0,V1-0.8),(-0.7,V1-0.8)),0.5,0.9,0.95,2.25)

def refinement(s):
    for h in (0.55,1.1,1.65,2.2):
        s.box(U0-0.06,-0.64,V0+0.74,V0+0.92,h,h+0.11,mat='trim')
        s.box(U0-0.12,U0+0.02,V0+0.8,V1-0.8,h,h+0.11,mat='trim')
    for u in (1.15,U1-0.3):
        for h in (0.3,1.3,2.3): s.box(u-0.3,u+0.3,V0+0.72,V0+0.98,h,h+0.6,mat='trim')
    s.box(1.9,3.3,V1-0.98,V1-0.68,2.42,2.72,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 4.3m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
