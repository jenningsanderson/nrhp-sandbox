#!/usr/bin/env python3
"""US Post Office--Blackfoot Main (89000128), 165 W. Pacific, Blackfoot, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (SHPO PDF where NPS pdfhost placeholder). Blackfoot Main Post Office 1936-39: two-story Art Deco, central five-bay salient with paired/single flat pilasters, fluted V-channel brick, stylized-foliage capitals, zigzag belt course, carved eagle stone panel over central double doors (lettering/eagle not modelled), granite steps with lantern buttresses, hinged metal sash + transoms, copper spandrels, stepped corner wings, identical east/west sides with three-bay salients, one-story rear addition set back ~10ft in buff brick/concrete with loading bays. Photo: monumental brick block, vertical window strips, stepped wings, rear addition left.
MATCH: Top candidate score 55.5, dist 0.8m, name 'US Post Office', area 859.0m2. Rejected library/neighbours.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 50.3deg, model 37.3x23.2m centre offset (-0.0,-0.0) from anchor; front facade is -v side.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89000128"; NAME='US Post Office--Blackfoot Main'; GERS="86abf1e9-9b7c-4b2a-9f92-6acc3589a214"
ANG=50.3; EAVE=8.8; TOTAL=9.5; W=37.26; D=23.17; CU=-0.00; CV=-0.00
WALL=[0.54, 0.31, 0.21, 1]; ROOF=[0.38, 0.37, 0.36, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-112.345672775,43.190749325)
FOOTPRINTS=[
 {'gersId': '86abf1e9-9b7c-4b2a-9f92-6acc3589a214', 'version': 2, 'outline': [[-112.3454163, 43.190812], [-112.3456369, 43.1909448], [-112.3459292, 43.1906866], [-112.3457087, 43.1905539], [-112.3454163, 43.190812]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005700f84c1b165cc099d711876c9845409d723bea1e165cc0aeab13e170984540d02e3ab423165cc08964236b68984540551c621720165cc00850f811649845405700f84c1b165cc099d711876c984540",-112.345672775,43.190749325)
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
    # stepped wings lower than central block; rear one-story addition
    s.walls(CU-W2+4.6,CU+W2-4.6,CV-D2,CV+D2-3.4,0,EAVE)
    s.walls(CU-W2,CU-W2+4.6,CV-D2+1.3,CV+D2-3.4,0,7.3)
    s.walls(CU+W2-4.6,CU+W2,CV-D2+1.3,CV+D2-3.4,0,7.3)
    s.box(CU-W2+4.6,CU+W2-4.6,CV-D2+0.4,CV+D2-3.8,EAVE-0.25,EAVE+0.02,mat='roof')
    band(s,CU-W2+4.6,CU+W2-4.6,CV-D2,CV+D2-3.4,EAVE-0.02,EAVE+0.45,'wall')
    for u0,u1 in ((CU-W2,CU-W2+4.6),(CU+W2-4.6,CU+W2)):
        s.box(u0+0.3,u1-0.3,CV-D2+1.7,CV+D2-3.8,7.05,7.32,mat='roof')
        band(s,u0,u1,CV-D2+1.3,CV+D2-3.4,7.28,7.68,'wall')
    s.walls(CU-W2+2.2,CU+W2-2.2,CV+D2-3.4,CV+D2,0,4.6,mat='trim')
    s.box(CU-W2+2.2,CU+W2-2.2,CV+D2-3.4,CV+D2,4.45,4.8,mat='roof')
    # five-bay central salient protruding from front
    s.walls(CU-8.2,CU+8.2,CV-D2-0.95,CV-D2+0.3,0,EAVE+0.35)
    band(s,CU-8.2,CU+8.2,CV-D2-0.95,CV-D2+0.3,EAVE+0.3,EAVE+0.72,'wall')
    FS=((CU-8.2,CV-D2-0.95),(CU+8.2,CV-D2-0.95))
    for i in range(6):  # fluted pilasters between five bays
        u=CU-8.2+i*3.28
        s.box(u-0.50,u+0.50,CV-D2-1.42,CV-D2-0.82,0,EAVE+0.35,mat='wall')  # stage-6: fluted pilasters project
        for du in (-0.16,0.16): panel(s,FS,0.5+(u+du-CU)/16.4,0.07,0.6,EAVE-0.5,'roof',0.36)
        s.box(u-0.46,u+0.46,CV-D2-1.34,CV-D2-0.82,EAVE-0.85,EAVE-0.3,mat='trim')
    for i in range(5):
        t=0.1+0.2*i
        if i==2:
            win(s,FS,t,2.5,0.72,3.65,'door',mat='roof')
            panel(s,FS,t,3.7,4.15,6.25,'trim',0.09)  # stage-6: eagle panel at facade scale, carving not modelled
            win(s,FS,t,1.45,4.62,5.85,'disc',mat='wall',frame='trim')
            panel(s,FS,t-0.085,1.15,4.95,5.35,'wall',0.12); panel(s,FS,t+0.085,1.15,4.95,5.35,'wall',0.12)  # spread-wing panels, no diagonal/X
        else:
            panel(s,FS,t,2.15,0.95,8.10,'trim',0.045)  # stage-6: continuous vertical window strip surround
            win(s,FS,t,1.85,1.10,4.25,'plain'); win(s,FS,t,1.85,4.95,8.0,'plain')
            panel(s,FS,t,1.85,4.25,4.95,'roof',0.09)  # copper spandrel
    for i in range(16):  # zigzag belt course
        u=CU-7.7+i*1.03; hh=6.55 if i%2==0 else 6.85
        s.box(u-0.48,u+0.48,CV-D2-1.30,CV-D2-0.85,hh,hh+0.38,mat='trim')  # zigzag blocks legible
    for u in (CU-13.5,CU-11.2,CU+11.2,CU+13.5):
        seg=((u-1.1,CV-D2+1.3),(u+1.1,CV-D2+1.3)); win(s,seg,0.5,1.35,1.15,4.1,'plain'); win(s,seg,0.5,1.35,4.9,6.9,'plain')
    # stage-6: identical side salients project clear of side walls, strips seated on them
    s.walls(CU-W2-0.75,CU-W2+0.25,CV-4.6,CV+2.6,0,7.85)
    s.walls(CU+W2-0.25,CU+W2+0.75,CV-4.6,CV+2.6,0,7.85)
    for seg in (((CU-W2-0.75,CV+2.6),(CU-W2-0.75,CV-4.6)),((CU+W2+0.75,CV-4.6),(CU+W2+0.75,CV+2.6))):
        for t in (0.20,0.5,0.80):
            panel(s,seg,t,1.95,0.95,7.15,'trim',0.045)
            win(s,seg,t,1.65,1.10,4.15,'plain'); win(s,seg,t,1.65,4.85,7.05,'plain')
    for t in (0.25,0.45,0.65,0.85): win(s,Bk,t,2.7,0.35,3.55,'door',mat='roof')
    steps(s,FS,0.5,8.5,0.75,5)  # granite steps
    for u in (CU-4.6,CU+4.6):  # lantern buttresses
        s.box(u-0.48,u+0.48,CV-D2-2.5,CV-D2-1.6,0,1.7,mat='trim')
        s.cyl(u,CV-D2-2.05,0.24,1.7,2.45,mat='accent',seg=8)
    band(s,CU-W2,CU+W2,CV-D2,CV+D2-3.4,0,0.65,'trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.8m/total 9.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
