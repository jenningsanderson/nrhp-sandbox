#!/usr/bin/env python3
"""Goreczky, Anton, House (86000438), 1601 N. Seventh St., Boise
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-33). Queen Anne one-and-one-half-story wood on sandstone foundation, corner lot, front-gable roof with lower cross gable forming south-facing T plan, one-story gabled kitchen at back, two inset entry porches, front wrap-around porch corner entry with cantilevered gable dormer pediment on large brackets, turned posts/spindle arches/balustrade, second kitchen porch, Stick king-post front gable bracket, lace spindle cross-gable bracket, patterned shingle gables, shiplap first floor, cross-gable upper overhangs cutaway bay on brackets. Photos view from south and southeast porch detail.
MATCH: Chosen 7cfbe96f dist26.3 area262m2 18.0x14.6m two floors, easternmost west-side house at NW corner of Seventh/Sherman; 8f71ee26 (rotated, west) and 48773e42 (east across Seventh) rejected, but NRHP point offset leaves identity not fully proven, hence unsure-match. Extant private residence 2023.
Anchor = footprint ring vertex-mean (-116.19598675, 43.637167500000004), never NRHP point (-116.19612051099995, 43.63747075300006). Frame u at 0.4 deg from east.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default. Stage-5 fix: cutaway bay panelized triple sash under bracketed cross-gable overhang, wrap porch spindle frieze/balustrade, cantilevered dormer pediment, Stick king-post and lace spindle brackets, kitchen porch."""
import math, sys
from pathlib import Path
REF="86000438"; NAME='Goreczky, Anton, House'; GERS="7cfbe96f-9019-4130-b223-7590464b57b9"
ANG=0.4; EAVE=5.6; TOTAL=9.2
WALL=[0.8, 0.74, 0.64, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.20, 0.28, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-116.19598675, 43.637167500000004)
FOOTPRINTS=[{'gersId': '7cfbe96f-9019-4130-b223-7590464b57b9', 'version': 2, 'outline': [[-116.195876, 43.637234], [-116.196098, 43.637233], [-116.196098, 43.637101], [-116.195875, 43.637102], [-116.195876, 43.637234]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000090847d3b890c5dc01bf33ae290d14540e833a0de8c0c5dc04b77d7d990d14540e833a0de8c0c5dc0dc9f8b868cd14540a8c64b37890c5dc0ac1bef8e8cd1454090847d3b890c5dc01bf33ae290d14540",-116.19598675,43.637167500000004)
T,_th=uv_transform(ANG)

def op(s,u,v,w,h0,h1,nx,ny,mat="accent",lintel=True):
    du,dv=-ny,nx; o=0.07
    _fw=w+0.2; _fo=0.045
    _fp=[(u-du*_fw/2+nx*_fo,v-dv*_fw/2+ny*_fo,max(0.02,h0-0.1)),(u+du*_fw/2+nx*_fo,v+dv*_fw/2+ny*_fo,max(0.02,h0-0.1)),
         (u+du*_fw/2+nx*_fo,v+dv*_fw/2+ny*_fo,h1+0.1),(u-du*_fw/2+nx*_fo,v-dv*_fw/2+ny*_fo,h1+0.1)]
    s.B.g.quad('trim',*[P(s.T(a,b),h) for a,b,h in _fp],normal=[nx,0,-ny])
    pts=[(u-du*w/2+nx*o,v-dv*w/2+ny*o,h0),(u+du*w/2+nx*o,v+dv*w/2+ny*o,h0),
         (u+du*w/2+nx*o,v+dv*w/2+ny*o,h1),(u-du*w/2+nx*o,v-dv*w/2+ny*o,h1)]
    s.B.g.quad(mat,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
    if mat=="accent" and w>=0.85 and h0>=0.7:  # sash bars (stage-5)
        for _fx in ((-0.25,0.25) if w>1.8 else (0.0,)):
            _cx,_cy=u+du*w*_fx,v+dv*w*_fx
            _bp=[(_cx-du*0.035+nx*0.09,_cy-dv*0.035+ny*0.09,h0),(_cx+du*0.035+nx*0.09,_cy+dv*0.035+ny*0.09,h0),
                 (_cx+du*0.035+nx*0.09,_cy+dv*0.035+ny*0.09,h1),(_cx-du*0.035+nx*0.09,_cy-dv*0.035+ny*0.09,h1)]
            s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in _bp],normal=[nx,0,-ny])
        if h1-h0<=3.2:
            _hm=(h0+h1)/2
            _bp=[(u-du*w/2+nx*0.09,v-dv*w/2+ny*0.09,_hm-0.035),(u+du*w/2+nx*0.09,v+dv*w/2+ny*0.09,_hm-0.035),
                 (u+du*w/2+nx*0.09,v+dv*w/2+ny*0.09,_hm+0.035),(u-du*w/2+nx*0.09,v-dv*w/2+ny*0.09,_hm+0.035)]
            s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in _bp],normal=[nx,0,-ny])
    if lintel:
        lw=w+0.24; o2=0.085
        pts=[(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1),(u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1),
             (u+du*lw/2+nx*o2,v+dv*lw/2+ny*o2,h1+0.16),(u-du*lw/2+nx*o2,v-dv*lw/2+ny*o2,h1+0.16)]
        s.B.g.quad("trim",*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
def door(s,u,v,w,nx,ny,h0=0.05,h1=2.3):
    op(s,u,v,w,h0,h1,nx,ny,mat="roof",lintel=True)
def cap(s,u0,u1,v0,v1,h,mat="roof"):
    s.B.g.quad(mat,P(s.T(u0,v0),h),P(s.T(u1,v0),h),P(s.T(u1,v1),h),P(s.T(u0,v1),h),normal=[0,1,0])
def plinth(s):
    # Demoted merged-footprint remainder: quiet ground-tone slab, 0.35 m,
    # no cream/parapet read; sides and cap panelized to <=1.2 m grid.
    _fp=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
    pts=[]
    for i in range(len(_fp)):
        a,b=_fp[i],_fp[(i+1)%len(_fp)]; n=max(1,math.ceil(math.hypot(b[0]-a[0],b[1]-a[1])/1.2))
        for j in range(n): pts.append((a[0]+(b[0]-a[0])*j/n,a[1]+(b[1]-a[1])*j/n))
    s.prism(pts,0,0.35,mat='roof')
    def inside(x,y):
        c=False
        for i in range(len(_fp)):
            a,b=_fp[i],_fp[(i+1)%len(_fp)]
            if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
        return c
    x0,x1=min(p[0] for p in _fp),max(p[0] for p in _fp)
    y0,y1=min(p[1] for p in _fp),max(p[1] for p in _fp)
    nx=max(1,math.ceil((x1-x0)/1.2)); ny=max(1,math.ceil((y1-y0)/1.2))
    for i in range(nx):
        for j in range(ny):
            xa,xb=x0+(x1-x0)*i/nx,x0+(x1-x0)*(i+1)/nx
            ya,yb=y0+(y1-y0)*j/ny,y0+(y1-y0)*(j+1)/ny
            if inside((xa+xb)/2,(ya+yb)/2) or any(xa<=p[0]<=xb and ya<=p[1]<=yb for p in _fp):
                s.B.g.quad('roof',P(s.T(xa,ya),0.35),P(s.T(xb,ya),0.35),P(s.T(xb,yb),0.35),P(s.T(xa,yb),0.35),normal=[0,1,0])
def gambrel_u(s,u0,u1,v0,v1,eave,mid,ridge,gable='wall',clip=0.0):
    # True two-slope gambrel; gable face is the full closed pentagon/hexagon.
    vm=(v0+v1)/2; inset=(v1-v0)*0.26
    for (va,ha,vb,hb) in [(v0-0.4,eave,v0+inset,mid),(v1+0.4,eave,v1-inset,mid),
                          (v0+inset,mid,vm-clip,ridge),(v1-inset,mid,vm+clip,ridge)]:
        s.B.roof_quad("roof",(s.T(u0-0.4,va),ha),(s.T(u1+0.4,va),ha),(s.T(u1+0.4,vb),hb),(s.T(u0-0.4,vb),hb))
    if clip>0:
        s.B.roof_quad("roof",(s.T(u0-0.4,vm-clip),ridge),(s.T(u1+0.4,vm-clip),ridge),(s.T(u1+0.4,vm+clip),ridge),(s.T(u0-0.4,vm+clip),ridge))
    pts=[(v0,eave),(v0+inset,mid),(vm-clip,ridge),(vm+clip,ridge),(v1-inset,mid),(v1,eave)]
    cen=(vm,(eave+mid)/2)
    for u,sgn in ((u0,-1),(u1,1)):
        for i in range(len(pts)):
            a,b=pts[i],pts[(i+1)%len(pts)]
            s.B.g.triangle(gable,P(s.T(u,cen[0]),cen[1]),P(s.T(u,a[0]),a[1]),P(s.T(u,b[0]),b[1]),normal=[sgn,0,0])
def gambrel_v(s,u0,u1,v0,v1,eave,mid,ridge,gable='wall',clip=0.0):
    um=(u0+u1)/2; inset=(u1-u0)*0.26
    for (ua,ha,ub,hb) in [(u0-0.4,eave,u0+inset,mid),(u1+0.4,eave,u1-inset,mid),
                          (u0+inset,mid,um-clip,ridge),(u1-inset,mid,um+clip,ridge)]:
        s.B.roof_quad("roof",(s.T(ua,v0-0.4),ha),(s.T(ub,v0-0.4),ha),(s.T(ub,v1+0.4),hb),(s.T(ua,v1+0.4),hb))
    if clip>0:
        s.B.roof_quad("roof",(s.T(um-clip,v0-0.4),ridge),(s.T(um+clip,v0-0.4),ridge),(s.T(um+clip,v1+0.4),ridge),(s.T(um-clip,v1+0.4),ridge))
    pts=[(u0,eave),(u0+inset,mid),(um-clip,ridge),(um+clip,ridge),(u1-inset,mid),(u1,eave)]
    cen=(um,(eave+mid)/2)
    for v,sgn in ((v0,-1),(v1,1)):
        for i in range(len(pts)):
            a,b=pts[i],pts[(i+1)%len(pts)]
            s.B.g.triangle(gable,P(s.T(cen[0],v),cen[1]),P(s.T(a[0],v),a[1]),P(s.T(b[0],v),b[1]),normal=[0,0,-sgn])

def jerkin_u(s,u0,u1,v0,v1,eave,ridge,clip=0.9,gable='wall'):
    # Clipped (jerkin-head) gable, ridge along u: gable wall rises to a
    # truncated top edge, small roof clip plane back to the ridge end.
    vm=(v0+v1)/2; hc=eave+0.62*(ridge-eave); k=0.62*(v1-v0)/2
    s.B.roof_quad("roof",(s.T(u0-0.35,v0-0.35),eave),(s.T(u1+0.35,v0-0.35),eave),(s.T(u1-clip,vm),ridge),(s.T(u0+clip,vm),ridge))
    s.B.roof_quad("roof",(s.T(u1+0.35,v1+0.35),eave),(s.T(u0-0.35,v1+0.35),eave),(s.T(u0+clip,vm),ridge),(s.T(u1-clip,vm),ridge))
    for u,sgn in ((u0,-1),(u1,1)):
        pts=[(v0,eave),(v1,eave),(v1-k,hc),(v0+k,hc)]
        cen=(vm,(eave+hc)/2)
        for i in range(4):
            a,b=pts[i],pts[(i+1)%4]
            s.B.g.triangle(gable,P(s.T(u,cen[0]),cen[1]),P(s.T(u,a[0]),a[1]),P(s.T(u,b[0]),b[1]),normal=[sgn,0,0])
        s.B.g.triangle("roof",P(s.T(u,v0+k),hc),P(s.T(u,v1-k),hc),P(s.T(u-sgn*clip,vm),ridge))
        s.B.g.triangle("roof",P(s.T(u,v0),eave),P(s.T(u,v0+k),hc),P(s.T(u-sgn*clip,vm),ridge))
        s.B.g.triangle("roof",P(s.T(u,v1),eave),P(s.T(u-sgn*clip,vm),ridge),P(s.T(u,v1-k),hc))
def jerkin_v(s,u0,u1,v0,v1,eave,ridge,clip=0.9,gable='wall'):
    um=(u0+u1)/2; hc=eave+0.62*(ridge-eave); k=0.62*(u1-u0)/2
    s.B.roof_quad("roof",(s.T(u1+0.35,v0-0.35),eave),(s.T(u1+0.35,v1+0.35),eave),(s.T(um,v1-clip),ridge),(s.T(um,v0+clip),ridge))
    s.B.roof_quad("roof",(s.T(u0-0.35,v1+0.35),eave),(s.T(u0-0.35,v0-0.35),eave),(s.T(um,v0+clip),ridge),(s.T(um,v1-clip),ridge))
    for v,sgn in ((v0,-1),(v1,1)):
        pts=[(u0,eave),(u1,eave),(u1-k,hc),(u0+k,hc)]
        cen=(um,(eave+hc)/2)
        for i in range(4):
            a,b=pts[i],pts[(i+1)%4]
            s.B.g.triangle(gable,P(s.T(cen[0],v),cen[1]),P(s.T(a[0],v),a[1]),P(s.T(b[0],v),b[1]),normal=[0,0,-sgn])
        s.B.g.triangle("roof",P(s.T(u0+k,v),hc),P(s.T(u1-k,v),hc),P(s.T(um,v-sgn*clip),ridge))
        s.B.g.triangle("roof",P(s.T(u0,v),eave),P(s.T(u0+k,v),hc),P(s.T(um,v-sgn*clip),ridge))
        s.B.g.triangle("roof",P(s.T(u1,v),eave),P(s.T(um,v-sgn*clip),ridge),P(s.T(u1-k,v),hc))
def poly_face(s,u,v,pts,nx,ny,mat,off=0.07):
    # Flat polygon on a wall plane; pts are (along-wall offset, height).
    du,dv=-ny,nx
    pp=[(u+du*a+nx*off,v+dv*a+ny*off,h) for a,h in pts]
    cen=(sum(p[0] for p in pp)/len(pp),sum(p[1] for p in pp)/len(pp),sum(p[2] for p in pp)/len(pp))
    for i in range(len(pp)):
        a,b=pp[i],pp[(i+1)%len(pp)]
        s.B.g.triangle(mat,P(s.T(cen[0],cen[1]),cen[2]),P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]),normal=[nx,0,-ny])
