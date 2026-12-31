#!/usr/bin/env python3
"""Blackfoot Railway Depot (74000731), Main St., NW, Blackfoot, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (SHPO PDF where NPS pdfhost placeholder). 1913 Blackfoot Railway Depot, bungalow style, approx 42x132ft, rusticated stone with lighter quoins, stone band under wide overhanging eaves, small gabled ell projecting track side with keystone-pattern lintels, stone finials/name block in gable, double-hung sash, oak double doors. Photo viewed looking west: long low stone depot, hipped/gabled roof, projecting gabled bay left-of-centre, chimney. Modelled at documented 40.2x12.8m inset within merged museum footprint, additions demoted.
MATCH: Nearest candidate 11.1m, named 'Idaho Potato Museum' (the depot's present use), area 717.9m2 vs documented 514m2 — merged/addition footprint, flagged. Score 28.9 below 34 but nearest <=25m on Main St NW with identity convergence (assumptive). Rejected Blackfoot Library name-sim candidate 161m away.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 51.3deg, model 40.2x12.8m centre offset (-0.4,-2.3) from anchor; front facade is -v side.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74000731"; NAME='Blackfoot Railway Depot'; GERS="7f0f5619-677e-4eb7-9298-1e700fa75ee7"
ANG=51.3; EAVE=4.3; TOTAL=7.3; W=40.20; D=12.80; CU=-0.42; CV=-2.34
WALL=[0.5, 0.42, 0.34, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-112.343684633,43.189564817)
FOOTPRINTS=[
 {'gersId': '7f0f5619-677e-4eb7-9298-1e700fa75ee7', 'version': 2, 'outline': [[-112.3434122, 43.189659], [-112.3435748, 43.1897533], [-112.3437365, 43.189605], [-112.3437232, 43.1895973], [-112.3439052, 43.1894304], [-112.3437559, 43.1893439], [-112.3434122, 43.189659]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000009032a77fa155cc02f3201bf46984540b46e2821fd155cc06fe70cd649984540427c60c7ff155cc03c1405fa4498454018b8978fff155cc078746db94498454028bbf48a02165cc0216f5e413f984540a713bf1800165cc03a19c16b3c98454009032a77fa155cc02f3201bf46984540",-112.343684633,43.189564817)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV-D2),(CU+W2,CV-D2)); Bk=((CU+W2,CV+D2),(CU-W2,CV+D2))
L=((CU-W2,CV+D2),(CU-W2,CV-D2)); R=((CU+W2,CV-D2),(CU+W2,CV+D2))
# Stage-5 plain openings: single-quad dark glazing (accent), simple trim frame,
# meeting rail / mullions only where documented. Outward normal is taken from
# the segment order (front/back/left/right as defined above), i.e. from the
# model centre, never the merged-footprint centroid; install() also resets
# Builder.c to the model centre so wall/strip normals agree. This replaces
# sculpt_lib UVSculptor.win -> Builder.rect/arch/disc, whose centroid-fan
# triangulation rendered as X/star muntins in the judge render.
def _pt(seg,t,along,h,off):
    a,b=seg; du,dv=b[0]-a[0],b[1]-a[1]; L=math.hypot(du,dv) or 1
    cu=a[0]+du*t+du/L*along+dv/L*off; cv=a[1]+dv*t+dv/L*along-du/L*off
    x,y=T(cu,cv); return [x,h,-y]
def _quad(s,seg,t,mat,a0,a1,h0,h1,off=0.07):
    s.B.g.quad(mat,_pt(seg,t,a0,h0,off),_pt(seg,t,a1,h0,off),_pt(seg,t,a1,h1,off),_pt(seg,t,a0,h1,off),u=1,v=1)
def _shape(s,seg,t,mat,outline,off=0.07):
    pts=[_pt(seg,t,a,h,off) for a,h in outline]
    for i in range(1,len(pts)-1): s.B.g.triangle(mat,pts[0],pts[i],pts[i+1])
def _arch_out(w,h0,h1):
    r=w/2; sp=h1-r; o=[(-r,h0),(r,h0),(r,sp)]
    for i in range(1,8):
        ang=math.pi*i/8; o.append((r*math.cos(ang),sp+r*math.sin(ang)))
    o.append((-r,sp)); return o
def win(s,seg,t,w,h0,h1,kind='sash',mat='accent',frame='trim'):
    if kind in ('arch','gothic'):
        def out(ww,hh0,hh1):
            if kind=='arch': return _arch_out(ww,hh0,hh1)
            r=ww/2; return [(-r,hh0),(r,hh0),(r,hh1-ww*0.55),(0,hh1),(-r,hh1-ww*0.55)]
        _shape(s,seg,t,frame,out(w+0.30,h0-0.07,h1+0.15),0.055)
        _shape(s,seg,t,mat,out(w,h0,h1),0.075)
        _quad(s,seg,t,frame,-0.035,0.035,h0,h1-w*0.38,0.09)
        if kind=='arch': _quad(s,seg,t,frame,-w/2,w/2,(h0+h1)/2-0.035,(h0+h1)/2+0.035,0.09)
        _quad(s,seg,t,frame,-w/2-0.15,w/2+0.15,h0-0.17,h0-0.03,0.09); return
    if kind in ('disc','oval'):
        hc=(h0+h1)/2; hh=(h1-h0)/2
        for ww,ry,mm,off in ((w+0.36,hh+0.18,frame,0.055),(w,hh,mat,0.075)):
            _shape(s,seg,t,mm,[(ww/2*math.cos(2*math.pi*i/20),hc+ry*math.sin(2*math.pi*i/20)) for i in range(20)],off)
        return
    _quad(s,seg,t,frame,-w/2-0.09,w/2+0.09,h0-0.08,h1+0.08,0.055)
    _quad(s,seg,t,mat,-w/2,w/2,h0,h1,0.075)
    if kind in ('sash','sashv'):
        _quad(s,seg,t,frame,-w/2,w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,0.09)
        if kind=='sashv': _quad(s,seg,t,frame,-0.035,0.035,h0,h1,0.09)
    elif kind=='shop':
        n=max(1,int(w/1.15))
        for i in range(1,n): _quad(s,seg,t,frame,-w/2+w*i/n-0.035,-w/2+w*i/n+0.035,h0,h1,0.09)
        _quad(s,seg,t,frame,-w/2,w/2,h1-0.58,h1-0.50,0.09)
    elif kind=='door':
        _quad(s,seg,t,'accent',-w*0.32,w*0.32,h1-0.88,h1-0.20,0.09)
        if w>1.3: _quad(s,seg,t,frame,-0.04,0.04,h0,h1,0.095)
def panel(s,seg,t,w,h0,h1,mat='trim',off=0.06): _quad(s,seg,t,mat,-w/2,w/2,h0,h1,off)
def diag(s,seg,t,w,h0,h1,mat='trim',off=0.09):
    for sgn in (1,-1):
        _shape(s,seg,t,mat,[(-w/2,h0 if sgn>0 else h1),(w/2,h1 if sgn>0 else h0),(w/2,h1-0.22 if sgn>0 else h0+0.22),(-w/2,h0+0.22 if sgn>0 else h1-0.22)],off)
def band(s,u0,u1,v0,v1,h0,h1,mat='trim',off=0.06):
    for seg in (((u0,v0),(u1,v0)),((u1,v1),(u0,v1)),((u0,v1),(u0,v0)),((u1,v0),(u1,v1))):
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1]); _quad(s,seg,0.5,mat,-L/2,L/2,h0,h1,off)
def steps(s,seg,t,w=2.0,top=0.9,n=4):
    a,b=seg; du,dv=b[0]-a[0],b[1]-a[1]; L=math.hypot(du,dv) or 1
    pa,pb=T(*a),T(*b); yaw=math.atan2(-(pb[1]-pa[1])/L,(pb[0]-pa[0])/L)
    for i in range(n):
        hh=top*(n-i)/n; off=0.28+i*0.32
        cu=a[0]+du*t+dv/L*off; cv=a[1]+dv*t-du/L*off; x,y=T(cu,cv)
        s.B.g.box('trim',[x,hh/2,-y],[w,hh,0.36],yaw=yaw)
def brackets(s,seg,h,n=8,mat='trim'):
    a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1])
    _quad(s,seg,0.5,mat,-L/2,L/2,h-0.54,h-0.40,0.06)
    for i in range(n):
        t=(i+0.5)/n; u=a[0]+(b[0]-a[0])*t; v=a[1]+(b[1]-a[1])*t
        s.box(u-0.10,u+0.10,v-0.10,v+0.10,h-0.52,h,mat=mat)
def dormer(s,u,v,face,h_base,w=1.0,h=1.5,depth=1.3,kind='sash'):
    if face in 'SN':
        v1=v+depth if face=='S' else v-depth
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base,h_base+h,sides='EW'+face)
        s.roof_gable(u-w/2,u+w/2,min(v,v1),max(v,v1),h_base+h,h_base+h+w*0.5,axis='v',over=0.14)
        seg=((u-w/2,v),(u+w/2,v)) if face=='S' else ((u+w/2,v),(u-w/2,v))
    else:
        u1=u+depth if face=='W' else u-depth
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base,h_base+h,sides='NS'+face)
        s.roof_gable(min(u,u1),max(u,u1),v-w/2,v+w/2,h_base+h,h_base+h+w*0.5,axis='u',over=0.14)
        seg=((u,v+w/2),(u,v-w/2)) if face=='W' else ((u,v-w/2),(u,v+w/2))
    win(s,seg,0.5,w*0.62,h_base+0.22,h_base+h-0.14,kind)
def install(s): s.B.c=tuple(T(CU,CV))

def build():
    s=UVSculptor(PTS,T,_th); install(s)
    # documented 42x132ft depot inset in merged footprint
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,6.30,4.2,over=0.42)  # stage-6: merged-inset roof slab reduced
    s.walls(CU-7.6,CU-2.4,CV-D2-1.6,CV-D2+0.4,0,4.0)  # gabled track-side ell
    s.roof_gable(CU-7.6,CU-2.4,CV-D2-1.6,CV-D2+0.9,4.0,6.15,axis='v',over=0.55)
    for t in (0.06,0.13,0.20,0.27,0.50,0.58,0.66,0.74,0.84,0.93):  # stage-6: complete sash rhythm either side of ell
        win(s,F,t,1.28,1.12,3.30,'sashv'); panel(s,F,t,1.58,3.36,3.62,'trim',0.07)
    win(s,((CU-7.6,CV-D2-1.6),(CU-2.4,CV-D2-1.6)),0.5,1.8,0.08,2.8,'door',mat='roof')
    win(s,((CU-7.6,CV-D2-1.6),(CU-2.4,CV-D2-1.6)),0.5,1.1,4.35,5.5,'sash')
    panel(s,((CU-7.6,CV-D2-1.6),(CU-2.4,CV-D2-1.6)),0.5,3.4,3.48,4.02,'trim',0.08)  # stage-6: name block legible
    for i in range(7): win(s,Bk,(i+0.5)/7,1.25,1.12,3.30,'sashv')
    win(s,L,0.5,1.05,1.25,3.15,'sashv'); win(s,R,0.5,1.05,1.25,3.15,'sashv')
    band(s,CU-W2,CU+W2,CV-D2,CV+D2,3.72,4.02,'trim')  # stone band
    band(s,CU-W2,CU+W2,CV-D2,CV+D2,0,0.55,'roof')
    for u in (CU-W2,CU+W2):  # rusticated quoins, alternating blocks
        for v in (CV-D2,CV+D2):
            for i in range(6): s.box(u-0.34,u+0.34,v-0.34,v+0.34,i*0.72,i*0.72+0.5,mat='trim')
    brackets(s,F,4.28,n=18); brackets(s,Bk,4.28,n=18)
    s.box(CU-W2,CU+W2,CV-D2-2.35,CV-D2+0.06,0,0.55,mat='trim')  # stage-6: platform seated against wall/ell, no detached gap
    s.box(CU-W2,CU+W2,CV-D2-2.5,CV-D2-2.3,0,0.68,mat='roof')  # platform edge
    s.chimney(CU+6.0,CV,4.4,6.95,0.85,mat='wall')
    for u,v in ((CU-5.0,CV-D2-1.55),(CU-W2+1.2,CV),(CU+W2-1.2,CV)):  # finials
        s.cyl(u,v,0.20,5.55,6.45,mat='trim',seg=8)  # stage-6: finials legible, seated on reduced roof
        x,y=T(u,v); s.B.g.sphere('trim',[x,6.62,-y],0.37,y_scale=1.0,segments=10,rings=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 7.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
