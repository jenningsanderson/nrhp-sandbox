#!/usr/bin/env python3
"""Eagle Adventist Schoolhouse (80001288), NW of Eagle, Eagle, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-29). Frame clapboard former Adventist school facing east; ell-shaped main body, side-facing gables on long lateral wing, forward gable on short southeast ell, shed-roofed intersection with main entrance, hip-roofed enclosed belfry, north enclosed porch, shed dormers, half-hexagonal east bay. Photo from northeast.
MATCH: Candidate 0 dist 29.3 m, area 528 m2 complex outline SW of Ballantyne/Floating Feather; ell school inset on demoted plinth remainder (later additions). Rejected candidate 1 (643 m2, 39.6 m, larger complex north).
Anchor = footprint ring vertex-mean (-116.37200864285714, 43.70544464285714), never NRHP point. Frame u at -70.7 deg from east, v 90 deg CCW from u.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="80001288"; NAME='Eagle Adventist Schoolhouse'; GERS="dac86967-bfbd-4956-97fb-a6e3f0e12c41"
ANG=-70.7; EAVE=4.6; TOTAL=9.8
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.37200864285714, 43.70544464285714)
FOOTPRINTS=[{'gersId': 'dac86967-bfbd-4956-97fb-a6e3f0e12c41', 'version': 2, 'outline': [[-116.37207, 43.705292], [-116.371964, 43.705319], [-116.372003, 43.705402], [-116.371969, 43.705411], [-116.371985, 43.705445], [-116.37194, 43.705456], [-116.371894, 43.705358], [-116.371817, 43.705377], [-116.371937, 43.705627], [-116.372097, 43.705587], [-116.372079, 43.705548], [-116.372137, 43.705534], [-116.372093, 43.70544], [-116.372136, 43.705429], [-116.37207, 43.705292]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000a774b0fecf175dc0b2101d0247da454085d21742ce175dc0ac1f9be447da4540e4c0abe5ce175dc03944dc9c4ada45400e881057ce175dc08c9e5be84ada454090662c9ace175dc0381092054cda4540c0046eddcd175dc02c62d8614cda454008e57d1ccd175dc069fcc22b49da454032c687d9cb175dc0e02c25cb49da454008cbd8d0cd175dc059164cfc51da4540247cef6fd0175dc0cbbdc0ac50da4540d1217024d0175dc00de198654fda45406b28b517d1175dc0a81b28f04eda45408484285fd0175dc027a5a0db4bda4540836a8313d1175dc033535a7f4bda4540a774b0fecf175dc0b2101d0247da4540",-116.37200864285714,43.70544464285714)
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
def archop(s,u,v,w,h0,h1,nx,ny,mat='accent',pointed=False,seg=False):
    for ww,mm,off,hh0,hh1 in ((w+0.24,'trim',0.045,h0-0.1,h1+0.12),(w,mat,0.07,h0,h1)):
        r=ww/2; spring=hh1-r*(1.5 if pointed else 0.5 if seg else 1.0)
        pts=[(-r,hh0),(r,hh0),(r,spring)]
        for i in range(1,8):
            a=math.pi*i/8; pts.append((r*math.cos(a),spring+(hh1-spring)*math.sin(a)))
        pts.append((-r,spring))
        poly_face(s,u,v,pts,nx,ny,mm,off=off)
    if not pointed:
        poly_face(s,u,v,[(-0.14,h1-0.28),(0.14,h1-0.28),(0.19,h1+0.3),(-0.19,h1+0.3)],nx,ny,'trim',off=0.1)
def discop(s,u,v,r,hc,nx,ny,mat='accent'):
    for rr,mm,off in ((r+0.14,'trim',0.045),(r,mat,0.07)):
        pts=[(rr*math.cos(2*math.pi*i/14),hc+rr*math.sin(2*math.pi*i/14)) for i in range(14)]
        poly_face(s,u,v,pts,nx,ny,mm,off=off)
def flat(s,u0,u1,v0,v1,eave,par=0.6):
    s.walls(u0,u1,v0,v1,eave,eave+par+0.3,mat='wall')
    cap(s,u0+0.45,u1-0.45,v0+0.45,v1-0.45,eave+par-0.4,mat='roof')
    cap(s,u0,u1,v0,v0+0.45,eave+par-0.4,mat='roof'); cap(s,u0,u1,v1-0.45,v1,eave+par-0.4,mat='roof')
    cap(s,u0,u0+0.45,v0,v1,eave+par-0.4,mat='roof'); cap(s,u1-0.45,u1,v0,v1,eave+par-0.4,mat='roof')
    slab_ring(s,u0,u1,v0,v1,eave+par+0.02,eave+par+0.3,mat='trim',proj=0.34)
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
    n=max(2,int(abs(ub-ua)/0.78))
    for i in range(n):
        u=ua+(ub-ua)*(i+0.5)/n; s.box(u-0.17,u+0.17,v-0.03,v+sgn*0.3,h,h+0.34,mat=mat)
def dentil_v(s,va,vb,u,h,sgn,mat='trim'):
    n=max(2,int(abs(vb-va)/0.78))
    for i in range(n):
        v=va+(vb-va)*(i+0.5)/n; s.box(u-0.03,u+sgn*0.3,v-0.17,v+0.17,h,h+0.34,mat=mat)
def pil_u(s,u,v,h0,h1,sgn,w=0.52,mat='trim'):
    s.box(u-w/2,u+w/2,v-0.02,v+sgn*0.24,h0,h1,mat=mat)
    s.box(u-w/2-0.12,u+w/2+0.12,v-0.02,v+sgn*0.32,h1-0.32,h1,mat=mat)
    s.box(u-w/2-0.1,u+w/2+0.1,v-0.02,v+sgn*0.3,h0,h0+0.3,mat=mat)
def pil_v(s,u,v,h0,h1,sgn,w=0.52,mat='trim'):
    s.box(u-0.02,u+sgn*0.24,v-w/2,v+w/2,h0,h1,mat=mat)
    s.box(u-0.02,u+sgn*0.32,v-w/2-0.12,v+w/2+0.12,h1-0.32,h1,mat=mat)
    s.box(u-0.02,u+sgn*0.3,v-w/2-0.1,v+w/2+0.1,h0,h0+0.3,mat=mat)
def buttress(s,u,v,nx,ny,h=5.0,mat='wall',w=0.85):
    for d,hh in ((0.9,h*0.42),(0.62,h*0.72),(0.4,h)):
        if nx: s.box(min(u,u+nx*d),max(u,u+nx*d),v-w/2,v+w/2,0,hh,mat=mat)
        else: s.box(u-w/2,u+w/2,min(v,v+ny*d),max(v,v+ny*d),0,hh,mat=mat)
def rose(s,u,v,r,hc,nx,ny):
    discop(s,u,v,r,hc,nx,ny)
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
    plinth(s,h=0.15,tight=(-14.7,11.7,-0.7,12.7))
    s.walls(-11.0,-2.0,0.0,12.0,0.15,4.6); s.roof_gable(-11.0,-2.0,0.0,12.0,4.6,8.55,axis='u',over=0.5)
    s.walls(4.0,11.0,0.0,12.0,0.15,4.6); s.roof_gable(4.0,11.0,0.0,12.0,4.6,8.55,axis='v',over=0.5)
    s.walls(-2.0,4.0,5.0,12.0,0.15,3.6); s.roof_shed_v(-2.0,4.0,5.0,12.0,4.6,3.55,over=0.4)
    s.walls(-14.0,-11.0,4.0,12.0,0.15,3.4); s.roof_shed_u(-14.0,-11.0,4.0,12.0,3.35,4.2,over=0.4)
    s.walls(-1.35,1.35,1.65,4.35,5.15,8.55)
    s.pyramid(0.0,3.0,1.65,1.65,8.55,9.8,mat='roof')
    s.box(-2.05,2.05,0.95,5.05,4.95,5.3,mat='roof')
    poly_prism(s,7.5,12.0,1.85,0.15,3.25,6,mat='wall',rot=0.0)
    poly_frustum(s,7.5,12.0,2.1,0.25,3.25,4.25,6,mat='roof',rot=0.0)
def openings(s):
    door(s,1.0,12.0,1.3,0,1,h0=0.15,h1=2.95)
    for u in (-0.6,2.6): op(s,u,12.0,0.8,1.0,2.95,0,1)
    for u in (-9.0,-6.0,-3.5,5.2,10.0): op(s,u,12.0,1.2,1.05,3.35,0,1)
    for v in (2.0,4.5,7.0,9.5): op(s,11.0,v,1.15,1.05,3.35,1,0)
    for u in (-9.5,-6.5,-3.5): op(s,u,0.0,1.15,1.05,3.35,0,-1)
    for v in (4.5,7.5): op(s,-11.0,v,1.05,5.15,6.7,-1,0)
    door(s,-12.5,12.0,1.15,0,1,h0=0.15,h1=2.85)
    for v in (6.0,9.5): op(s,-14.0,v,1.0,1.1,3.0,-1,0)
    archop(s,0.0,4.35,1.15,5.95,8.3,0,1); archop(s,0.0,1.65,1.15,5.95,8.3,0,-1)
    archop(s,-1.35,3.0,1.15,5.95,8.3,-1,0); archop(s,1.35,3.0,1.15,5.95,8.3,1,0)
    op(s,7.5,13.62,1.25,1.0,2.85,0,1)
    s.dormer(-6.5,10.2,'N',4.45,w=3.2,h=1.3,depth=2.1)
    s.dormer(7.5,0.4,'S',4.45,w=2.6,h=1.25,depth=2.0)
def details(s):
    s.band(-11.0,11.0,0.0,12.0,0.15,0.7,mat='trim')
    slab_ring(s,-1.35,1.35,1.65,4.35,8.25,8.58,mat='trim',proj=0.3)
    steps_at(s,1.0,12.0,0,1,w=2.2,top=0.4)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 9.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