def half_arch(s,u,v,r,hbase,nx,ny):
    # Semicircular blind arch: pale outline, wall-material infill (not glass).
    for rr,mat,off in ((r+0.13,'trim',0.055),(r,'wall',0.075)):
        pts=[(-rr+2*rr*i/10,hbase+rr*math.sin(math.pi*i/10)) for i in range(11)]
        poly_face(s,u,v,pts,nx,ny,mat,off=off)
def _panelize(s):
    # Split every quad/triangle to <=1.25 m panels (renderer sorting/read).
    g=s.B.g; _tri=g.triangle; _quad=g.quad
    def tri(mat,a,b,c,uv_a=(0,0),uv_b=(1,0),uv_c=(1,1),normal=None):
        if max(math.dist(a,b),math.dist(b,c),math.dist(c,a))<=1.25:
            return _tri(mat,a,b,c,uv_a,uv_b,uv_c,normal)
        def mid(p,q): return [(p[i]+q[i])/2 for i in range(3)]
        def miduv(p,q): return ((p[0]+q[0])/2,(p[1]+q[1])/2)
        ab,bc,ca=mid(a,b),mid(b,c),mid(c,a)
        uab,ubc,uca=miduv(uv_a,uv_b),miduv(uv_b,uv_c),miduv(uv_c,uv_a)
        tri(mat,a,ab,ca,uv_a,uab,uca,normal); tri(mat,ab,b,bc,uab,uv_b,ubc,normal)
        tri(mat,ca,bc,c,uca,ubc,uv_c,normal); tri(mat,ab,bc,ca,uab,ubc,uca,normal)
    def quad(mat,a,b,c,d,u=1,v=1,normal=None):
        n=max(1,math.ceil(max(math.dist(a,b),math.dist(d,c))/1.2))
        m=max(1,math.ceil(max(math.dist(b,c),math.dist(a,d))/1.2))
        def pt(i,j):
            t,w=i/n,j/m
            return [(a[k]*(1-t)+b[k]*t)*(1-w)+(d[k]*(1-t)+c[k]*t)*w for k in range(3)]
        g.triangle=_tri  # quad panels are already <=1.25 m; no tri recursion
        try:
            for i in range(n):
                for j in range(m):
                    _quad(mat,pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1),u/n,v/m,normal)
        finally:
            g.triangle=tri
    g.triangle=tri; g.quad=quad
    _win=s.win
    def win(seg,t,w,h0,h1,kind="rect",mat="accent"):
        # Plain framed sash only: no invented cross/grid mullions.
        if kind!="rect": return _win(seg,t,w,h0,h1,kind,mat)
        a,b=seg; cu=a[0]+(b[0]-a[0])*t; cv=a[1]+(b[1]-a[1])*t
        dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1; nx,ny=dy/L,-dx/L
        if cu*nx+cv*ny<0: nx,ny=-nx,-ny
        op(s,cu,cv,w,h0,h1,nx,ny,mat=mat)
    s.win=win
    def shed_v(u0,u1,v0,v1,h0,h1,over=0.25,mat="roof"):
        # Shed roof with correctly closed end triangles (either fall direction).
        s.B.roof_quad(mat,(s.T(u0-over,v0-over),h0),(s.T(u1+over,v0-over),h0),(s.T(u1+over,v1+over),h1),(s.T(u0-over,v1+over),h1))
        for u in (u0,u1):
            s.B.g.triangle("wall",P(s.T(u,v0),h0),P(s.T(u,v1),h1),P(s.T(u,v1 if h1>h0 else v0),min(h0,h1)))
    def shed_u(u0,u1,v0,v1,h0,h1,over=0.25,mat="roof"):
        s.B.roof_quad(mat,(s.T(u0-over,v1+over),h0),(s.T(u0-over,v0-over),h0),(s.T(u1+over,v0-over),h1),(s.T(u1+over,v1+over),h1))
        for v in (v0,v1):
            s.B.g.triangle("wall",P(s.T(u0,v),h0),P(s.T(u1,v),h1),P(s.T(u1 if h1>h0 else u0,v),min(h0,h1)))
    s.roof_shed_v=shed_v; s.roof_shed_u=shed_u



