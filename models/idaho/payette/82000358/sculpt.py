#!/usr/bin/env python3
"""Jacobsen, N. A., Building (82000358), N. 8th St. and 1st Ave., Payette, Idaho.
Evidence read/viewed: NPS Section 7 + Photo (from west-northwest) viewed. Two-story brick, 30ft frontage N 8th, 79ft on 1st Ave, store first story offices second, pilasters through corbel table above parapet divide bays: two bays 8th single large segmented-lower-sash windows, five bays 1st Ave paired windows, corner turret band tall narrow sash + attic square sashes, crenellated turret cap removed, stone plaque (lettering not modelled).
MATCH: Chosen e3936eef v2 score36.8 dist3.2m L footprint matching corner turret + west/north wings; rejected 152c4a87 east block (no turret chamfer, worse score/dist) and merged ba39d539.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east; explicit dimensions in build functions below.
No procedural generator; hand-sculpted from nomination text/photos."""
import math, sys
from pathlib import Path
REF="82000358"; NAME='Jacobsen, N. A., Building'; GERS="e3936eef-bfab-4727-9012-4098273777ae"
ANG=0; EAVE=8.3; TOTAL=10.4; W=10.8; D=29.8; CX=-2.1; CY=-3.6
WALL=[0.56, 0.32, 0.24, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.93622524999999,44.0734565)
FOOTPRINTS=[
 {'gersId': 'e3936eef-bfab-4727-9012-4098273777ae', 'version': 2, 'outline': [[-116.936114, 44.073559], [-116.936281, 44.073557], [-116.93628, 44.073493], [-116.936324, 44.073493], [-116.936319, 44.073289], [-116.936184, 44.07329], [-116.936188, 44.073485], [-116.936112, 44.073486], [-116.936114, 44.073559]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000fad4b14ae93b5dc0caa99d616a0946406fb72407ec3b5dc029b2d6506a09464087f9f202ec3b5dc012bef737680946406f9d7fbbec3b5dc012bef73768094640e6e786a6ec3b5dc00a14b1886109464076c24b70ea3b5dc0da8f14916109464017ba1281ea3b5dc08fdfdbf46709464029594e42e93b5dc0605b3ffd67094640fad4b14ae93b5dc0caa99d616a094640",-116.93622524999999,44.0734565)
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
    s.walls(CX-W2,CX+W2,CY-D2,CY+D2,0,EAVE)  # west wing 30ft frontage
    s.walls(CX+W2,9.0,3.2,11.25,0,EAVE)  # north wing 79ft frontage, L plan
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,EAVE,EAVE+0.55,'wall',0.10)
    band(s,CX+W2,9.0,3.2,11.25,EAVE,EAVE+0.55,'wall',0.10)
    s.box(CX-W2+0.85,CX+W2-0.85,CY-D2+0.85,CY+D2-0.85,EAVE+0.08,EAVE+0.38,mat='roof')  # inset, no slab over notch
    s.box(CX+W2+0.7,8.2,4.0,10.45,EAVE+0.08,EAVE+0.38,mat='roof')
    # stage-6: prominent ROUND corner turret (photo), proud of NW corner; s.cyl
    s.cyl(-6.55,10.35,2.18,3.62,3.98,mat='trim',seg=20)  # corbelled base over storefront
    s.cyl(-6.55,10.35,2.05,3.9,9.85,mat='trim',seg=20)  # pale turret drum
    s.cyl(-6.55,10.35,2.24,9.85,10.14,mat='trim',seg=20)  # cap ring
    s.cone(-6.55,10.35,2.16,10.12,10.78,mat='roof',seg=20)  # low rounded cap (crenellation long removed)
    s.cyl(-6.55,10.35,0.15,10.7,11.2,mat='trim',seg=8)  # finial
def openings(s):
    for t in (0.13,0.31,0.5,0.69,0.87):
        win(s,FW,t,2.05,4.6,7.75,'sashv'); win(s,FW,t,2.5,0.3,3.55,'shop')
    north=((9.0,11.25),(CX+W2,11.25))  # R->L north outward
    for t in (0.28,0.72):
        win(s,north,t,1.95,4.6,7.75,'sashv'); win(s,north,t,2.5,0.3,3.55,'shop')
    # turret sash band + attic squares on W / NW / N tangent faces, seated on drum
    for seg in (((-8.6,11.35),(-8.6,9.35)),((-7.42,12.21),(-8.41,11.22)),((-5.35,12.4),(-7.35,12.4))):
        win(s,seg,0.5,1.18,4.6,7.78,'sashv'); win(s,seg,0.5,0.85,8.42,9.34)
    win(s,FW,0.965,1.5,0.1,3.45,'door')
    # stage-6 rear/east/south articulation
    for t in (0.3,0.7):
        win(s,FS,t,1.6,4.6,7.6); win(s,FS,t,1.7,0.4,3.4,'shop')
        win(s,((CX+W2,CY-D2),(CX+W2,3.2)),t,1.5,4.6,7.6)
        win(s,((9.0,3.2),(9.0,11.25)),t,1.5,4.6,7.6); win(s,((9.0,3.2),(9.0,11.25)),t,1.6,0.4,3.4,'shop')
        win(s,((CX+W2,3.2),(9.0,3.2)),t,1.5,4.6,7.6)
def refinement(s):
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,4.32,4.66,'trim',0.14)  # denticulated sill course
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,7.88,8.32,'trim',0.16)  # corbel table
    band(s,CX+W2,9.0,3.2,11.25,7.88,8.32,'trim',0.16)
    for v in (CY-D2+0.9,CY-8.2,CY-2.7,CY+2.8,CY+8.3,CY+D2-0.9):  # pilasters through corbel, above parapet
        s.box(CX-W2-0.2,CX-W2+0.16,v-0.34,v+0.34,4.66,9.05,mat='wall')
        s.box(CX-W2-0.26,CX-W2+0.22,v-0.42,v+0.42,9.05,9.28,mat='trim')
    for u in (0.2,3.4,6.6,8.7):
        s.box(u-0.34,u+0.34,11.1,11.46,4.66,9.05,mat='wall')
    panel(s,((9.0,11.25),(CX+W2,11.25)),0.5,1.9,3.82,4.32,'trim',0.10)  # stone plaque, no lettering
    # stage-6: pale upper storey (photo) on west + north faces, behind proud windows/pilasters
    panel(s,FW,0.5,D-0.3,4.35,8.3,'trim',0.035)
    panel(s,((9.0,11.25),(-7.5,11.25)),0.5,16.2,4.35,8.3,'trim',0.035)
    band(s,CX+W2,9.0,3.2,11.25,4.32,4.66,'trim',0.14)  # north-wing sill course
def build():
    s=UVSculptor(PTS,T,_th); install(s); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-story commercial eave 8.3m/turret 10.4m from photo; Overture height 5.65m fragmentary.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
