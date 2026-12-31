#!/usr/bin/env python3
"""I.O.O.F. Hall (80001312), Main Ave., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). Two-story I.O.O.F. Hall built in sections: twin identical gabled sections, roof later extended to one truncated gable, original gables apparent on facade as raised decoration with Queen Anne woodwork fans over IOOF letters (lettering not modelled), upper one-over-one sash with molded heads, lower 1970s board-and-batten + single-pane windows, covered rear stair, rubble foundation. Photo from northwest: twin-gable front, dark lower storey, long white side.
MATCH: Chosen 396a640f v1 score34.7 dist5.3m area506m2 merged L bbox20.6x34.5m. Modelled main hall 14x26m in west/north part of footprint; east/south merged extent demoted, not overscaled. Rejected 95865f92 east neighbour.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5 judge-fix (=candidate).
Gaps: Merged footprint extent uncertain; twin-gable front north inferred from photo view."""
import math, sys
from pathlib import Path
REF="80001312"; NAME='I.O.O.F. Hall'; GERS="396a640f-7479-4071-8cc9-753779bdeb18"
ANG=0; EAVE=6.4; TOTAL=9.2; W=11.0; D=18.0; CX=-3.5; CY=7.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.23399726666666,44.504778933333334)
FOOTPRINTS=[
 {'gersId': '396a640f-7479-4071-8cc9-753779bdeb18', 'version': 1, 'outline': [[-114.2339756, 44.5046371], [-114.2339906, 44.5047651], [-114.2338786, 44.5047711], [-114.2338976, 44.5049421], [-114.2341376, 44.5049281], [-114.2341036, 44.5046301], [-114.2339756, 44.5046371]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f783cb74f98e5cc0946cd0f29740464092a4b5b3f98e5cc0c2548e249c404640fe8ef2ddf78e5cc0a43be3569c4046403aa7a32df88e5cc0d1ef56f1a1404640e4b0451cfc8e5cc06c2ae67ba14046400e78aa8dfb8e5cc0e20918b897404640f783cb74f98e5cc0946cd0f297404640",-114.23399726666666,44.504778933333334)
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
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.35)
    s.box(U0-0.12,U1+0.12,V1-0.3,V1+0.14,0,8.1,mat='wall')
    s.box(U0-0.16,U1+0.16,V1-0.34,V1+0.30,0,3.35,mat='roof')

def openings(s):
    FF=((U1,V1+0.30),(U0,V1+0.30))
    for t in (0.16,0.34,0.62,0.84): win(s,((U1,V1+0.14),(U0,V1+0.14)),t,1.0,3.95,5.95)
    for t in (0.20,0.80): win(s,FF,t,1.8,0.75,2.85,'shop')
    win(s,FF,0.5,1.15,0.12,2.85,'door')

def refinement(s):
    for cx in (CX-2.75,CX+2.75):
        seg=((cx-2.6,V1+0.16),(cx+2.6,V1+0.16))
        pediment(s,seg,0.5,5.0,6.15,7.95,'trim',0.22)
        _shape(s,seg,0.5,'wall',[(-2.15,6.32),(2.15,6.32),(0,7.68)],0.30)
        for du in (-1.1,0.0,1.1): s.box(cx+du-0.06,cx+du+0.06,V1+0.34,V1+0.46,6.32,7.15-abs(du)*0.55,mat='trim')
    s.box(U0-0.2,U1+0.2,V1-0.36,V1+0.36,3.3,3.58,mat='trim')
    for v in (V0+3.0,V0+7.5,V0+12.0,V0+16.0):
        win(s,((U1,v-0.5),(U1,v+0.5)),0.5,0.95,3.95,5.95); win(s,((U1,v-0.5),(U1,v+0.5)),0.5,0.9,0.95,2.7)
    for t in (0.35,0.65): win(s,FW,t,0.95,3.95,5.95)
    band(s,U0,U1,V0,V1,6.15,6.42,'trim',0.10); s.chimney(U1-1.6,V0+3.5,7.0,9.4,0.6,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.2m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
