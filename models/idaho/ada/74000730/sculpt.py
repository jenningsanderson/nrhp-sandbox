#!/usr/bin/env python3
"""Union Pacific Mainline Depot (74000730), 1701 Eastover Ter., Boise, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-29). Spanish colonial, "white stucco walls" and "orange tile roofs"; waiting room, lower office wing and campanile asymmetrical; campanile octagonal crown, obelisks, arched louvered windows, battlements; office hip roof with four dormers. Photo: tower, gabled waiting room.
MATCH: Candidate 0 named Boise Union Depot, area 1,167 m2, dist 25.0 m, long NW-SE outline with NE wing at SE end. Rejected small unnamed houses 88-154 m away. Outline includes platform/wing remainder, demoted as plinth.
Anchor = footprint ring vertex-mean (-116.21463085, 43.60204963333334), never NRHP point. Frame u at -29.8 deg from east, v 90 deg CCW from u.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="74000730"; NAME='Union Pacific Mainline Depot'; GERS="f09b45f7-de0f-4976-875e-ad4eedf01870"
ANG=-29.8; EAVE=7.5; TOTAL=27.5
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.72, 0.38, 0.2, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-116.21463085, 43.60204963333334)
FOOTPRINTS=[{'gersId': 'f09b45f7-de0f-4976-875e-ad4eedf01870', 'version': 3, 'outline': [[-116.2144496, 43.6020083], [-116.215056, 43.6022617], [-116.2151567, 43.6021356], [-116.2144255, 43.6018303], [-116.2142864, 43.602005], [-116.2144109, 43.6020569], [-116.2144496, 43.6020083]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000faa8d08ab90d5dc0d535a49b0ecd4540c0b33d7ac30d5dc0129150e916cd4540fa809b20c50d5dc0f0e082c712cd45406c7bbb25b90d5dc0f61e78c608cd454091fe4ddeb60d5dc0a583f57f0ecd4540fbd97ee8b80d5dc063ea533310cd4540faa8d08ab90d5dc0d535a49b0ecd4540",-116.21463085,43.60204963333334)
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
    plinth(s,h=0.18,mat='trim')
    s.walls(-41.0,-19.0,-11.0,2.0,0.18,4.4); s.roof_hip(-41.0,-19.0,-11.0,2.0,4.4,6.6,5.0,over=0.5)
    s.walls(-16.0,12.0,-11.0,1.0,0.18,7.5); s.roof_gable(-16.0,12.0,-11.0,1.0,7.5,10.8,axis='u',over=0.55)
    s.walls(-16.0,12.0,1.0,3.3,0.18,4.0); s.roof_shed_v(-16.0,12.0,1.0,3.3,4.45,3.95,over=0.35)
    s.walls(-16.0,12.0,-12.8,-11.0,0.18,4.0); s.roof_shed_v(-16.0,12.0,-12.8,-11.0,3.95,4.45,over=0.35)
    s.walls(13.0,20.0,-3.0,4.0,0.18,22.0)
    poly_prism(s,16.5,0.5,3.35,22.0,24.7,8,mat='wall',rot=math.pi/8)
    poly_frustum(s,16.5,0.5,3.75,0.25,24.7,27.5,8,mat='roof',rot=math.pi/8)
    s.walls(20.0,26.0,-10.0,-3.0,0.18,5.0); s.roof_gable(20.0,26.0,-10.0,-3.0,5.0,7.4,axis='v',over=0.4)
    s.walls(20.0,26.0,4.0,9.3,0.18,5.0); s.roof_gable(20.0,26.0,4.0,9.3,5.0,7.4,axis='v',over=0.4)
def openings(s):
    archop(s,16.5,4.0,2.0,0.2,3.9,0,1,mat='roof')
    archop(s,16.5,-3.0,2.0,0.2,3.9,0,-1,mat='roof')
    rose(s,16.5,4.0,0.95,16.6,0,1); rose(s,16.5,-3.0,0.95,16.6,0,-1)
    for u,v,nx,ny in ((16.5,4.0,0,1),(16.5,-3.0,0,-1),(13.0,0.5,-1,0),(20.0,0.5,1,0)):
        archop(s,u,v,1.65,18.4,21.6,nx,ny)
        archop(s,u,v,1.15,10.5,13.6,nx,ny)
    for a in (0,math.pi/2,math.pi,3*math.pi/2):
        archop(s,16.5+3.1*math.cos(a),0.5+3.1*math.sin(a),1.35,22.45,24.35,math.cos(a),math.sin(a))
    for u in (-11.0,-2.0,7.0):
        archop(s,u,3.3,2.1,0.35,3.7,0,1); archop(s,u,-12.8,2.1,0.35,3.7,0,-1)
        archop(s,u,1.0,1.55,4.9,7.15,0,1); archop(s,u,-11.0,1.55,4.9,7.15,0,-1)
    for u in (-37.0,-31.0,-25.0):
        op(s,u,2.0,1.7,0.9,3.5,0,1); op(s,u,-11.0,1.7,0.9,3.5,0,-1)
    for u in (-35.5,-26.5):
        s.dormer(u,1.6,'N',4.55,w=1.7,h=1.65,depth=1.6); s.dormer(u,-10.6,'S',4.55,w=1.7,h=1.65,depth=1.6)
    for v in (-8.0,-5.0): op(s,26.0,v,1.3,1.0,3.4,1,0)
    for v in (5.5,8.0): op(s,26.0,v,1.3,1.0,3.4,1,0)
def details(s):
    s.band(-16.0,12.0,-11.0,1.0,0.18,1.2,mat='trim'); s.band(13.0,20.0,-3.0,4.0,0.18,1.2,mat='trim')
    slab_ring(s,13.0,20.0,-3.0,4.0,21.55,22.05,mat='trim',proj=0.42)
    for u in (13.25,19.75):
        for v in (-2.75,3.75):
            s.cyl(u,v,0.34,22.0,23.9,mat='wall',seg=8); s.cone(u,v,0.46,23.9,24.9,mat='roof',seg=8)
    for i in range(8):
        a=math.pi/8+i*math.pi/4
        s.box(16.5+3.35*math.cos(a)-0.3,16.5+3.35*math.cos(a)+0.3,0.5+3.35*math.sin(a)-0.3,0.5+3.35*math.sin(a)+0.3,24.45,25.05,mat='trim')
    slab_ring(s,-41.0,-19.0,-11.0,2.0,4.12,4.42,mat='trim',proj=0.36)
    slab_ring(s,-16.0,12.0,-11.0,1.0,7.18,7.52,mat='trim',proj=0.4)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 27.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
