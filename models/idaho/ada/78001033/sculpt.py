#!/usr/bin/env python3
"""Idaho Building (78001033), Bannock and 8th Sts., Boise, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-29). Six-story brick Second Renaissance Revival Idaho Building; stone first story, each side seven bays with paired double-hung sash in upper bays, corner bays single; ornate sixth story, modillion brackets and denticulated cornice. Photo front/side from northwest.
MATCH: Candidate 0 named Idaho Building, dist 1.5 m, area 1,100 m2, notched light-court outline at Bannock/8th. Rejected Bannock/Fidelity/Hoff buildings.
Anchor = footprint ring vertex-mean (-116.2019409888889, 43.616744133333334), never NRHP point. Frame u at 56.2 deg from east, v 90 deg CCW from u.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="78001033"; NAME='Idaho Building'; GERS="09711805-d814-4854-8345-31b78a53acd0"
ANG=56.2; EAVE=21.0; TOTAL=21.9
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.2019409888889, 43.616744133333334)
FOOTPRINTS=[{'gersId': '09711805-d814-4854-8345-31b78a53acd0', 'version': 1, 'outline': [[-116.2016667, 43.6168395], [-116.2020196, 43.6170096], [-116.2022796, 43.6167268], [-116.2019839, 43.6165843], [-116.2019326, 43.6165596], [-116.201836, 43.6166646], [-116.2020245, 43.6167555], [-116.2019602, 43.6168255], [-116.2017658, 43.6167318], [-116.2016667, 43.6168395]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000a0000004e4c721be80c5dc0c4b0c398f4ce4540aac99de3ed0c5dc0b6a8aa2bface454078a92226f20c5dc08b485ee7f0ce45406334e14ded0c5dc010ddfd3becce4540c33fb676ec0c5dc07604cb6cebce4540f3c98ae1ea0c5dc0ebcc98ddeece4540681f2bf8ed0c5dc066101fd8f1ce4540fe8579eaec0c5dc05feb5223f4ce4540e21c1abbe90c5dc09cb34f11f1ce45404e4c721be80c5dc0c4b0c398f4ce4540",-116.2019409888889,43.616744133333334)
T,_th=uv_transform(ANG)

def op(s,u,v,w,h0,h1,nx,ny,mat="accent",lintel=True):
    du,dv=-ny,nx; o=0.07
    _fw=w+0.2; _fo=0.045
    _fp=[(u-du*_fw/2+nx*_fo,v-dv*_fw/2+ny*_fo,h0-0.1),(u+du*_fw/2+nx*_fo,v+dv*_fw/2+ny*_fo,h0-0.1),
         (u+du*_fw/2+nx*_fo,v+dv*_fw/2+ny*_fo,h1+0.1),(u-du*_fw/2+nx*_fo,v-dv*_fw/2+ny*_fo,h1+0.1)]
    s.B.g.quad('trim',*[P(s.T(a,b),h) for a,b,h in _fp],normal=[nx,0,-ny])
    pts=[(u-du*w/2+nx*o,v-dv*w/2+ny*o,h0),(u+du*w/2+nx*o,v+dv*w/2+ny*o,h0),
         (u+du*w/2+nx*o,v+dv*w/2+ny*o,h1),(u-du*w/2+nx*o,v-dv*w/2+ny*o,h1)]
    s.B.g.quad(mat,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
    if mat=="accent" and h1-h0>1.2:
        _bars=[(-w/2,w/2,(h0+h1)/2-0.045,(h0+h1)/2+0.045)]
        if w>=1.5: _bars.append((-0.045,0.045,h0,h1))
        for _a,_b,_c,_d in _bars:
            _bp=[(u+du*_a+nx*0.088,v+dv*_a+ny*0.088,_c),(u+du*_b+nx*0.088,v+dv*_b+ny*0.088,_c),
                 (u+du*_b+nx*0.088,v+dv*_b+ny*0.088,_d),(u+du*_a+nx*0.088,v+dv*_a+ny*0.088,_d)]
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
def plinth(s,h=0.2,mat='roof',tight=None):
    if tight is not None:
        # tight plinth clipped to the footprint outline: grid cells kept only
        # when every corner lies inside the outline (never overshoots it)
        u0,u1,v0,v1=tight
        def _inside(x,y):
            c=False
            for i in range(len(PTS)):
                a,b=PTS[i],PTS[(i+1)%len(PTS)]
                if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
            return c
        step=1.05; cells=set()
        nu=max(1,int((u1-u0)/step)); nv=max(1,int((v1-v0)/step))
        for i in range(nu):
            for j in range(nv):
                xa,xb=u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu
                ya,yb=v0+(v1-v0)*j/nv,v0+(v1-v0)*(j+1)/nv
                if all(_inside(*s.T(x,y)) for x,y in ((xa,ya),(xb,ya),(xb,yb),(xa,yb))):
                    cells.add((i,j))
        for i,j in cells:
            xa,xb=u0+(u1-u0)*i/nu,u0+(u1-u0)*(i+1)/nu
            ya,yb=v0+(v1-v0)*j/nv,v0+(v1-v0)*(j+1)/nv
            cap(s,xa,xb,ya,yb,h,mat=mat)
            if (i,j-1) not in cells: s.seg((xb,ya),(xa,ya),0,h,mat)
            if (i,j+1) not in cells: s.seg((xa,yb),(xb,yb),0,h,mat)
            if (i+1,j) not in cells: s.seg((xb,ya),(xb,yb),0,h,mat)
            if (i-1,j) not in cells: s.seg((xa,yb),(xa,ya),0,h,mat)
        return
    _fp=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
    pts=[]
    for i in range(len(_fp)):
        a,b=_fp[i],_fp[(i+1)%len(_fp)]; n=max(1,math.ceil(math.hypot(b[0]-a[0],b[1]-a[1])/1.2))
        for j in range(n): pts.append((a[0]+(b[0]-a[0])*j/n,a[1]+(b[1]-a[1])*j/n))
    s.prism(pts,0,h,mat=mat)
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
                s.B.g.quad(mat,P(s.T(xa,ya),h),P(s.T(xb,ya),h),P(s.T(xb,yb),h),P(s.T(xa,yb),h),normal=[0,1,0])
def gambrel_u(s,u0,u1,v0,v1,eave,mid,ridge,gable='wall',clip=0.0):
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
    vm=(v0+v1)/2; hc=eave+0.62*(ridge-eave); k=0.62*(v1-v0)/2
    s.B.roof_quad("roof",(s.T(u0-0.35,v0-0.35),eave),(s.T(u1+0.35,v0-0.35),eave),(s.T(u1-clip,vm),ridge),(s.T(u0+clip,vm),ridge))
    s.B.roof_quad("roof",(s.T(u1+0.35,v1+0.35),eave),(s.T(u0-0.35,v1+0.35),eave),(s.T(u0+clip,vm),ridge),(s.T(u1-clip,vm),ridge))
    for u,sgn in ((u0,-1),(u1,1)):
        pts=[(v0,eave),(v1,eave),(v1-k,hc),(v0+k,hc)]; cen=(vm,(eave+hc)/2)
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
        pts=[(u0,eave),(u1,eave),(u1-k,hc),(u0+k,hc)]; cen=(um,(eave+hc)/2)
        for i in range(4):
            a,b=pts[i],pts[(i+1)%4]
            s.B.g.triangle(gable,P(s.T(cen[0],v),cen[1]),P(s.T(a[0],v),a[1]),P(s.T(b[0],v),b[1]),normal=[0,0,-sgn])
        s.B.g.triangle("roof",P(s.T(u0+k,v),hc),P(s.T(u1-k,v),hc),P(s.T(um,v-sgn*clip),ridge))
        s.B.g.triangle("roof",P(s.T(u0,v),eave),P(s.T(u0+k,v),hc),P(s.T(um,v-sgn*clip),ridge))
        s.B.g.triangle("roof",P(s.T(u1,v),eave),P(s.T(um,v-sgn*clip),ridge),P(s.T(u1-k,v),hc))
def poly_face(s,u,v,pts,nx,ny,mat,off=0.07):
    du,dv=-ny,nx
    pp=[(u+du*a+nx*off,v+dv*a+ny*off,h) for a,h in pts]
    cen=(sum(p[0] for p in pp)/len(pp),sum(p[1] for p in pp)/len(pp),sum(p[2] for p in pp)/len(pp))
    for i in range(len(pp)):
        a,b=pp[i],pp[(i+1)%len(pp)]
        s.B.g.triangle(mat,P(s.T(cen[0],cen[1]),cen[2]),P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]),normal=[nx,0,-ny])
def half_arch(s,u,v,r,hbase,nx,ny):
    for rr,mat,off in ((r+0.13,'trim',0.055),(r,'wall',0.075)):
        pts=[(-rr+2*rr*i/10,hbase+rr*math.sin(math.pi*i/10)) for i in range(11)]
        poly_face(s,u,v,pts,nx,ny,mat,off=off)
def archop(s,u,v,w,h0,h1,nx,ny,mat='accent',pointed=False,seg=False,off=0.0):
    for ww,mm,off,hh0,hh1 in ((w+0.24,'trim',0.045+off,h0-0.1,h1+0.12),(w,mat,0.07+off,h0,h1)):
        r=ww/2; spring=hh1-r*(1.5 if pointed else 0.5 if seg else 1.0)
        pts=[(-r,hh0),(r,hh0),(r,spring)]
        for i in range(1,8):
            a=math.pi*i/8; pts.append((r*math.cos(a),spring+(hh1-spring)*math.sin(a)))
        pts.append((-r,spring))
        poly_face(s,u,v,pts,nx,ny,mm,off=off)
    if not pointed:
        poly_face(s,u,v,[(-0.12,h1-0.24),(0.12,h1-0.24),(0.16,h1+0.1),(-0.16,h1+0.1)],nx,ny,'trim',off=0.1+off)
    if mat=='accent' and w>=1.6:
        poly_face(s,u,v,[(-0.05,h0),(0.05,h0),(0.05,h1-0.35),(-0.05,h1-0.35)],nx,ny,'trim',off=0.095+off)
def discop(s,u,v,r,hc,nx,ny,mat='accent'):
    for rr,mm,off in ((r+0.14,'trim',0.045),(r,mat,0.07)):
        pts=[(rr*math.cos(2*math.pi*i/14),hc+rr*math.sin(2*math.pi*i/14)) for i in range(14)]
        poly_face(s,u,v,pts,nx,ny,mm,off=off)
def flat(s,u0,u1,v0,v1,eave,par=0.6):
    s.walls(u0,u1,v0,v1,eave,eave+par+0.3,mat='wall')
    cap(s,u0+0.45,u1-0.45,v0+0.45,v1-0.45,eave+par-0.4,mat='roof')
    cap(s,u0,u1,v0,v0+0.45,eave+par-0.4,mat='roof'); cap(s,u0,u1,v1-0.45,v1,eave+par-0.4,mat='roof')
    cap(s,u0,u0+0.45,v0,v1,eave+par-0.4,mat='roof'); cap(s,u1-0.45,u1,v0,v1,eave+par-0.4,mat='roof')
    slab_ring(s,u0,u1,v0,v1,eave+par+0.02,eave+par+0.3,mat='trim',proj=0.46)
    s.band(u0,u1,v0,v1,eave-0.34,eave,mat='trim')
def cross(s,u,v,h,scale=1.0):
    s.box(u-0.05*scale,u+0.05*scale,v-0.05*scale,v+0.05*scale,h,h+0.95*scale,mat='trim')
    s.box(u-0.05*scale,u+0.05*scale,v-0.32*scale,v+0.32*scale,h+0.58*scale,h+0.68*scale,mat='trim')
    s.box(u-0.32*scale,u+0.32*scale,v-0.05*scale,v+0.05*scale,h+0.58*scale,h+0.68*scale,mat='trim')
def _panelize(s):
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
        g.triangle=_tri
        try:
            for i in range(n):
                for j in range(m):
                    _quad(mat,pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1),u/n,v/m,normal)
        finally:
            g.triangle=tri
    g.triangle=tri; g.quad=quad
    _win=s.win
    def win(seg,t,w,h0,h1,kind="rect",mat="accent"):
        if kind!="rect": return _win(seg,t,w,h0,h1,kind,mat)
        a,b=seg; cu=a[0]+(b[0]-a[0])*t; cv=a[1]+(b[1]-a[1])*t
        dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy) or 1; nx,ny=dy/L,-dx/L
        if cu*nx+cv*ny<0: nx,ny=-nx,-ny
        op(s,cu,cv,w,h0,h1,nx,ny,mat=mat)
    s.win=win
    def shed_v(u0,u1,v0,v1,h0,h1,over=0.25,mat="roof"):
        s.B.roof_quad(mat,(s.T(u0-over,v0-over),h0),(s.T(u1+over,v0-over),h0),(s.T(u1+over,v1+over),h1),(s.T(u0-over,v1+over),h1))
        for u in (u0,u1):
            s.B.g.triangle("wall",P(s.T(u,v0),h0),P(s.T(u,v1),h1),P(s.T(u,v1 if h1>h0 else v0),min(h0,h1)))
    def shed_u(u0,u1,v0,v1,h0,h1,over=0.25,mat="roof"):
        s.B.roof_quad(mat,(s.T(u0-over,v1+over),h0),(s.T(u0-over,v0-over),h0),(s.T(u1+over,v0-over),h1),(s.T(u1+over,v1+over),h1))
        for v in (v0,v1):
            s.B.g.triangle("wall",P(s.T(u0,v),h0),P(s.T(u1,v),h1),P(s.T(u1 if h1>h0 else u0,v),min(h0,h1)))
    s.roof_shed_v=shed_v; s.roof_shed_u=shed_u

# --- stage-5 primitives (explicit dimensions in massing/openings/details) ---
def slab_ring(s,u0,u1,v0,v1,h0,h1,mat='trim',proj=0.3):
    def seg(a,b,fix,axis,sgn):
        n=max(1,int(abs(b-a)/1.1)+1)
        for i in range(n):
            x,y=a+(b-a)*i/n,a+(b-a)*(i+1)/n
            if axis=='u': s.box(x,y,fix-proj if sgn<0 else fix-0.08,fix+0.08 if sgn<0 else fix+proj,h0,h1,mat=mat)
            else: s.box(fix-proj if sgn<0 else fix-0.08,fix+0.08 if sgn<0 else fix+proj,x,y,h0,h1,mat=mat)
    seg(u0,u1,v0,'u',-1); seg(u0,u1,v1,'u',1); seg(v0,v1,u0,'v',-1); seg(v0,v1,u1,'v',1)
def dentil_u(s,ua,ub,v,h,sgn,mat='trim'):
    n=max(2,int(abs(ub-ua)/0.66))
    for i in range(n):
        u=ua+(ub-ua)*(i+0.5)/n; s.box(u-0.19,u+0.19,v-0.03,v+sgn*0.44,h,h+0.44,mat=mat)
def dentil_v(s,va,vb,u,h,sgn,mat='trim'):
    n=max(2,int(abs(vb-va)/0.66))
    for i in range(n):
        v=va+(vb-va)*(i+0.5)/n; s.box(u-0.03,u+sgn*0.44,v-0.19,v+0.19,h,h+0.44,mat=mat)
def pil_u(s,u,v,h0,h1,sgn,w=0.52,mat='trim'):
    s.box(u-w/2,u+w/2,v-0.02,v+sgn*0.34,h0,h1,mat=mat)
    s.box(u-w/2-0.12,u+w/2+0.12,v-0.02,v+sgn*0.32,h1-0.32,h1,mat=mat)
    s.box(u-w/2-0.1,u+w/2+0.1,v-0.02,v+sgn*0.3,h0,h0+0.3,mat=mat)
def pil_v(s,u,v,h0,h1,sgn,w=0.52,mat='trim'):
    s.box(u-0.02,u+sgn*0.34,v-w/2,v+w/2,h0,h1,mat=mat)
    s.box(u-0.02,u+sgn*0.32,v-w/2-0.12,v+w/2+0.12,h1-0.32,h1,mat=mat)
    s.box(u-0.02,u+sgn*0.3,v-w/2-0.1,v+w/2+0.1,h0,h0+0.3,mat=mat)
def buttress(s,u,v,nx,ny,h=5.0,mat='wall',w=0.85):
    for d,hh in ((0.9,h*0.42),(0.62,h*0.72),(0.4,h)):
        if nx: s.box(min(u,u+nx*d),max(u,u+nx*d),v-w/2,v+w/2,0,hh,mat=mat)
        else: s.box(u-w/2,u+w/2,min(v,v+ny*d),max(v,v+ny*d),0,hh,mat=mat)
def rose(s,u,v,r,hc,nx,ny):
    discop(s,u,v,r,hc,nx,ny)
    for k in range(6):
        a=k*math.pi/3; ca,sa=math.cos(a),math.sin(a)
        pts=[(ca*r*0.26-sa*0.08,hc+sa*r*0.26+ca*0.08),(ca*r*0.94-sa*0.08,hc+sa*r*0.94+ca*0.08),
             (ca*r*0.94+sa*0.08,hc+sa*r*0.94-ca*0.08),(ca*r*0.26+sa*0.08,hc+sa*r*0.26-ca*0.08)]
        poly_face(s,u,v,pts,nx,ny,'trim',off=0.11)
    discop(s,u,v,r*0.3,hc,nx,ny,mat='trim')
def steps_at(s,u,v,nx,ny,w=2.4,top=0.9,mat='trim'):
    for i in range(3):
        d0,d1=0.34*i,0.34*(i+1); hh=top*(3-i)/3
        if nx: s.box(min(u+nx*d0,u+nx*d1),max(u+nx*d0,u+nx*d1),v-w/2,v+w/2,0,hh,mat=mat)
        else: s.box(u-w/2,u+w/2,min(v+ny*d0,v+ny*d1),max(v+ny*d0,v+ny*d1),0,hh,mat=mat)
def poly_pts(cu,cv,r,n,rot=0.0):
    return [(cu+r*math.cos(rot+2*math.pi*i/n),cv+r*math.sin(rot+2*math.pi*i/n)) for i in range(n)]
def poly_prism(s,cu,cv,r,h0,h1,n,mat='wall',rot=0.0):
    pts=poly_pts(cu,cv,r,n,rot); s.prism(pts,h0,h1,mat=mat,cap=mat)
def poly_frustum(s,cu,cv,r0,r1,h0,h1,n,mat='roof',rot=0.0):
    a=poly_pts(cu,cv,r0,n,rot); b=poly_pts(cu,cv,r1,n,rot)
    for i in range(n):
        j=(i+1)%n
        s.B.roof_quad(mat,(s.T(*a[i]),h0),(s.T(*a[j]),h0),(s.T(*b[j]),h1),(s.T(*b[i]),h1))
    if r1>0.05:
        for i in range(n):
            j=(i+1)%n
            s.B.g.triangle(mat,P(s.T(cu,cv),h1),P(s.T(*b[i]),h1),P(s.T(*b[j]),h1))
def balustrade(s,u0,u1,v0,v1,h,mat='trim'):
    slab_ring(s,u0,u1,v0,v1,h+0.62,h+0.82,mat=mat,proj=0.16)
    slab_ring(s,u0,u1,v0,v1,h,h+0.16,mat=mat,proj=0.16)
    for ua,ub,v in ((u0,u1,v0),(u0,u1,v1)):
        n=max(2,int(abs(ub-ua)/0.62))
        for i in range(n+1):
            u=ua+(ub-ua)*i/n; s.box(u-0.07,u+0.07,v-0.07,v+0.07,h+0.14,h+0.64,mat=mat)
    for va,vb,u in ((v0,v1,u0),(v0,v1,u1)):
        n=max(2,int(abs(vb-va)/0.62))
        for i in range(n+1):
            v=va+(vb-va)*i/n; s.box(u-0.07,u+0.07,v-0.07,v+0.07,h+0.14,h+0.64,mat=mat)

def massing(s):
    plinth(s,h=0.18)
    s.walls(-16.8,21.1,6.3,21.6,0.18,21.0); s.walls(6.6,21.1,-12.5,6.3,0.18,21.0); s.walls(-16.8,-2.7,-11.9,6.3,0.18,21.0)
    flat(s,-16.8,21.1,6.3,21.6,21.0,par=0.3); flat(s,6.6,21.1,-12.5,6.3,21.0,par=0.3); flat(s,-16.8,-2.7,-11.9,6.3,21.0,par=0.3)
def openings(s):
    for v in (-9.5,-4.7,0.1,4.9,9.7,14.5,19.3):
        archop(s,-16.8,v,2.7,0.45,3.7,-1,0,seg=True)
        for h in (4.8,8.3,11.8,15.3):
            if abs(v)>17 or v<-8: op(s,-16.8,v,1.6,h,h+2.35,-1,0)
            else: op(s,-16.8,v,2.7,h,h+2.35,-1,0)
        if abs(v)>17 or v<-8: archop(s,-16.8,v,1.65,18.55,20.75,-1,0)
        else:
            for dv in (-0.9,0.9): archop(s,-16.8,v+dv,1.5,18.55,20.75,-1,0)
    for u in (-14.0,-8.5,-3.0,2.5,8.0,13.5,19.0):
        archop(s,u,21.6,2.7,0.45,3.7,0,1,seg=True)
        for h in (4.8,8.3,11.8,15.3):
            if abs(u)>17: op(s,u,21.6,1.6,h,h+2.35,0,1)
            else: op(s,u,21.6,2.7,h,h+2.35,0,1)
        if abs(u)>17: archop(s,u,21.6,1.65,18.55,20.75,0,1)
        else:
            for du in (-0.9,0.9): archop(s,u+du,21.6,1.5,18.55,20.75,0,1)
    for v in (-8.0,-2.0,4.0,10.0,16.0):
        op(s,21.1,v,2.2,0.5,3.5,1,0)
        for h in (4.8,8.3,11.8,15.3,18.6): op(s,21.1,v,1.3,h,h+2.3,1,0)
    for u in (-12.0,-7.0,10.0,15.0,19.0):
        vv=-11.9 if u<0 else -12.5
        op(s,u,vv,2.2,0.5,3.5,0,-1)
        for h in (4.8,8.3,11.8,15.3,18.6): op(s,u,vv,1.3,h,h+2.3,0,-1)
    # light-court faces
    for v in (-8.0,-2.0,3.0):
        for h in (4.8,8.3,11.8,15.3,18.6):
            op(s,-2.7,v,1.25,h,h+2.3,1,0); op(s,6.6,v,1.25,h,h+2.3,-1,0)
def details(s):
    s.band(-16.8,21.1,6.3,21.6,0.18,3.95,mat='trim')
    for h in (1.25,2.35,3.35): s.band(-16.8,21.1,6.3,21.6,h,h+0.08,mat='roof',off=0.09)
    for h in (7.65,11.15,14.65): s.band(-16.8,21.1,6.3,21.6,h,h+0.22,mat='trim')
    s.band(-16.8,21.1,6.3,21.6,17.9,18.5,mat='trim',off=0.24)
    # stage-6 banded-brick pilasters demarcating the bays (NPS text),
    # terra-cotta spandrel panels under the paired lights, ornate sixth
    # storey pilasters, and the large denticulated cornice at photo scale:
    # deep projecting slab, modillion row, dentil row, street faces only
    for v in (-7.1,-2.3,2.5,7.3,12.1,16.9):
        pil_v(s,-16.8,v,3.95,17.9,-1,w=0.9,mat='wall')
        pil_v(s,-16.8,v,18.5,20.72,-1,w=0.66,mat='trim')
    for u in (-11.25,-5.75,-0.25,5.25,10.75,16.25):
        pil_u(s,u,21.6,3.95,17.9,1,w=0.9,mat='wall')
        pil_u(s,u,21.6,18.5,20.72,1,w=0.66,mat='trim')
    for h in (4.8,8.3,11.8,15.3):
        for v in (-4.7,0.1,4.9,9.7,14.5):
            s.box(-17.0,-16.7,v-1.42,v+1.42,h-0.62,h-0.08,mat='trim')
        for u in (-14.0,-8.5,-3.0,2.5,8.0,13.5):
            s.box(u-1.42,u+1.42,21.5,21.8,h-0.62,h-0.08,mat='trim')
    for i in range(24):
        _v=-11.9+33.5*i/24; _w=-11.9+33.5*(i+1)/24
        s.box(-17.85,-16.55,_v,_w,20.78,21.38,mat='trim')
    for i in range(27):
        _u=-16.8+37.9*i/27; _w=-16.8+37.9*(i+1)/27
        s.box(_u,_w,21.35,22.65,20.78,21.38,mat='trim')
    for i in range(24):
        _v=-12.5+34.1*i/24; _w=-12.5+34.1*(i+1)/24
        s.box(20.85,22.15,_v,_w,20.78,21.38,mat='trim')
    for _a,_b,_vv in ((-16.8,-2.7,-11.9),(6.6,21.1,-12.5)):
        for i in range(10):
            _u=_a+(_b-_a)*i/10; _w=_a+(_b-_a)*(i+1)/10
            s.box(_u,_w,_vv-1.05,_vv+0.25,20.78,21.38,mat='trim')
    for v in [x*1.45-11.2 for x in range(23)]:
        s.box(-17.62,-16.72,v-0.27,v+0.27,20.16,20.8,mat='trim')
    for u in [x*1.45-16.1 for x in range(26)]:
        s.box(u-0.27,u+0.27,21.52,22.42,20.16,20.8,mat='trim')
    for v in [x*1.45-11.8 for x in range(24)]:
        s.box(21.02,21.92,v-0.27,v+0.27,20.16,20.8,mat='trim')
    dentil_v(s,-11.5,21.2,-16.8,19.78,-1); dentil_u(s,-16.4,20.7,21.6,19.78,1)
    dentil_v(s,-12.1,21.2,21.1,19.78,1)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 21.0m/total 21.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
