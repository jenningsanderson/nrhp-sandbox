#!/usr/bin/env python3
"""Sandpoint Federal Building (01000836), 419 N. Second Ave., Sandpoint, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (SHPO PDF where NPS pdfhost placeholder). 1928 Sandpoint Federal Building: two stories on raised basement, 54x77ft rectangle + one-story west wing 19x27ft and rear sorting room, Spanish Colonial/Italian Renaissance Revival, red-brown brick English bond, terra cotta ornament, arcaded windows, iron balconies, flat roof with red-tile parapet, two full-height pavilions flanking recessed one-story lobby east facade, soldier course with diamond tiles, stucco basement with paired six-pane windows. Photo: brick federal block, arched lobby windows, pavilions, tile parapet, raised entry stairs.
MATCH: Top candidate score 60.1, dist 4.9m, exact name 'Sandpoint Federal Building', area 440.1m2 (main block; wing/rear partly outside outline). Rejected large neighbour east.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.8deg, model 23.8x22.2m centre offset (0.6,-2.9) from anchor; front facade is -v side.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01000836"; NAME='Sandpoint Federal Building'; GERS="fb0da7af-47bb-4d6a-ae7d-27c4bdaf6341"
ANG=89.8; EAVE=8.3; TOTAL=9.1; W=16.5; D=23.5; CU=0.3; CV=-0.5
WALL=[0.52, 0.26, 0.18, 1]; ROOF=[0.56, 0.27, 0.17, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.549178500,48.276918275)
FOOTPRINTS=[
 {'gersId': 'fb0da7af-47bb-4d6a-ae7d-27c4bdaf6341', 'version': 2, 'outline': [[-116.548991, 48.2768159], [-116.54899, 48.2770309], [-116.5492168, 48.2770314], [-116.5492172, 48.2769476], [-116.5492894, 48.2769477], [-116.5492896, 48.2768782], [-116.5492169, 48.2768781], [-116.5492171, 48.2768164], [-116.548991, 48.2768159]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000018b325ab22235dc0a4c112b46e23484030f5f3a622235dc0a0bd9fbf752348407b9a385e26235dc0887bd1c375234840a519e65f26235dc0545ada04732348408742ba8e27235dc0e919b105732348401b02918f27235dc0d8fcaebe7023484046faa35e26235dc0433dd8bd70234840dbb97a5f26235dc08c7f44b86e23484018b325ab22235dc0a4c112b46e234840",-116.549178500,48.276918275)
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
    # 54x77ft block, east front (-v): twin pavilions, recessed arcaded lobby
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,0,1.4,mat='trim')  # raised stucco basement
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,1.4,EAVE)
    s.box(CU-W2+0.55,CU+W2-0.55,CV-D2+0.55,CV+D2-0.55,EAVE-0.25,EAVE+0.02,mat='roof')
    band(s,CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.02,EAVE+0.42,'wall')
    band(s,CU-W2-0.12,CU+W2+0.12,CV-D2-0.12,CV+D2+0.12,EAVE+0.38,EAVE+0.72,'roof')  # red-tile parapet cap
    for u0,u1 in ((CU-W2,CU-W2+4.8),(CU+W2-4.8,CU+W2)):  # stage-6: twin pavilions wider
        s.walls(u0,u1,CV-D2-1.65,CV-D2+0.3,1.4,EAVE)  # pavilions project clear of lobby
        band(s,u0,u1,CV-D2-1.65,CV-D2+0.3,EAVE-0.02,EAVE+0.42,'wall')
        seg=((u0,CV-D2-1.65),(u1,CV-D2-1.65))
        win(s,seg,0.5,1.85,1.75,4.60,'arch'); win(s,seg,0.5,1.70,5.45,7.90,'arch')
        win(s,seg,0.5,0.90,EAVE-0.12,EAVE+0.48,'disc',mat='trim',frame='roof')  # stage-6: diamond tile legible
        s.box((u0+u1)/2-1.35,(u0+u1)/2+1.35,CV-D2-2.55,CV-D2-1.60,5.28,5.48,mat='trim')  # stage-6: iron balcony deep, seated on pavilion face
        for du in (-1.2,-0.6,0,0.6,1.2): s.column((u0+u1)/2+du,CV-D2-2.45,5.48,6.35,0.05)
        s.box((u0+u1)/2-1.35,(u0+u1)/2+1.35,CV-D2-2.52,CV-D2-2.38,6.28,6.42,mat='roof')  # balcony rail
    # recessed one-story lobby, five arcaded windows, terrace above
    s.walls(CU-3.9,CU+3.9,CV-D2-0.35,CV-D2+0.3,1.4,4.95)
    s.box(CU-4.05,CU+4.05,CV-D2-0.5,CV-D2+0.45,4.95,5.18,mat='trim')
    for i in range(5):  # stage-6: recessed arcaded lobby, arches full-size between projecting piers
        win(s,((CU-3.9,CV-D2-0.35),(CU+3.9,CV-D2-0.35)),0.1+0.2*i,1.32,1.62,4.72,'arch')
    for i in range(6):
        _u=CU-3.9+7.8*i/5; s.box(_u-0.24,_u+0.24,CV-D2-0.85,CV-D2-0.30,1.4,4.95,mat='wall')
    for t in (0.28,0.5,0.72): win(s,F,t,1.50,5.50,7.95,'sash')  # second story behind terrace
    steps(s,((CU-3.9,CV-D2-0.35),(CU+3.9,CV-D2-0.35)),0.5,4.6,1.42,6)
    band(s,CU-W2,CU+W2,CV-D2,CV+D2,4.88,5.22,'trim')  # soldier course
    band(s,CU-W2,CU+W2,CV-D2,CV+D2,1.32,1.62,'trim')
    for t in (0.2,0.4,0.6,0.8):
        win(s,F,t,0.95,0.35,1.15,'sashv')
        win(s,L,t,1.15,1.9,4.4,'arch'); win(s,L,t,1.1,5.6,7.8,'sash')
        win(s,R,t,1.15,1.9,4.4,'arch'); win(s,R,t,1.1,5.6,7.8,'sash')
    for t in (0.3,0.55,0.8): win(s,Bk,t,1.1,1.9,4.4,'sash'); win(s,Bk,t,1.1,5.6,7.8,'sash')
    # one-story west/rear wing + sorting room
    s.walls(CU-3.2,CU+3.2,CV+D2,CV+D2+3.4,0.7,4.4)
    s.box(CU-3.2,CU+3.2,CV+D2,CV+D2+3.4,4.3,4.62,mat='roof')
    win(s,((CU-3.2,CV+D2+3.4),(CU+3.2,CV+D2+3.4))[::-1],0.5,2.4,0.75,3.4,'door',mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.3m/total 9.1m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
