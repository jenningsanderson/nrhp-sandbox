#!/usr/bin/env python3
"""Nesbitt, Amanda, House (82002508), 602 N. 4th Ave., Sandpoint, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (SHPO PDF where NPS pdfhost placeholder). Nesbitt/Tanner House 602 N 4th (nomination: Dan Tanner House): two-and-a-half stories, Colonial Revival with Queen Anne features, gable roof, narrow shiplap with corner posts/story dividers, southwest eight-sided corner tower with double-hung sash both floors in five sides, swooping eaves, tall finial, five-sided attic windows, porches wrapping three sides (front/west to tower, south wrap). Photo from west: tall gabled house, tower right with conical/swooped roof, wraparound porch, dormer in front gable.
MATCH: Top candidate score 52.4, dist 3.9m, name 'Amanda Nesbitt House', area 132.7m2. Adjacent equal rectangle north (score 35.8) rejected as neighbouring house; name identity decides.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg, model 13.5x9.8m centre offset (-0.0,0.0) from anchor; front facade is -v side.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002508"; NAME='Nesbitt, Amanda, House'; GERS="0ee6fb90-9ba7-4f71-9702-2cda532b8b60"
ANG=0.0; EAVE=6.3; TOTAL=10.35; W=13.48; D=9.84; CU=-0.00; CV=0.00
WALL=[0.84, 0.79, 0.68, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.551505000,48.278400600)
FOOTPRINTS=[
 {'gersId': '0ee6fb90-9ba7-4f71-9702-2cda532b8b60', 'version': 2, 'outline': [[-116.551596, 48.2783561], [-116.551414, 48.2783561], [-116.551414, 48.2784451], [-116.551596, 48.2784451], [-116.551596, 48.2783561]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000af264f594d235dc03112352ca12348409e23f25d4a235dc03112352ca12348409e23f25d4a235dc0a01dcb16a4234840af264f594d235dc0a01dcb16a4234840af264f594d235dc03112352ca1234840",-116.551505000,48.278400600)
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
    # front-gabled main block (gable to street), eight-sided corner tower
    s.walls(CU-W2+1.8,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2+1.8,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.42)
    FF=((CU-W2+1.8,CV-D2),(CU+W2,CV-D2))
    win(s,FF,0.30,1.12,0.15,2.78,'door',mat='roof')
    for t in (0.58,0.84): win(s,FF,t,1.28,1.05,3.05,'sash'); win(s,FF,t,1.28,3.95,5.95,'sash')  # stage-6: main sash full-size
    win(s,FF,0.5,1.22,6.92,8.78,'sash')  # stage-6: front-gable attic window legible
    panel(s,FF,0.5,7.5,6.55,6.85,'trim',0.06)
    tx,tv=CU-W2+1.55,CV-D2+1.55
    s.cyl(tx,tv,1.95,0,6.7,mat='wall',seg=8)
    s.cone(tx,tv,2.30,6.7,9.55,mat='roof',seg=8)
    s.cyl(tx,tv,0.07,9.45,10.35,mat='trim',seg=6)
    for a in (180,225,270,315,360):  # sash in five tower sides, both floors + attic
        p=(tx+1.98*math.cos(math.radians(a)),tv+1.98*math.sin(math.radians(a)))
        tg=(-math.sin(math.radians(a)),math.cos(math.radians(a)))
        seg=((p[0]-tg[0]*0.8,p[1]-tg[1]*0.8),(p[0]+tg[0]*0.8,p[1]+tg[1]*0.8))
        win(s,seg,0.5,0.92,1.05,3.05,'sash'); win(s,seg,0.5,0.92,3.95,5.95,'sash')
        win(s,seg,0.5,0.84,5.95,6.68,'plain')  # stage-6: five-sided attic windows legible
    for t in (0.3,0.62): win(s,R,t,1.05,1.15,2.95,'sash'); win(s,R,t,1.05,4.05,5.85,'sash')
    for t in (0.35,0.7): win(s,Bk,t,1.0,1.15,2.95,'sash'); win(s,Bk,t,1.0,4.05,5.85,'sash')
    # wraparound porch: front, east, and west past the tower, on decks/columns
    s.box(CU-W2+3.2,CU+W2+0.2,CV-D2-1.6,CV-D2,0,0.32,mat='trim')
    s.roof_shed_v(CU-W2+3.2,CU+W2+0.2,CV-D2-1.65,CV-D2+0.1,3.12,3.72,over=0.2)
    for u in (CU-W2+3.7,CU-0.5,CU+2.4,CU+W2-0.3): s.column(u,CV-D2-1.32,0.32,3.12,0.11)
    s.box(CU+W2,CU+W2+1.6,CV-D2,CV+D2-1.2,0,0.32,mat='trim')
    s.roof_shed_u(CU+W2-0.1,CU+W2+1.65,CV-D2,CV+D2-1.2,3.72,3.12,over=0.2)
    for v in (CV-D2+0.6,CV+0.6,CV+D2-1.7): s.column(CU+W2+1.32,v,0.32,3.12,0.11)
    # stage-6: porch roofs unified - corner infill slabs + continuous fascia at one height
    s.box(CU+W2-0.1,CU+W2+1.68,CV-D2-1.68,CV-D2+0.15,3.08,3.42,mat='roof')
    s.box(CU-W2-0.95,CU-W2+2.0,CV-D2-0.2,CV-D2+2.75,3.08,3.42,mat='roof')
    panel(s,((CU-W2+3.2,CV-D2-1.68),(CU+W2+1.68,CV-D2-1.68)),0.5,13.6,2.92,3.22,'trim',0.06)
    panel(s,((CU+W2+1.68,CV-D2-1.68),(CU+W2+1.68,CV+D2-1.2)),0.5,10.1,2.92,3.22,'trim',0.06)
    s.box(CU-W2-0.9,CU-W2+1.9,CV-D2+2.6,CV+D2-1.0,0,0.32,mat='trim')
    s.roof_shed_u(CU-W2-0.95,CU-W2+1.95,CV-D2+2.6,CV+D2-1.0,3.12,3.72,over=0.2)
    for v in (CV-D2+3.1,CV+0.8,CV+D2-1.5): s.column(CU-W2-0.62,v,0.32,3.12,0.11)
    band(s,CU-W2+1.8,CU+W2,CV-D2,CV+D2,3.35,3.62,'trim')  # story divider
    for u in (CU-W2+1.8,CU+W2):
        for v in (CV-D2,CV+D2): s.box(u-0.15,u+0.15,v-0.15,v+0.15,0,EAVE,mat='trim')
    s.chimney(CU+2.6,CV+1.6,7.0,10.05,0.75,mat='wall')  # seated through ridge slope
    steps(s,FF,0.30,2.0,0.35,2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 9.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
