#!/usr/bin/env python3
"""Hosford, Emmett, House (80001311), 3rd St., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). Queen Anne / colonial revival house, intersecting gabled ells extending in long saltbox slope to rear, one-story hip-roofed porch in corner between ells on turned pillars, heavy eave/gable-return/window-head molding, thin clapboard fading white, one-over-one/four-pane/tripartite windows, south gable hip-roofed bay, brick chimney, picket fence (not modelled). Photo from northwest: tall gable, external chimney left, porch right.
MATCH: Chosen f530c7b9 v2 score52.6 dist2.4m area120m2 12.6x11.1m name-sim 'Emmett Hosford House', margin over 873eda59. Rejected Bill Chivers fragment/house south.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5/6 judge-fixes (=candidate).
Gaps: Rear saltbox slope approximated; bay/porch placement from text+photo."""
import math, sys
from pathlib import Path
REF="80001311"; NAME='Hosford, Emmett, House'; GERS="f530c7b9-e5d7-4e7a-936e-2eab0cdbc955"
ANG=0; EAVE=5.6; TOTAL=8.0; W=11.8; D=10.6; CX=0; CY=0.8
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.23620424,44.50604664)
FOOTPRINTS=[
 {'gersId': 'f530c7b9-e5d7-4e7a-936e-2eab0cdbc955', 'version': 2, 'outline': [[-114.2362735, 44.5060057], [-114.2362019, 44.5060099], [-114.2361255, 44.5060145], [-114.2361361, 44.5061059], [-114.2362842, 44.5060972], [-114.2362735, 44.5060057]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000055dae21a1f8f5cc0788b76cbc440464032f092ee1d8f5cc0e3f9b1eec44046401b1021ae1c8f5cc0a1664815c5404640ebb996da1c8f5cc005680014c8404640f0e3c3471f8f5cc0704c05cbc740464055dae21a1f8f5cc0788b76cbc4404640",-114.23620424,44.50604664)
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
    s.walls(U0+3.4,U1,V0,V1,0,EAVE); s.roof_gable(U0+3.4,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.22)
    s.walls(U0,U0+5.4,V0-0.6,V1-1.8,0,3.6); s.roof_shed_v(U0,U0+5.4,V0-0.6,V1-1.8,3.5,6.3,over=0.18)
    s.walls(U0+3.4,U1,V1-2.2,V1+0.6,0,3.4); s.roof_shed_v(U0+3.4,U1,V1+0.6,V1-2.2,3.5,5.0,over=0.15)

def openings(s):
    win(s,FN,0.72,1.05,3.75,5.55); win(s,FN,0.30,1.0,3.6,5.25)
    for t in (0.30,0.72): win(s,FN,t,1.0,0.9,2.65)
    win(s,FW,0.3,0.95,0.9,2.6); win(s,FW,0.68,0.95,0.9,2.6)
    for t in (0.22,0.5,0.78): win(s,FE,t,0.95,0.9,2.7); win(s,FE,t,0.95,3.75,5.55)
    win(s,FS,0.85,1.0,3.75,5.55); win(s,FS,0.80,1.1,0.12,2.65,'door')

def refinement(s):
    # Corner porch east of the bay, so the tripartite bay reads uncovered.
    s.roof_hip(U0+7.9,U1-0.4,V0-1.85,V0+0.1,2.7,3.45,1.2,over=0.12)
    for u in (U0+8.3,U0+10.2,U1-0.8):
        s.cyl(u,V0-1.65,0.12,0,2.73,mat='trim'); s.box(u-0.2,u+0.2,V0-1.85,V0-1.45,2.42,2.73,mat='trim')
    brackets(s,((U0+7.9,V0-1.85),(U1-0.4,V0-1.85)),2.73,n=5)
    s.walls(U0+4.0,U0+7.6,V0-1.6,V0+0.1,0,2.9); s.roof_hip(U0+3.9,U0+7.7,V0-1.75,V0+0.15,2.9,3.7,1.15,over=0.12)
    for t in (0.2,0.5,0.8): win(s,((U0+4.0,V0-1.6),(U0+7.6,V0-1.6)),t,0.85,0.8,2.65)
    win(s,((U0+4.0,V0+0.1),(U0+4.0,V0-1.6)),0.5,0.75,0.9,2.55)
    win(s,((U0+7.6,V0-1.6),(U0+7.6,V0+0.1)),0.5,0.75,0.9,2.55)
    # Tapered external brick chimney, dark against the pale ell/saltbox.
    for i,w in enumerate((1.15,1.0,0.85)):
        s.box(U0+3.45-w/2,U0+3.45+w/2,CY+0.55,CY+1.45,i*2.85,(i+1)*2.85,mat='roof')
    s.box(U0+2.92,U0+3.98,CY+0.47,CY+1.53,8.55,8.72,mat='trim')
    band(s,U0+3.4,U1,V0,V1,5.32,5.62,'trim',0.09)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.0m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
