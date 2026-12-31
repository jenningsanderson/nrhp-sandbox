#!/usr/bin/env python3
"""Wilkinson, Clyde, House (80001322), 9th St., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). One-and-a-half-story white frame house, jerkin-head gable roof, colonial revival details, gable-front with hip-roofed enclosed porch (six-pane windows, eight-pane transom door, paneled columns), pediment over porch door, offset wrap-around enclosed porch south, one-over-one sash molded heads, central corbelled brick + 1950s stone chimneys, sheet-metal roof over shingles. Photos SW/W: jerkinhead gable, enclosed porch front.
MATCH: Chosen 90ee3f01 v4 score37.3 dist2.7m area189m2 bbox20.3x11.1m, margin over distant named blocks. Modelled main house east + enclosed porches west/south within footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5/6 judge-fixes (=candidate).
Gaps: Wrap porch extent estimated; jerkinhead approximated by gable + hip caps."""
import math, sys
from pathlib import Path
REF="80001322"; NAME='Wilkinson, Clyde, House'; GERS="90ee3f01-bdc4-412e-9322-8df1ebb1279e"
ANG=0; EAVE=3.7; TOTAL=6.4; W=12.6; D=10.2; CX=2.6; CY=-1.0
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.58, 0.56, 0.52, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.23032983333333,44.50697466666667)
FOOTPRINTS=[
 {'gersId': '90ee3f01-bdc4-412e-9322-8df1ebb1279e', 'version': 4, 'outline': [[-114.230305, 44.507013], [-114.230471, 44.507006], [-114.230463, 44.506913], [-114.230215, 44.506924], [-114.230221, 44.506998], [-114.230304, 44.506994], [-114.230305, 44.507013]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000bdc62e51bd8e5cc0ccd24ecde54046404aeb6f09c08e5cc019709692e540464009fce1e7bf8e5cc068757286e24046401d03b2d7bb8e5cc05cc7b8e2e24046408e76dcf0bb8e5cc097917a4fe5404640d508fd4cbd8e5cc055a2ec2de5404640bdc62e51bd8e5cc0ccd24ecde5404640",-114.23032983333333,44.50697466666667)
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
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,2.2,over=0.25)
    s.walls(U0-4.6,U0+0.2,V0+1.0,V1-1.0,0,3.1); s.roof_hip(U0-4.6,U0+0.2,V0+1.0,V1-1.0,3.1,4.2,1.5,over=0.15)
    s.walls(U0-2.5,U1-2.0,V0-2.2,V0+0.2,0,2.75); s.roof_hip(U0-2.5,U1-2.0,V0-2.2,V0+0.2,2.75,3.5,1.4,over=0.15)
    # Jerkin-head clipped gable walls closing both ends of the main roof.
    _shape(s,FW,0.5,'wall',[(-5.1,3.6),(5.1,3.6),(2.3,5.95),(-2.3,5.95)],0.03)
    _shape(s,FE,0.5,'wall',[(-5.1,3.6),(5.1,3.6),(2.3,5.95),(-2.3,5.95)],0.03)

def openings(s):
    WF=((U0-4.6,V1-1.0),(U0-4.6,V0+1.0))
    win(s,WF,0.5,1.15,0.1,2.8,'door')
    panel(s,WF,0.5,1.15,2.42,2.8,'accent',0.12)
    for t in (0.15,0.85): win(s,WF,t,1.5,0.65,2.7,'shop')
    for t in (0.14,0.38,0.62,0.86): win(s,((U0-2.5,V0-2.2),(U1-2.0,V0-2.2)),t,1.55,0.65,2.55,'shop')
    win(s,FS,0.9,1.0,0.9,2.7); win(s,FE,0.5,0.95,0.95,2.65); win(s,FW,0.5,0.85,4.0,5.3)
    for t in (0.3,0.65): win(s,FN,t,1.0,0.9,2.7)

def refinement(s):
    # Enlarged layered pediment over the enclosed-porch door.
    WF=((U0-4.6,V1-1.0),(U0-4.6,V0+1.0))
    pediment(s,WF,0.5,5.6,3.05,4.28,'roof',0.1)
    pediment(s,WF,0.5,5.2,3.14,4.14,'trim',0.18)
    for v in (V0+1.35,V1-1.35): s.box(U0-4.78,U0-4.42,v-0.18,v+0.18,0,3.12,mat='trim')
    for u in (U0-1.6,U0+1.4,U0+4.4,U0+7.4): s.box(u-0.16,u+0.16,V0-2.36,V0-2.04,0,2.78,mat='trim')
    s.chimney(CX+0.5,CY+0.5,5.6,7.45,0.78,mat='roof'); s.chimney(U1-2.4,V1-1.6,4.6,6.7,0.9,mat='trim')
    band(s,U0,U1,V0,V1,3.4,3.7,'trim',0.09)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 6.4m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