def row_u(s,us,v,ny,w,h0,h1):
    for u in us: op(s,u,v,w,h0,h1,0,ny)
def row_v(s,vs,u,nx,w,h0,h1):
    for v in vs: op(s,u,v,w,h0,h1,nx,0)

def rail_u(s,u0,u1,v,h0):
    s.box(u0,u1,v-0.05,v+0.05,h0+0.72,h0+0.86,mat='trim')
    n=max(3,int((u1-u0)/0.45))
    for i in range(n+1):
        u=u0+(u1-u0)*i/n; s.box(u-0.035,u+0.035,v-0.035,v+0.035,h0,h0+0.72,mat='trim')
def rail_v(s,u,v0,v1,h0):
    s.box(u-0.05,u+0.05,v0,v1,h0+0.72,h0+0.86,mat='trim')
    n=max(3,int((v1-v0)/0.45))
    for i in range(n+1):
        v=v0+(v1-v0)*i/n; s.box(u-0.035,u+0.035,v-0.035,v+0.035,h0,h0+0.72,mat='trim')
def group_u(s,cu,v,ny,n,w,h0,h1,gap=0.22):
    tot=n*w+(n-1)*gap
    for i in range(n): op(s,cu-tot/2+w/2+i*(w+gap),v,w,h0,h1,0,ny)
