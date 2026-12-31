#!/usr/bin/env python3
"""Buster Meat Market (80004551), Main Ave., Challis, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-10). One-story stone Buster Meat Market, galvanized Mesker iron front dated 1897 with lion head/trefoils/garlands/egg-and-dart (ornament simplified, no lettering), rhyolitic foundation, coursed rusticated tuff front, random rhyolitic rubble sides, large tuff quoins, sheet-iron stamped rock-face wall, iron columns framing altered storefront doors, multi-pane windows over wood paneling, iron front off-white matching tuff. Photo from southeast: pedimented iron front, Board-and-Batten building right/east.
MATCH: Chosen b7225752 v2 score35.0 dist5.0m area161m2 bbox16.0x13.0m. Modelled stone market 9x12m in footprint; irregular merged edges demoted. Rejected 1a407953 small fragment and 05f0d6df Teacup merged block (Board-and-Batten claim, overscaled). Assumptive/score, Main Ave.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u east, v north (0deg); explicit dimensions below.
No procedural generator; hand-sculpted from nomination text/photos. Rounds: 1 massing, 2 openings, 3 refinement, 5 judge-fix (=candidate).
Gaps: Iron-front ornament simplified to cornice/pediment/columns; footprint irregular."""
import math, sys
from pathlib import Path
REF="80004551"; NAME='Buster Meat Market'; GERS="b7225752-cc81-402c-b145-ae9de9a5f644"
ANG=0; EAVE=4.4; TOTAL=5.9; W=7.6; D=10.5; CX=-0.5; CY=-1.25
WALL=[0.8, 0.72, 0.58, 1]; ROOF=[0.45, 0.42, 0.38, 1]; ACCENT=[0.10,0.14,0.18,1]; TEXTURE="ashlar"
ANCHOR=(-114.23719116666666,44.50535283333334)
FOOTPRINTS=[
 {'gersId': 'b7225752-cc81-402c-b145-ae9de9a5f644', 'version': 2, 'outline': [[-114.237278, 44.50529], [-114.237082, 44.505297], [-114.237091, 44.505408], [-114.237208, 44.505403], [-114.237205, 44.505361], [-114.237283, 44.505358], [-114.237278, 44.50529]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000dc8310902f8f5cc0787fbc57ad404640191efb592c8f5cc02ae27492ad40464043cbba7f2c8f5cc082919735b14046405f96766a2e8f5cc07026a60bb1404640a75ce15d2e8f5cc041d653abaf404640653909a52f8f5cc0d0622992af404640dc8310902f8f5cc0787fbc57ad404640",-114.23719116666666,44.50535283333334)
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
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.28)
    s.box(U0-0.18,U1+0.18,V0-0.38,V0+0.12,0,5.55,mat='trim')

def openings(s):
    FF=((U0,V0-0.38),(U1,V0-0.38)); win(s,FF,0.5,1.9,0.12,3.25,'door')
    for t in (0.18,0.82):
        win(s,FF,t,1.65,0.95,2.95,'shop'); panel(s,FF,t,1.65,3.02,3.42,'accent',0.11)
        panel(s,FF,t,1.65,0.12,0.85,'wall',0.10)
    for t in (0.3,0.62): win(s,FE,t,0.9,1.1,2.85); win(s,FW,t,0.9,1.1,2.85)
    win(s,FN,0.5,1.0,0.15,2.6,'door')

def refinement(s):
    s.box(CX-1.7,CX+1.7,V0-0.52,V0+0.05,5.55,6.25,mat='trim')
    pediment(s,((U0,V0-0.38),(U1,V0-0.38)),0.5,3.6,6.22,6.95,'trim',0.16)
    s.box(U0-0.3,U1+0.3,V0-0.56,V0+0.14,5.12,5.58,mat='trim')
    s.box(U0-0.26,U1+0.26,V0-0.52,V0+0.12,3.5,3.85,mat='trim')
    brackets(s,((U0,V0-0.5),(U1,V0-0.5)),5.12,n=9)
    for u in (U0+0.55,CX-1.25,CX+1.25,U1-0.55): s.cyl(u,V0-0.5,0.13,0,3.55,mat='trim')
    for u in (U0+0.28,U1-0.28):
        for h in (0.3,1.6,2.9,4.2): s.box(u-0.36,u+0.36,V0-0.46,V0+0.1,h,h+0.8,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(CX,CY)); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 5.9m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3))
if __name__=="__main__":
    main()
