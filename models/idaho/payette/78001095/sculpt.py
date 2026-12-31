#!/usr/bin/env python3
"""Whitney, Grant, House (78001095), 1015 7th Ave., N., Payette, Idaho.
Evidence read/viewed: NPS Section 7 + Photos (west side from northwest; front from southeast) viewed. Brick Mansard/Queen Anne house, dormers, rectangular east two-story bay, round west tower with second-story balcony and conical roof, heavily bracketed porch hexagonal columns, first-story stone segmental arches, second flat arches, tower round-arch windows, west bay window, third-floor ballroom.
MATCH: Chosen e6be0223 v1 score90 point-in but 70m2 sliver fragment; neighbouring strips 0e1126ac/2a4990b7 are same house roof fragments north. Model documented house centred offset north of sliver anchor, flag fragmented.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east; explicit dimensions in build functions below.
No procedural generator; hand-sculpted from nomination text/photos."""
import math, sys
from pathlib import Path
REF="78001095"; NAME='Whitney, Grant, House'; GERS="e6be0223-debc-4fa7-affc-64c85eb4e2e2"
ANG=0; EAVE=7.6; TOTAL=11.4; W=15.0; D=13.0; CX=0; CY=3.5
WALL=[0.52, 0.3, 0.23, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.93116125,44.082176000000004)
FOOTPRINTS=[
 {'gersId': 'e6be0223-debc-4fa7-affc-64c85eb4e2e2', 'version': 1, 'outline': [[-116.931279, 44.082184], [-116.931274, 44.08215], [-116.931043, 44.082168], [-116.931049, 44.082202], [-116.931279, 44.082184]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e71c3c139a3b5dc092205c01850a46405e6743fe993b5dc0e6ae25e4830a4640dd0a6135963b5dc08d63247b840a46404e7e8b4e963b5dc039d55a98850a4640e71c3c139a3b5dc092205c01850a4640",-116.93116125,44.082176000000004)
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
    s.walls(CX-W2,CX+W2,CY-D2,CY+D2,0,EAVE)
    frustum(s,CX-W2,CX+W2,CY-D2,CY+D2,EAVE,10.35,1.65,'roof',over=0.38)  # mansard steep lower slope
    s.roof_hip(CX-W2+1.65,CX+W2-1.65,CY-D2+1.65,CY+D2-1.65,10.3,TOTAL,2.6,over=0.12)  # shallow upper cap
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,EAVE-0.28,EAVE+0.05,'trim',0.20)  # bracketed eave
    s.walls(CX+W2-0.3,CX+W2+1.85,CY-3.5,CY+2.7,0,7.15)  # east rectangular 2-story bay
    frustum(s,CX+W2-0.3,CX+W2+1.85,CY-3.5,CY+2.7,7.15,8.9,0.85,'roof',over=0.28)
    s.box(CX+W2+0.55,CX+W2+1.0,CY-2.65,CY+1.85,8.85,9.1,mat='roof')
    s.cyl(CX-W2+0.35,CY-3.2,2.1,0,8.65,mat='wall',seg=16)  # round west tower
    s.cyl(CX-W2+0.35,CY-3.2,2.42,8.5,8.85,mat='trim',seg=16)
    s.cone(CX-W2+0.35,CY-3.2,2.5,8.8,12.35,mat='roof',seg=16)
    s.cyl(CX-W2+0.35,CY-3.2,0.22,12.2,12.75,mat='trim',seg=8)
    s.walls(CX-3.5,CX+4.7,CY-D2-2.15,CY-D2,0,0.55)  # porch deck seated
    s.roof_shed_v(CX-3.5,CX+4.7,CY-D2-2.15,CY-D2+0.15,3.55,4.35,over=0.18)
def openings(s):
    win(s,FS,0.42,1.3,0.55,3.05,'door')
    for t in (0.13,0.68,0.87): win(s,FS,t,1.25,1.05,3.65,'arch')
    for t in (0.15,0.42,0.68,0.88): win(s,FS,t,1.2,4.45,7.0)
    for t in (0.28,0.55,0.82):
        win(s,FW,t,1.2,1.05,3.65,'arch'); win(s,FW,t,1.15,4.45,7.0)
    bay=((CX+W2+1.85,CY-3.5),(CX+W2+1.85,CY+2.7))
    for t in (0.28,0.72):
        win(s,bay,t,1.2,1.05,3.65,'arch'); win(s,bay,t,1.15,4.45,7.0)
    win(s,((CX+W2-0.3,CY-3.5),(CX+W2+1.85,CY-3.5)),0.5,1.05,1.05,3.65,'arch')
    tower=((CX-W2-1.78,CY-1.7),(CX-W2-1.78,CY-4.7))  # west outward (top->bottom)
    win(s,tower,0.5,1.1,4.55,7.45,'arch'); win(s,tower,0.5,1.1,1.1,3.75,'arch')
    # stage-6: large mansard dormers (were tiny slits), all four slopes incl. rear
    for u in (CX-4.7,CX-0.6,CX+3.7): dormer(s,u,CY-D2+0.12,'S',7.35,w=1.95,h=2.25,depth=2.05,kind='arch')
    for u in (CX-4.2,CX+0.2,CX+4.4): dormer(s,u,CY+D2-0.12,'N',7.35,w=1.95,h=2.25,depth=2.05,kind='arch')
    for v in (CY-0.4,CY+3.2): dormer(s,CX-W2+0.12,v,'W',7.35,w=1.95,h=2.25,depth=2.05,kind='arch')
    for v in (CY-0.4,CY+3.4): dormer(s,CX+W2-0.12,v,'E',7.35,w=1.95,h=2.25,depth=2.05,kind='arch')
    # stage-6 rear (north) windows + door: rear was blank
    for t in (0.16,0.38,0.62,0.84):
        win(s,FN,t,1.35,1.05,3.65,'arch'); win(s,FN,t,1.3,4.45,7.0)
    win(s,FN,0.5,1.25,0.05,2.9,'door')
    for t in (0.82,): win(s,FE,t,1.25,1.05,3.65,'arch'); win(s,FE,t,1.2,4.45,7.0)
def refinement(s):
    for u in (CX-3.15,CX-0.9,CX+1.45,CX+4.35): s.column(u,CY-D2-1.9,0.55,3.55,0.19)
    brackets(s,((CX-3.5,CY-D2-2.08),(CX+4.7,CY-D2-2.08)),3.55,n=9)
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,3.88,4.18,'trim',0.10)
    # tower balcony: platform disc + posts/rail arc, seated on tower
    s.cyl(CX-W2+0.35,CY-3.2,2.5,6.78,6.98,mat='trim',seg=16)
    for i in range(9):
        a=math.pi*(0.62+0.76*i/8); u=CX-W2+0.35+2.42*math.cos(a); v=CY-3.2+2.42*math.sin(a)
        s.box(u-0.05,u+0.05,v-0.05,v+0.05,6.98,7.82,mat='trim')
    s.cyl(CX-W2+0.35,CY-3.2,2.46,7.74,7.86,mat='trim',seg=16)
    s.chimney(CX+3.9,CY+3.3,7.2,12.15,0.88,mat='wall')
    # stage-6: bracketed eave all round + west one-storey bay (photo)
    for seg in (FS,FN,FE,FW): brackets(s,seg,EAVE-0.02,n=11)
    s.prism([(CX-W2+0.25,CY+0.8),(CX-W2-1.2,CY+1.9),(CX-W2-1.2,CY+4.3),(CX-W2+0.25,CY+5.4)],0,3.95,mat='wall',cap='roof')
    win(s,((CX-W2-1.2,CY+4.3),(CX-W2-1.2,CY+1.9)),0.5,1.35,1.0,3.55,'arch')
def build():
    s=UVSculptor(PTS,T,_th); install(s); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two stories + mansard ballroom eave 7.6m/total 11.4m, tower cone to 12.6m in geometry, from photos.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