def arch_u(s,cu,v,ny,w,h0,h1,mat='accent'):
    r=w/2; spring=h1-r
    for ww,mm,off in ((w+0.26,'trim',0.05),(w,mat,0.075)):
        rr=ww/2; sp=h1-rr
        pts=[(-rr,h0),(rr,h0),(rr,sp)]+[(rr*math.cos(math.pi*i/8),sp+rr*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-rr,sp)]
        poly_face(s,cu,v,pts,0,ny,mm,off=off)
def massing(s):
    s.walls(-7.5,7.5,-5.5,5.5,0,0.65,mat='trim')
    s.walls(-7.5,7.5,-5.5,5.5,0.65,5.6)
    s.roof_gable(-7.5,7.5,-5.5,5.5,5.6,9.2,axis='u',over=0.45)
    # cutaway bay: lower bay inset, cross-gable upper overhangs on brackets
    s.walls(-5.05,-0.95,-7.05,-5.5,0,3.55)
    s.walls(-5.5,-0.5,-7.0,-3.5,3.55,6.4)
    s.roof_gable(-5.5,-0.5,-7.25,-2.8,6.4,9.0,axis='v',over=0.35)
    poly_face(s,-3.0,-7.0,[(-2.5,6.4),(2.5,6.4),(0,8.9)],0,-1,'trim',off=0.03)
    # rear kitchen ell
    s.walls(1.5,7.0,5.5,7.4,0,3.6)
    s.roof_gable(1.5,7.0,5.5,7.4,3.6,5.6,axis='u',over=0.28)
