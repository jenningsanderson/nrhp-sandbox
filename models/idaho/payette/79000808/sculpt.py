#!/usr/bin/env python3
"""Payette City Hall and Courthouse (79000808), 3rd Ave. and 8th St., Payette, Idaho.
Evidence read/viewed: NPS Section 7 + Photo viewed. Two-story brick Neoclassical Revival city hall/courthouse on raised foundation, slightly outset entry bay rising to pedimented cornice, three bays wide four deep, terra-cotta pilasters, double-hung sash flat terra-cotta arches, first-story quoins, round-arch entry fanlight double doorway, similar ground entry, rectangular unaltered no additions.
MATCH: Chosen c56bb198 v2 score90 point-in 544m2 40.3x14.4m; historic 3x4-bay block inset west 24x14.4m, east remainder demoted. Rejected current Payette City Hall named 368m south (different building) and merged south block.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east; explicit dimensions in build functions below.
No procedural generator; hand-sculpted from nomination text/photos."""
import math, sys
from pathlib import Path
REF="79000808"; NAME='Payette City Hall and Courthouse'; GERS="c56bb198-9eb7-4681-90d4-ad3550f8202b"
ANG=0; EAVE=8.6; TOTAL=10.2; W=24.0; D=14.4; CX=-8.2; CY=0
WALL=[0.56, 0.32, 0.24, 1]; ROOF=[0.34, 0.31, 0.28, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.934558625,44.07793705)
FOOTPRINTS=[
 {'gersId': 'c56bb198-9eb7-4681-90d4-ad3550f8202b', 'version': 2, 'outline': [[-116.9343064, 44.0779963], [-116.9348109, 44.0780009], [-116.9348066, 44.0778801], [-116.9343106, 44.0778709], [-116.9343064, 44.0779963]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000621c12adcb3b5dc0c1da62c8fb09464070dc18f1d33b5dc07f47f9eefb09464070c50fdfd33b5dc02e41a1f9f709464098d3afbecb3b5dc0b16774acf7094640621c12adcb3b5dc0c1da62c8fb094640",-116.934558625,44.07793705)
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
    s.walls(CX-W2,CX+W2,CY-D2,CY+D2,0,EAVE)  # inset west in merged footprint
    s.roof_hip(CX-W2+1.85,CX+W2-1.85,CY-D2+1.85,CY+D2-1.85,8.05,8.98,5.4,over=0.05)  # stage-6: hip sunk/inset, hidden behind cornice
    s.walls(CX-W2-1.15,CX-W2,CY-2.7,CY+2.7,0,EAVE,sides='NSW')  # outset entry bay
    # demoted east annex articulated, not blank slab
    s.walls(CX+W2,19.6,CY-D2+1.3,CY+D2-1.3,0,4.7)
    band(s,CX+W2,19.6,CY-D2+1.3,CY+D2-1.3,4.7,5.1,'wall',0.09)
    s.box(CX+W2+0.7,18.9,CY-D2+2.0,CY+D2-2.0,4.78,5.05,mat='roof')
def openings(s):
    bay=((CX-W2-1.15,CY+2.7),(CX-W2-1.15,CY-2.7))  # west outward
    win(s,bay,0.5,2.0,1.0,4.45,'arch'); win(s,bay,0.5,1.6,5.55,8.05)
    for t in (0.15,0.85):  # stage-6: wider paired sash (were narrow slits)
        win(s,FW,t,1.75,1.85,4.8,'sashv'); win(s,FW,t,1.75,5.55,8.05,'sashv')
    for t in (0.14,0.38,0.62,0.86):
        win(s,FN,t,1.95,1.85,4.8,'sashv'); win(s,FN,t,1.95,5.55,8.05,'sashv')
        win(s,FS,t,1.95,1.85,4.8,'sashv'); win(s,FS,t,1.95,5.55,8.05,'sashv')
    for t in (0.25,0.5,0.75): win(s,FN,t,1.4,0.28,1.15); win(s,FS,t,1.4,0.28,1.15)
    annex_n=((19.6,CY+D2-1.3),(CX+W2,CY+D2-1.3)); annex_e=((19.6,CY-D2+1.3),(19.6,CY+D2-1.3))
    annex_s=((CX+W2,CY-D2+1.3),(19.6,CY-D2+1.3))
    for t in (0.3,0.7):
        win(s,annex_n,t,1.5,1.5,3.9); win(s,annex_e,t,1.5,1.5,3.9); win(s,annex_s,t,1.5,1.5,3.9)
def refinement(s):
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,8.22,9.05,'trim',0.23)  # stage-6: tall cornice hides hip
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,5.12,5.45,'trim',0.11)
    band(s,CX-W2,CX+W2,CY-D2,CY+D2,0,1.0,'trim',0.09)
    bay=((CX-W2-1.15,CY+2.7),(CX-W2-1.15,CY-2.7))
    pediment(s,bay,0.5,5.9,9.05,TOTAL,'trim',0.16)
    s.roof_gable(CX-W2-0.6,CX+0.5,CY-2.45,CY+2.45,9.02,9.82,axis='u',over=0.08,mat='roof',gable='trim')  # sunk behind pediment
    for v in (CY-D2+0.9,CY-2.55,CY+2.55,CY+D2-0.9):  # terra-cotta pilasters west
        s.box(CX-W2-0.18,CX-W2+0.14,v-0.32,v+0.32,1.0,8.22,mat='trim')
    for u in (CX-W2+3.2,CX-3.0,CX+3.4,CX+W2-3.0):
        s.box(u-0.3,u+0.3,CY+D2-0.05,CY+D2+0.24,1.0,8.22,mat='trim')
        s.box(u-0.3,u+0.3,CY-D2-0.24,CY-D2+0.05,1.0,8.22,mat='trim')
    for v in (CY-D2+1.3,CY,CY+D2-1.3):
        s.box(19.45,19.78,v-0.3,v+0.3,0,4.7,mat='trim')
    steps(s,bay,0.5,w=3.2,top=1.0,n=5)
def build():
    s=UVSculptor(PTS,T,_th); install(s); massing(s); openings(s); refinement(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two stories on raised foundation eave 8.6m/pediment 10.2m from photo; Overture height 4.67m fragmentary.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
