#!/usr/bin/env python3
"""Bernd, W. A., Building (83000282), 307--311 N. 1st. Ave., Sandpoint, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (SHPO PDF where NPS pdfhost placeholder). W.A. Bernd Building: two-story rectangular, 60ft First Ave frontage x 80ft depth, raised parapet/sidewalls concealing flat roof, coursed light red-orange brick facade/common red sides, second story row of eight evenly spaced round-arched double-hung sash, arch bricks fanning to raised line courses, common concrete sill with scroll ends, heavy metal cornice ~2ft below roofline with modillions/dentils/panelled frieze, centred nameplate (lettering not modelled). Photo from southeast: 2-story brick block, eight arched upper windows, shopfronts/awnings below, cornice. Modelled at documented scale; footprint outline is wider in one axis (party-wall merging).
MATCH: Top candidate score 37.5 (>=34), dist 2.5m, area 454.5m2 vs documented 446m2; NRHP point inside southern of two adjacent equal footprints. Northern twin bbf66064 (457.6m2, 8.7m) rejected as neighbouring similar building; Overture height 12.4m rejected vs two-story nomination/photo.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.4deg, model 18.3x24.4m centre offset (0.9,1.9) from anchor; front facade is -v side.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83000282"; NAME='Bernd, W. A., Building'; GERS="be7a2274-bb40-4a79-84a6-5e7167ba172d"
ANG=90.4; EAVE=8.1; TOTAL=8.8; W=18.3; D=24.4; CU=1.94; CV=-0.93
WALL=[0.62, 0.34, 0.22, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.548129200,48.275240340)
FOOTPRINTS=[
 {'gersId': 'be7a2274-bb40-4a79-84a6-5e7167ba172d', 'version': 1, 'outline': [[-116.5481786, 48.2751699], [-116.5479579, 48.2751709], [-116.5479596, 48.2753464], [-116.5482758, 48.275345], [-116.5482741, 48.2751695], [-116.5481786, 48.2751699]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000007ed7b15b15235dc0fbab6cc4382348406e0503be11235dc0cb27d0cc38234840df6124c511235dc02189038d3e2348400c8c61f316235dc0fe0e45813e2348409b2f40ec16235dc0a7ad11c1382348407ed7b15b15235dc0fbab6cc438234840",-116.548129200,48.275240340)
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
    # 60ft First Ave facade is the short end (-v); 80ft depth behind, in merged footprint
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2+0.45,CU+W2-0.45,CV-D2+0.45,CV+D2-0.45,EAVE-0.2,EAVE+0.02,mat='roof')
    band(s,CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.02,EAVE+0.45,'wall')  # raised parapet
    s.box(CU-W2-0.12,CU+W2+0.12,CV-D2-0.32,CV-D2+0.3,EAVE+0.42,EAVE+0.64,mat='trim')  # coping
    for i in range(8):  # stage-6: eight round-arched sash evenly across 60ft facade, full-size (merged inset)
        win(s,F,(i+0.5)/8,1.48,4.68,7.52,'arch')
    panel(s,F,0.5,W-0.7,4.36,4.66,'trim',0.09)  # common concrete sill course
    band(s,CU-W2,CU+W2,CV-D2,CV+D2,7.56,8.10,'trim',off=0.15)  # stage-6: heavy modillioned cornice deep
    brackets(s,F,7.56,n=18)
    panel(s,F,0.5,3.8,8.10,8.58,'trim',0.11)  # centred nameplate, lettering not modelled
    for u in (CU-4.55,CU+4.55):  # two identical storefronts, recessed entries
        win(s,((u-3.6,CV-D2),(u+3.6,CV-D2)),0.5,6.2,0.22,3.58,'shop')  # stage-6: storefronts full bay
        s.roof_shed_v(u-3.7,u+3.7,CV-D2-1.40,CV-D2+0.05,3.62,4.05,over=0.12)
    win(s,F,0.5,1.3,0.08,3.1,'door',mat='roof')
    panel(s,F,0.5,W-1.0,3.92,4.18,'trim',0.07)
    for t in (0.25,0.5,0.75): win(s,Bk,t,1.05,4.9,7.1,'arch'); win(s,Bk,t,1.05,1.3,3.2,'sash')
    # stage-6: party-wall sides left blank (merged footprint) so 60ft facade orientation reads
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.1m/total 8.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