def openings(s):
    for h0,h1 in [(1.1,3.1),(3.9,5.4)]:
        row_u(s,[1.5,4.5],-5.5,-1,1.2,h0,h1)
        row_u(s,[-5,-1,3,6],5.5,1,1.2,h0,h1)
        row_v(s,[-3,0,3],-7.5,-1,1.2,h0,h1)
        row_v(s,[-3,0,3],7.5,1,1.2,h0,h1)
    group_u(s,-3.0,-7.05,-1,3,0.78,1.05,3.25,gap=0.18)
    op(s,-5.05,-6.28,0.85,1.05,3.25,-1,0); op(s,-0.95,-6.28,0.85,1.05,3.25,1,0)
    op(s,-3.0,-7.0,1.15,6.65,8.15,0,-1)
    op(s,-3.0,-7.0,1.35,4.05,5.95,0,-1)
    arch_u(s,6.2,-5.5,-1,1.3,0.05,2.95,mat='roof')
    # kitchen ell + rear door/windows, no blank rear
    for cu in (2.8,5.6): op(s,cu,7.4,1.1,1.15,3.0,0,1)
    op(s,7.0,6.45,1.1,0.05,2.8,1,0,mat='roof')
    op(s,1.5,6.45,1.0,1.15,3.0,-1,0)
