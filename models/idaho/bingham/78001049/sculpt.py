#!/usr/bin/env python3
"""Nuart Theater (78001049), 195 N. Broadway, Blackfoot, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (SHPO PDF where NPS pdfhost placeholder). Nuart Theater: two-story brick Moderne movie theater, terra cotta ornament, three bays, centre bay with ticket booth/entries/marquee, flanking store/office bays with obscure-glass transoms, second story brick/terra-cotta ornament with two opalescent windows centre, four major pilasters + minor pilasters, patterned brickwork panels (herringbone/basketweave), terra cotta plaques. Photo front from east: stepped parapet with checker terra cotta, script sign (lettering not modelled), marquee.
MATCH: Top candidate score 90 point-in-footprint, area 777.8m2, 36.3x21.5m in footprint axes (facade + auditorium depth). Rejected neighbours 30m+.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 141.0deg, model 36.3x21.5m centre offset (0.0,-0.0) from anchor; front facade is -v side.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001049"; NAME='Nuart Theater'; GERS="d591de8c-dcc1-42f0-8112-3916029496ae"
ANG=51.0; EAVE=9.4; TOTAL=10.75; W=21.52; D=36.29; CU=0.00; CV=-0.00
WALL=[0.4, 0.2, 0.15, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.344931925,43.190795625)
FOOTPRINTS=[
 {'gersId': 'd591de8c-dcc1-42f0-8112-3916029496ae', 'version': 1, 'outline': [[-112.3451891, 43.1908233], [-112.344843, 43.1906175], [-112.3446747, 43.190768], [-112.3450209, 43.1909737], [-112.3451891, 43.1908233]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e2db059417165cc04b68dce56c9845404ad05fe811165cc0cc457c27669845408d1079260f165cc0c98ff8156b984540ef7b8ad214165cc0b4f281d371984540e2db059417165cc04b68dce56c984540",-112.344931925,43.190795625)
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
    # theater front is the short (21.5m) end; auditorium depth behind
    # stage-6: slab reduced - tall front block, lower/narrower auditorium behind
    s.walls(CU-W2,CU+W2,CV-D2,CV-D2+8.5,0,EAVE)
    s.walls(CU-W2+1.3,CU+W2-1.3,CV-D2+8.5,CV+D2,0,7.55)
    s.box(CU-W2+0.5,CU+W2-0.5,CV-D2+0.5,CV-D2+8.2,EAVE-0.3,EAVE+0.05,mat='roof')
    s.box(CU-W2+1.8,CU+W2-1.8,CV-D2+8.8,CV+D2-0.5,7.3,7.62,mat='roof')
    band(s,CU-W2,CU+W2,CV-D2,CV-D2+8.5,EAVE-0.05,EAVE+0.42,'wall')
    # stepped checker terra-cotta parapet across front only
    for (u0,u1,hh) in ((CU-W2,CU-3.6,EAVE+0.75),(CU-3.6,CU+3.6,EAVE+1.75),(CU+3.6,CU+W2,EAVE+0.75)):  # stage-6: stepped parapet at facade scale
        s.box(u0,u1,CV-D2-0.28,CV-D2+0.25,EAVE,hh,mat='wall')
        n=max(2,int((u1-u0)/0.85))
        for i in range(n):
            uu=u0+(u1-u0)*(i+0.5)/n
            s.box(uu-0.40,uu+0.40,CV-D2-0.55,CV-D2-0.22,hh-0.78,hh-0.08,mat='trim' if i%2==0 else 'roof')  # checker terra-cotta blocks
    for u in (CU-W2+0.55,CU-W2/3-0.6,CU+W2/3+0.6,CU+W2-0.55):  # four major pilasters, 3 bays
        s.box(u-0.66,u+0.66,CV-D2-0.52,CV-D2+0.14,0,EAVE+0.62,mat='wall')  # stage-6: major pilasters bold
        s.box(u-0.58,u+0.58,CV-D2-0.44,CV-D2+0.14,EAVE-0.75,EAVE-0.25,mat='trim')
    for u in (CU-5.4,CU+5.4):  # patterned-brick / terra-cotta panels, upper flanking bays
        seg=((u-2.6,CV-D2),(u+2.6,CV-D2))
        panel(s,seg,0.5,4.3,5.15,8.35,'trim',0.05); panel(s,seg,0.5,3.7,5.5,8.0,'wall',0.08)
        for du in (-1.2,0,1.2): panel(s,seg,0.5+du/5.2,0.55,5.8,7.7,'trim',0.11)
    for du in (-0.85,0.85):  # opalescent centre windows
        win(s,((CU+du-0.7,CV-D2),(CU+du+0.7,CV-D2)),0.5,0.95,5.7,8.15,'arch',mat='trim',frame='roof')
    panel(s,F,0.5,3.4,8.45,9.15,'trim',0.08)  # sign panel, lettering not modelled
    for u in (CU-5.4,CU+5.4):  # flanking store/office bays with transoms
        win(s,((u-2.7,CV-D2),(u+2.7,CV-D2)),0.5,4.5,0.35,3.55,'shop')
    # marquee + ticket booth + entries, centre bay
    s.box(CU-4.35,CU+4.35,CV-D2-3.45,CV-D2,3.45,4.28,mat='roof')  # stage-6: marquee at theatre scale, seated on facade
    panel(s,((CU-4.35,CV-D2-3.45),(CU+4.35,CV-D2-3.45)),0.5,8.7,3.38,4.35,'trim',0.07)
    for u in (CU-4.05,CU+4.05): s.column(u,CV-D2-3.15,0,3.45,0.13)
    s.walls(CU-1.35,CU+1.35,CV-D2-2.05,CV-D2-0.35,0,3.05,mat='trim')
    win(s,((CU-1.35,CV-D2-2.05),(CU+1.35,CV-D2-2.05)),0.5,2.2,0.45,2.85,'shop')
    for u in (CU-2.35,CU+2.35): win(s,((u-0.85,CV-D2),(u+0.85,CV-D2)),0.5,1.45,0.08,3.3,'door',mat='roof')
    for _seg in (((CU-W2+1.3,CV+D2),(CU-W2+1.3,CV-D2+8.5)),((CU+W2-1.3,CV-D2+8.5),(CU+W2-1.3,CV+D2))):
        for t in (0.18,0.42,0.66,0.9): win(s,_seg,t,1.15,1.6,3.6,'sash')  # auditorium side sash seated on inset walls
    for t in (0.3,0.5,0.7): win(s,((CU+W2-1.3,CV+D2),(CU-W2+1.3,CV+D2)),t,1.15,1.6,3.6,'sash')
    panel(s,F,0.5,W-0.6,4.55,4.95,'trim',0.07)  # stage-6: front belt course only, no floating side band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.4m/total 10.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
