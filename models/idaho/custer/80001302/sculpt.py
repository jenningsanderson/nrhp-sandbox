#!/usr/bin/env python3
"""Bux's Place (80001302), 321 Main Ave., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). Two-story horizontal log structure, shiplap/clapboard false front over north gable facade, unpeeled round logs chinked lime/adobe, half-dovetail notching, storefront corner posts + simple cornice, tripartite transomed door/windows under molded entablature, neon sign (lettering not modelled). Photo from northwest: tall pale false front, log east side, gable roof behind.
MATCH: Chosen f618b9f7 v3 score90 point-in area296m2 bbox16.8x21.9m. Modelled main log block 11.5x19m within footprint (east strip demoted as addition/merged edge), false front north. Rejected 3f155d64 west neighbour.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5 judge-fix (=candidate).
Gaps: Footprint wider than photo front; east strip demoted. Sign shape omitted, no lettering."""
import math, sys
from pathlib import Path
REF="80001302"; NAME="Bux's Place"; GERS="f618b9f7-0c93-4251-90f6-2dfcf312e245"
ANG=0; EAVE=6.0; TOTAL=7.6; W=8.8; D=11.5; CX=-1.2; CY=6.3
WALL=[0.45, 0.36, 0.27, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.23582883333334,44.50469633333333)
FOOTPRINTS=[
 {'gersId': 'f618b9f7-0c93-4251-90f6-2dfcf312e245', 'version': 3, 'outline': [[-114.235726, 44.504633], [-114.235753, 44.504824], [-114.235937, 44.504811], [-114.235912, 44.504639], [-114.235824, 44.504645], [-114.235821, 44.504626], [-114.235726, 44.504633]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000048348122168f5cc0bebd6bd097404640c53bc093168f5cc0321ea5129e404640a6ba8097198f5cc09dd497a59d404640f92ea52e198f5cc0a0a4c0029840464029e78bbd178f5cc0828b15359840464071adf6b0178f5cc00c5bb3959740464048348122168f5cc0bebd6bd097404640",-114.23582883333334,44.50469633333333)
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
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.3)
    s.box(U0-0.15,U1+0.15,V1-0.25,V1+0.15,0,7.9,mat='trim')

def openings(s):
    FF=((U1,V1+0.15),(U0,V1+0.15)); win(s,FF,0.5,1.1,0.15,3.05,'door')
    for t in (0.19,0.81): win(s,FF,t,2.7,0.75,3.05,'shop')
    for t in (0.3,0.7): win(s,FE,t,0.85,1.2,2.7); win(s,FE,t,0.85,4.0,5.5)
    win(s,FW,0.5,0.85,1.2,2.7); win(s,FS,0.35,0.9,1.1,2.7); win(s,FS,0.65,0.9,3.9,5.4)

def refinement(s):
    s.box(U0-0.28,U1+0.28,V1-0.3,V1+0.34,3.18,3.58,mat='trim')
    s.box(U0-0.28,U1+0.28,V1-0.3,V1+0.34,7.55,7.95,mat='trim')
    for u in (U0+0.18,U1-0.18,CX-0.85,CX+0.85): s.box(u-0.14,u+0.14,V1+0.12,V1+0.42,0,3.25,mat='trim')
    for t in (0.19,0.81): panel(s,((U1,V1+0.15),(U0,V1+0.15)),t,2.7,0.12,0.68,'trim',0.10)
    panel(s,((U1,V1+0.15),(U0,V1+0.15)),0.5,0.55,4.6,6.3,'accent',0.10)
    for h in (0.9,1.8,2.7,3.6,4.5,5.4):
        s.box(U1-0.04,U1+0.10,V0,V1,h,h+0.13,mat='trim'); s.box(U0-0.10,U0+0.04,V0,V1,h,h+0.13,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 7.6m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