def details(s):
    # wrap porch south+east: turned posts, spindle arches, open balustrade
    s.box(-0.5,8.65,-7.45,-5.5,0,0.8,mat='trim')
    s.roof_shed_v(-0.5,8.65,-7.45,-5.5,3.5,4.2,over=0.18)
    s.box(7.5,8.65,-7.45,2.0,0,0.8,mat='trim')
    s.roof_shed_u(7.5,8.65,-7.45,2.0,3.5,4.2,over=0.18)
    posts=[0,2.8,5.6,8.35]
    for u in posts: s.column(u,-7.18,0.8,3.5,r=0.13,mat='trim')
    for v in (-4.6,-1.8,1.0): s.column(8.38,v,0.8,3.5,r=0.13,mat='trim')
    # spindle frieze between post heads (arch band + spindles)
    s.box(-0.35,8.5,-7.3,-7.06,3.18,3.42,mat='trim')
    for i in range(29):
        u=-0.2+i*0.31; s.box(u-0.035,u+0.035,-7.24,-7.12,2.78,3.18,mat='trim')
    s.box(8.26,8.5,-7.3,1.85,3.18,3.42,mat='trim')
    for i in range(29):
        v=-7.1+i*0.31; s.box(8.32,8.44,v-0.035,v+0.035,2.78,3.18,mat='trim')
    rail_u(s,-0.35,5.35,-7.18,0.8); rail_u(s,6.75,8.45,-7.18,0.8)
    rail_v(s,8.38,-7.1,1.85,0.8)
    s.box(5.45,6.75,-8.15,-7.45,0,0.45,mat='trim')
    # cantilevered dormer pediment over porch entry, brackets, explicit sash
    s.walls(5.05,7.35,-6.15,-4.35,4.05,5.95)
    s.roof_gable(5.05,7.35,-6.35,-4.15,5.95,7.35,axis='v',over=0.22)
    poly_face(s,6.2,-6.15,[(-1.15,5.95),(1.15,5.95),(0,7.25)],0,-1,'trim',off=0.03)
    op(s,6.2,-6.15,1.0,4.45,5.75,0,-1)
    for u in (5.35,7.05):
        poly_face(s,u,-6.2,[(-0.11,3.55),(0.11,3.55),(0.55,4.25),(0.33,4.42)],0,-1,'trim',off=0.04)
    # Stick king-post bracket in cross gable; lace spindle strip below it
    s.box(-3.11,-2.89,-7.22,-7.0,6.4,8.75,mat='trim')
    s.box(-4.7,-1.3,-7.22,-7.0,6.55,6.78,mat='trim')
    poly_face(s,-3.0,-7.12,[(-1.65,6.78),(-1.42,6.78),(-0.1,8.15),(-0.32,8.3)],0,-1,'trim',off=0.04)
    poly_face(s,-3.0,-7.12,[(1.42,6.78),(1.65,6.78),(0.32,8.3),(0.1,8.15)],0,-1,'trim',off=0.04)
    for i in range(11):
        u=-4.55+i*0.31; s.box(u-0.035,u+0.035,-7.2,-7.08,6.05,6.55,mat='trim')
    # brackets under cutaway-bay overhang
    for u in (-5.15,-3.0,-0.85):
        poly_face(s,u,-7.08,[(-0.12,2.85),(0.12,2.85),(0.6,3.6),(0.36,3.78)],0,-1,'trim',off=0.04)
    # second kitchen porch, rear
    s.box(2.2,6.6,7.4,8.55,0,0.65,mat='trim')
    s.box(2.05,6.75,7.35,8.72,3.15,3.42,mat='roof')
    for u in (2.55,6.25): s.column(u,8.32,0.65,3.15,r=0.12,mat='trim')
    rail_u(s,2.45,4.0,8.32,0.65); rail_u(s,4.85,6.4,8.32,0.65)
    s.chimney(3.5,1.5,7.8,9.2,w=0.75,mat='roof')
    s.band(-7.5,7.5,-5.5,5.5,0.58,0.82,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 9.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
