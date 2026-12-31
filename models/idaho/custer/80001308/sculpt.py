#!/usr/bin/env python3
"""Chivers, Thomas, House (80001308), Challis Creek Rd., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). Two-story Queen Anne / colonial revival house, cross gables, one-story hipped front porch and hipped rear wrap addition, oval-light front door, stained-glass bay window, enclosed eaves with returns, molded window heads, rough-cut clapboards buff with brown trim, rock foundation. Photo from northwest: tall gable front, bay below, porch right.
MATCH: Chosen b7d5effa v4 score9.4 dist30.6m area143m2 15.3x9.9m height5.57m: only two-story-scale footprint near point. Rejected be640f6f 95m2 height3.40m one-story neighbour and distant named school/BLM/elementary footprints (wrong identity). NRHP point is UTM-rounded; reassignment by size/height convergence, flagged assumptive.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5 judge-fix (=candidate).
Gaps: Distance exceeds 25m assumptive band; match held for judge. Cross-gable split from photo."""
import math, sys
from pathlib import Path
REF="80001308"; NAME='Chivers, Thomas, House'; GERS="b7d5effa-f7e2-46e8-99c9-294169fd03af"
ANG=0; EAVE=6.1; TOTAL=8.6; W=13.6; D=9.6; CX=1.8; CY=0
WALL=[0.88, 0.8, 0.64, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="clapboard"
ANCHOR=(-114.23155733333333,44.507392)
FOOTPRINTS=[
 {'gersId': 'b7d5effa-f7e2-46e8-99c9-294169fd03af', 'version': 4, 'outline': [[-114.231607, 44.507346], [-114.231436, 44.507346], [-114.231436, 44.507436], [-114.231629, 44.507436], [-114.231629, 44.507394], [-114.231607, 44.507394], [-114.231607, 44.507346]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000094a12aa6d28e5cc0d2e0b6b6f04046407ec7f0d8cf8e5cc0d2e0b6b6f04046407ec7f0d8cf8e5cc01268b0a9f340464088f37002d38e5cc01268b0a9f340464088f37002d38e5cc0e3175e49f240464094a12aa6d28e5cc0e3175e49f240464094a12aa6d28e5cc0d2e0b6b6f0404640",-114.23155733333333,44.507392)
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
    s.walls(U0+3.6,U1,V0,V1,0,EAVE); s.roof_gable(U0+3.6,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(U0,U0+5.2,V0-0.4,V1+0.3,0,EAVE); s.roof_gable(U0,U0+5.2,V0-0.4,V1+0.3,EAVE,8.9,axis='v',over=0.35)
    s.walls(U0+4.6,U1,V1-0.2,V1+2.0,0,3.1); s.roof_hip(U0+4.6,U1,V1-0.2,V1+2.0,3.1,4.2,1.6,over=0.25)

def openings(s):
    win(s,((U0,V1+0.3),(U0+5.2,V1+0.3)),0.5,1.05,3.9,5.7,frame='roof')
    win(s,FN,0.72,1.05,0.15,2.6,'door',frame='roof'); win(s,FN,0.88,0.95,3.9,5.7,frame='roof')
    for t in (0.22,0.45,0.68): win(s,FW,t,0.9,0.95,2.7,frame='roof'); win(s,FW,t,0.9,3.9,5.7,frame='roof')
    win(s,FE,0.5,0.95,0.95,2.7,frame='roof'); win(s,FS,0.4,0.95,0.95,2.7,frame='roof'); win(s,FS,0.7,0.95,3.9,5.7,frame='roof')

def refinement(s):
    s.walls(U0+0.7,U0+4.5,V1+0.3,V1+1.25,0,2.95); s.roof_hip(U0+0.5,U0+4.7,V1+0.2,V1+1.45,2.95,3.75,1.1,over=0.18)
    win(s,((U0+0.7,V1+1.25),(U0+4.5,V1+1.25)),0.5,2.2,0.85,2.65,'shop',frame='roof')
    s.roof_hip(U0+4.4,U1-0.2,V1-0.1,V1+2.1,2.85,3.8,1.7,over=0.2)
    for u in (U0+4.9,U0+7.6,U1-0.7): s.box(u-0.10,u+0.10,V1+1.82,V1+2.02,0,2.88,mat='roof')
    _shape(s,FN,0.72,'accent',[(0.30*math.cos(a),1.95+0.42*math.sin(a)) for a in [i*math.pi/8 for i in range(16)]],0.12)
    band(s,U0,U0+5.2,V0-0.4,V1+0.3,5.85,6.12,'roof',0.09); band(s,U0,U1,V0,V1,0.0,0.5,'roof',0.07)

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.1m/total 8.6m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
