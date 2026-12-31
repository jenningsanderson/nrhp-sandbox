#!/usr/bin/env python3
"""Coughanour Apartment Block (78001092), 700--718 1st Ave., N., Payette, Idaho.
Evidence read/viewed: NPS Section 7 + Photo (front/side from northwest) viewed. Three-story brick commercial apartment block, brick pilasters/cornice, pressed-tin ornament, leaded-glass transoms, segmental arches first story, 1902 two-story north section + 1905 west addition with corner entry, later section; eight offices/barroom first story.
MATCH: Chosen 15a44418 v1 score90 point-in 1362m2 L footprint; north block 44.4x18.7m three stories + south-east wing demoted. Rejected larger merged neighbours south/east.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east; explicit dimensions in build functions below.
No procedural generator; hand-sculpted from nomination text/photos."""
import math, sys
from pathlib import Path
REF="78001092"; NAME='Coughanour Apartment Block'; GERS="15a44418-3a2d-4dd3-a510-ad6a84a760a4"
ANG=0; EAVE=11.2; TOTAL=14.3; W=44.4; D=18.7; CX=-4.8; CY=9.05  # stage-6 TOTAL=pediment apex
WALL=[0.72, 0.62, 0.52, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.9354436,44.075631066666666)
FOOTPRINTS=[
 {'gersId': '15a44418-3a2d-4dd3-a510-ad6a84a760a4', 'version': 1, 'outline': [[-116.9352256, 44.0757944], [-116.9357793, 44.0757971], [-116.9357809, 44.0756286], [-116.9356877, 44.0756281], [-116.9356884, 44.0755497], [-116.9355341, 44.0755489], [-116.9355347, 44.0754754], [-116.9352263, 44.0754739], [-116.9352249, 44.075624], [-116.9352079, 44.075624], [-116.935207, 44.0757143], [-116.9352264, 44.0757144], [-116.9352256, 44.0757944]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000729879bcda3b5dc0279c82a1b30946408571dccee33b5dc0dad028b8b30946402c6e92d5e33b5dc036d2ad32ae0946403fb1a94ee23b5dc04e147c2eae094640c84f9951e23b5dc07f5cd19cab094640bdf26acadf3b5dc0d85f1b96ab0946407c31efccdf3b5dc086538b2da9094640fb3669bfda3b5dc0cd19f620a9094640e9f989b9da3b5dc07765170cae0946407e5d3c72da3b5dc07765170cae09464061ff756eda3b5dc0762b9501b1094640c696d4bfda3b5dc00beb6b02b1094640729879bcda3b5dc0279c82a1b3094640",-116.9354436,44.075631066666666)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
FS=((-W2+CX,-D2+CY),(W2+CX,-D2+CY)); FN=((W2+CX,D2+CY),(-W2+CX,D2+CY))
FE=((W2+CX,-D2+CY),(W2+CX,D2+CY)); FW=((-W2+CX,D2+CY),(-W2+CX,-D2+CY))

# Stage-5 plain openings: single-quad dark glazing (accent), simple trim frame,
# meeting rail/mullions only where documented. Outward normal from segment
# order (FS L->R, FN R->L, FE bottom->top, FW top->bottom), i.e. model centre,
# never merged-footprint centroid; install() resets Builder.c likewise.
# Replaces UVSculptor.win centroid-fan X/star triangulation.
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
def tri_panel(s,seg,t,w,h0,h1,mat='trim',off=0.10):
    _shape(s,seg,t,mat,[(-w/2,h0),(w/2,h0),(0,h1)],off)
def pediment(s,seg,t,w,h0,h1,mat='trim',off=0.12):
    tri_panel(s,seg,t,w,h0,h1,mat,off)
    for sgn in (-1,1):
        _shape(s,seg,t,mat,[(sgn*w/2,h0),(0,h1),(0,h1-0.22),(sgn*w/2,h0-0.22)],off+0.03)
    panel(s,seg,t,w+0.3,h0-0.28,h0,mat,off)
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
def rail(s,seg,h0,h1,n=9,mat='trim'):
    a,b=seg; L=math.hypot(b[0]-a[0],b[1]-a[1])
    _quad(s,seg,0.5,mat,-L/2,L/2,h1-0.09,h1,0.06)
    _quad(s,seg,0.5,mat,-L/2,L/2,h0,h0+0.09,0.06)
    for i in range(n):
        t=(i+0.5)/n; _quad(s,seg,t,mat,-0.035,0.035,h0,h1,0.06)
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
def frustum(s,u0,u1,v0,v1,h0,h1,inset,mat='roof',over=0.0):
    a=[(u0-over,v0-over),(u1+over,v0-over),(u1+over,v1+over),(u0-over,v1+over)]
    b=[(u0+inset,v0+inset),(u1-inset,v0+inset),(u1-inset,v1-inset),(u0+inset,v1-inset)]
    for k in range(4):
        p=[a[k],a[(k+1)%4],b[(k+1)%4],b[k]]; hs=[h0,h0,h1,h1]
        pts=[]
        for (u,v),h in zip(p,hs):
            x,y=T(u,v); pts.append([x,h,-y])
        s.B.g.quad(mat,*pts,u=3,v=2)
    return b
def dome(s,u,v,r,h0,h1,mat='roof',seg=20):
    rings=7
    for i in range(rings):
        a0=math.pi/2*i/rings; a1=math.pi/2*(i+1)/rings
        r0,r1=r*math.cos(a0),r*math.cos(a1)
        z0,z1=h0+(h1-h0)*math.sin(a0),h0+(h1-h0)*math.sin(a1)
        for k in range(seg):
            t0,t1=2*math.pi*k/seg,2*math.pi*(k+1)/seg
            pts=[]
            for rr,tt,zz in ((r0,t0,z0),(r0,t1,z0),(r1,t1,z1),(r1,t0,z1)):
                x,y=T(u+rr*math.cos(tt),v+rr*math.sin(tt)); pts.append([x,zz,-y])
            s.B.g.quad(mat,*pts,u=1,v=1)
def install(s): s.B.c=tuple(T(CX,CY))


def massing(s):
    u0,u1=CX-W2,CX+W2; v0,v1=CY-D2,CY+D2; xm=-2.0  # 3-story east corner block, 2-story west wing (stepped)
    s.walls(xm,u1,v0,v1,0,EAVE); s.walls(u0,xm,v0,v1,0,7.8)
    band(s,xm,u1,v0,v1,EAVE,12.4,'wall',0.10); band(s,u0,xm,v0,v1,7.8,8.45,'wall',0.10)
    s.box(xm+0.9,u1-0.9,v0+0.9,v1-0.9,EAVE+0.25,EAVE+0.55,mat='roof')
    s.box(u0+0.9,xm-0.9,v0+0.9,v1-0.9,7.95,8.25,mat='roof')
    s.prism([(u1-3.6,v1),(u1-1.0,v1+1.35),(u1+1.35,v1-1.0),(u1,v1-3.6),(u1-3.6,v1-3.6)],0,EAVE,mat='wall',cap='roof')  # stage-6: chamfer bay proud of corner (was buried in rectangle)
    s.walls(-7.3,17.4,-17.4,v0,0,7.4)  # demoted south section
    band(s,-7.3,17.4,-17.4,v0,7.4,7.95,'wall',0.08)
    s.box(-6.5,16.6,-16.6,v0-0.7,7.5,7.8,mat='roof')
def openings(s):
    fn_e=((u1:=CX+W2,CY+D2),( -2.0,CY+D2)); fn_w=((-2.0,CY+D2),(CX-W2,CY+D2))
    for t in (0.28,0.48,0.68,0.88):  # clear of protruding chamfer bay
        win(s,fn_e,t,1.85,0.2,3.45,'arch'); win(s,fn_e,t,1.4,4.35,7.35); win(s,fn_e,t,1.4,8.0,10.8)
    for i in range(5):
        t=0.11+i*0.195
        win(s,fn_w,t,1.8,0.2,3.45,'arch'); win(s,fn_w,t,1.35,4.35,7.35)
    cham=((CX+W2+1.35,CY+D2-1.0),(CX+W2-1.0,CY+D2+1.35))  # proud chamfer face, NE outward
    win(s,cham,0.5,1.6,0.1,3.45,'door')
    for t in (0.3,0.7):
        win(s,cham,t,1.05,4.35,7.35,'arch'); win(s,cham,t,1.05,8.0,10.8,'arch')
    for t in (0.14,0.36,0.58,0.73):
        win(s,FE,t,1.7,0.2,3.45,'arch'); win(s,FE,t,1.3,4.35,7.35); win(s,FE,t,1.3,8.0,10.8)
    for t in (0.25,0.55,0.85):
        win(s,((17.4,-17.4),(17.4,CY-D2)),t,1.6,0.2,3.35,'arch')
        win(s,((17.4,-17.4),(17.4,CY-D2)),t,1.25,4.35,7.15)
    # stage-6 rear articulation: south/west faces were blank slabs
    rear=((CX-W2,CY-D2),(-7.3,CY-D2))
    for t in (0.15,0.38,0.62,0.85):
        win(s,rear,t,1.7,0.2,3.4,'arch'); win(s,rear,t,1.35,4.35,7.3)
    west=((CX-W2,CY+D2),(CX-W2,CY-D2))
    for t in (0.25,0.55,0.85):
        win(s,west,t,1.7,0.2,3.4,'arch'); win(s,west,t,1.35,4.35,7.3)
    south=((-7.3,-17.4),(17.4,-17.4))
    for t in (0.12,0.32,0.52,0.72,0.9):
        win(s,south,t,1.7,0.2,3.35,'arch'); win(s,south,t,1.3,4.35,7.15)
    swest=((-7.3,CY-D2),(-7.3,-17.4))
    for t in (0.3,0.7):
        win(s,swest,t,1.6,0.2,3.35,'arch'); win(s,swest,t,1.25,4.35,7.15)
def refinement(s):
    band(s,-2.0,CX+W2,CY-D2,CY+D2,10.8,11.2,'trim',0.17); band(s,CX-W2,-2.0,CY-D2,CY+D2,7.45,7.8,'trim',0.15)
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,3.6,3.95,'trim',0.11)
    for i in range(10):
        u=CX-W2+1.4+i*4.55
        if u<CX+W2-1: s.box(u-0.27,u+0.27,CY+D2-0.02,CY+D2+0.18,3.95,10.8 if u>-2 else 7.45,mat='trim')
    cham=((CX+W2+1.35,CY+D2-1.0),(CX+W2-1.0,CY+D2+1.35))
    u1,v1=CX+W2,CY+D2
    s.prism([(u1-3.6,v1),(u1-1.0,v1+1.35),(u1+1.35,v1-1.0),(u1,v1-3.6),(u1-3.6,v1-3.6)],12.4,12.8,mat='wall',cap='roof')  # pedimented corner block, seated
    pediment(s,cham,0.5,5.2,12.8,TOTAL,'wall',0.18)  # stage-6: large chamfer pediment
    tri_panel(s,cham,0.5,3.8,12.98,TOTAL-0.3,'trim',0.24)
    win(s,cham,0.5,0.66,13.05,13.68,'disc',frame='roof')
    s.cone(u1+0.18,v1+0.18,0.3,TOTAL-0.05,TOTAL+0.55,mat='trim',seg=4)  # apex finial
    for u in (-4.0,2.0,8.0,14.0): s.box(u-0.26,u+0.26,-17.62,-17.38,3.6,7.4,mat='trim')  # rear pilasters
    panel(s,((-7.3,-17.4),(17.4,-17.4)),0.5,24.0,3.6,3.95,'trim',0.10)
def build():
    s=UVSculptor(PTS,T,_th); install(s); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Three stories eave 11.2m/parapet 12.4m from photo proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
