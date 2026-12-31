#!/usr/bin/env python3
"""St. Mary's Catholic Church (82000246), State and 26th Sts., Boise
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-33). Neo-Gothic red clinker brick church, gable-roofed long front-to-back ridge, 51ft4in facing State and 105ft2in back along Twenty-sixth, elongated raked eaves to low sidewalls, entrances in small gabled side porches near front corners, rear porch-ells, nave seven bays with square concrete-capped buttresses, triple narrow stained-glass windows per bay, front three large lancet windows and oculus, stylized metal steeple far back; rectory north, two-story brick, low hipped roof, centred stucco half-timber second-story bay over entrance. Photos: church from south, rectory from southwest.
MATCH: Point-in 15e10498 named Saint Mary Catholic Church score112.5 area1422m2 merges church+rectory+link (documented church alone 15.6x32.0m=500m2); school candidate 327247f2 rejected (separate St Mary's Catholic School). Church and rectory inset at documented size on demoted plinth. Hence too-big.
Anchor = footprint ring vertex-mean (-116.22181198181819, 43.631615904545455), never NRHP point (-116.22186162199995, 43.63143591000005). Frame u at -41.4 deg from east.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default. Stage-5 fix: seven bays of triple lancets, full buttresses with concrete caps, oculus disc, slender louvered steeple, rectory outset half-timber bay, inset quiet plinth."""
import math, sys
from pathlib import Path
REF="82000246"; NAME="St. Mary's Catholic Church"; GERS="15e10498-f2c7-48f5-9bcf-246fa4d947be"
ANG=-41.4; EAVE=4.6; TOTAL=13.5
WALL=[0.54, 0.3, 0.22, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.20, 0.28, 0.36, 1]; TEXTURE="brick"
ANCHOR=(-116.22181198181819, 43.631615904545455)
FOOTPRINTS=[{'gersId': '15e10498-f2c7-48f5-9bcf-246fa4d947be', 'version': 2, 'outline': [[-116.222094, 43.6318], [-116.222027, 43.631757], [-116.2221701, 43.6316401], [-116.2218956, 43.6314634], [-116.2219105, 43.6314513], [-116.2219304, 43.631435], [-116.2217808, 43.6313387], [-116.2217452, 43.631368], [-116.2217548, 43.631374], [-116.221553, 43.6315396], [-116.2215435, 43.6315335], [-116.221527, 43.631547], [-116.2215173, 43.6315557], [-116.2216572, 43.6316565], [-116.221675, 43.631642], [-116.2217035, 43.6316602], [-116.221674, 43.6316843], [-116.221884, 43.6318191], [-116.2219101, 43.6317977], [-116.2219404, 43.6318172], [-116.221948, 43.631811], [-116.2220222, 43.6318586], [-116.222094, 43.6318]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000017000000d2a8c0c9360e5dc070ce88d2ded045400ef5bbb0350e5dc07102d369ddd045408a69f008380e5dc0cc2b3295d9d0454015489a89330e5dc07ccfedcad3d04540e60819c8330e5dc023426d65d3d045403f7f901b340e5dc05f46b1dcd2d045405eb818a8310e5dc07e99deb4cfd04540e182c712310e5dc0d7dea7aad0d04540c96e0b3b310e5dc0b9c5fcdcd0d045402a55a2ec2d0e5dc08110244ad6d045400cc9c9c42d0e5dc00a6af816d6d04540950b957f2d0e5dc086713788d6d04540e3bfe5562d0e5dc01b8d32d1d6d04540113baea12f0e5dc025e7c41edad04540d0d556ec2f0e5dc0d86322a5d9d04540297ae063300e5dc0a897ce3ddad04540e71725e82f0e5dc0c6f2f807dbd045405de0f258330e5dc07cbec172dfd04540bc896bc6330e5dc011983dbfded0454050ea8145340e5dc07086d162dfd04540685a6265340e5dc06420cf2edfd045401aff999c350e5dc022591bbee0d04540d2a8c0c9360e5dc070ce88d2ded04540",-116.22181198181819,43.631615904545455)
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
    _raw=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
    _cx=sum(p[0] for p in _raw)/len(_raw); _cy=sum(p[1] for p in _raw)/len(_raw)
    _fp=[(_cx+(x-_cx)*0.9,_cy+(y-_cy)*0.9) for x,y in _raw]  # inset plinth (stage-5)
    pts=[]
    for i in range(len(_fp)):
        a,b=_fp[i],_fp[(i+1)%len(_fp)]; n=max(1,math.ceil(math.hypot(b[0]-a[0],b[1]-a[1])/1.2))
        for j in range(n): pts.append((a[0]+(b[0]-a[0])*j/n,a[1]+(b[1]-a[1])*j/n))
    s.prism(pts,0,0.22,mat='trim')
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
                s.B.g.quad('trim',P(s.T(xa,ya),0.22),P(s.T(xb,ya),0.22),P(s.T(xb,yb),0.22),P(s.T(xa,yb),0.22),normal=[0,1,0])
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

def group_u(s,cu,v,ny,n,w,h0,h1,gap=0.22):
    tot=n*w+(n-1)*gap
    for i in range(n): op(s,cu-tot/2+w/2+i*(w+gap),v,w,h0,h1,0,ny)
def group_v(s,u,cv,nx,n,w,h0,h1,gap=0.22):
    tot=n*w+(n-1)*gap
    for i in range(n): op(s,u,cv-tot/2+w/2+i*(w+gap),w,h0,h1,nx,0)
def arch_u(s,cu,v,ny,w,h0,h1,mat='accent'):
    r=w/2; spring=h1-r
    for ww,mm,off in ((w+0.26,'trim',0.05),(w,mat,0.075)):
        rr=ww/2; sp=h1-rr
        pts=[(-rr,h0),(rr,h0),(rr,sp)]+[(rr*math.cos(math.pi*i/8),sp+rr*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-rr,sp)]
        poly_face(s,cu,v,pts,0,ny,mm,off=off)
def arch_v(s,u,cv,nx,w,h0,h1,mat='accent'):
    for ww,mm,off in ((w+0.26,'trim',0.05),(w,mat,0.075)):
        rr=ww/2; sp=h1-rr
        pts=[(-rr,h0),(rr,h0),(rr,sp)]+[(rr*math.cos(math.pi*i/8),sp+rr*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-rr,sp)]
        poly_face(s,u,cv,pts,nx,0,mm,off=off)
def disc_v(s,u,cv,nx,r,hc):
    for rr,mm,off in ((r+0.16,'trim',0.05),(r,'accent',0.075)):
        pts=[(rr*math.cos(2*math.pi*i/16),hc+rr*math.sin(2*math.pi*i/16)) for i in range(16)]
        poly_face(s,u,cv,pts,nx,0,mm,off=off)
    poly_face(s,u,cv,[(-0.04,hc-r),(0.04,hc-r),(0.04,hc+r),(-0.04,hc+r)],nx,0,'trim',off=0.09)
    poly_face(s,u,cv,[(-r,hc-0.04),(r,hc-0.04),(r,hc+0.04),(-r,hc+0.04)],nx,0,'trim',off=0.09)
def timber_u(s,u0,u1,v,ny,h0,h1):
    for u in [u0+(u1-u0)*i/6 for i in range(7)]:
        poly_face(s,u,v,[(-0.07,h0),(0.07,h0),(0.07,h1),(-0.07,h1)],0,ny,'roof',off=0.055)
    n=max(1,int((u1-u0)/2.0)); seg=(u1-u0)/n; hm=(h0+h1)/2
    for i in range(n):
        poly_face(s,u0+seg*(i+0.5),v,[(-seg/2,hm-0.07),(seg/2,hm-0.07),(seg/2,hm+0.07),(-seg/2,hm+0.07)],0,ny,'roof',off=0.055)
def massing(s):
    plinth(s)  # inset, quiet, clipped (see plinth)
    s.walls(-21.0,11.0,-7.8,7.8,0.22,4.6)
    s.roof_gable(-21.0,11.0,-7.8,7.8,4.6,10.9,axis='u',over=0.3)
    for v0,v1 in [(-10.2,-7.8),(7.8,10.2)]:
        s.walls(-19.5,-16.0,v0,v1,0.22,3.4)
        s.roof_gable(-19.5,-16.0,v0,v1,3.4,5.4,axis='v',over=0.18)
        s.walls(7.5,11.0,v0,v1,0.22,3.4)
        s.roof_gable(7.5,11.0,v0,v1,3.4,5.4,axis='v',over=0.18)
    s.walls(9.0,21.5,-19.5,-8.0,0.22,7.2)
    s.roof_hip(9.0,21.5,-19.5,-8.0,7.2,9.6,inset=4.0,over=0.35)
    # rectory centred bay, outset, cream stucco upper
    s.walls(13.1,17.4,-20.5,-19.5,0.22,3.6,mat='wall')
    s.walls(13.1,17.4,-20.5,-19.5,3.6,7.0,mat='trim')
    s.box(12.9,17.6,-20.7,-19.4,7.0,7.3,mat='roof')
def openings(s):
    # seven nave bays, triple narrow lancets each side
    for cu in (-15,-11,-7,-3,1,5,9):
        for dv in (-0.85,0,0.85):
            arch_u(s,cu+dv,-7.8,-1,0.62,1.55,4.35)
            arch_u(s,cu+dv,7.8,1,0.62,1.55,4.35)
    for v,w,h1 in [(-3.4,1.25,7.8),(0,1.65,9.1),(3.4,1.25,7.8)]:
        arch_v(s,-21.0,v,-1,w,1.6,h1)
    disc_v(s,-21.0,0,-1,0.72,9.7)
    group_v(s,11.0,0,1,3,0.9,2.2,6.8,gap=0.35)
    arch_u(s,-17.75,-10.2,-1,1.15,0.3,3.0,mat='roof')
    arch_u(s,-17.75,10.2,1,1.15,0.3,3.0,mat='roof')
    for v0,ny in ((-10.2,-1),(10.2,1)):
        op(s,9.25,v0,1.1,1.5,3.0,0,ny)
    # rectory all elevations incl. rear
    for h0,h1 in [(1.2,3.2),(4.4,6.6)]:
        row_u(s,[11.0,19.5],-19.5,-1,1.15,h0,h1)
        row_u(s,[11.5,15.25,19],-8.0,1,1.15,h0,h1)
        row_v(s,[-17,-13,-10],21.5,1,1.15,h0,h1)
        row_v(s,[-16,-11],9.0,-1,1.15,h0,h1)
    arch_u(s,15.25,-20.5,-1,1.45,0.3,3.3,mat='roof')
    group_u(s,15.25,-20.5,-1,3,0.85,4.35,6.55,gap=0.25)
def details(s):
    # square concrete-capped buttresses between the seven bays
    for u in (-17,-13,-9,-5,-1,3,7,11):
        for v in (-8.25,8.25):
            s.box(u-0.48,u+0.48,v-0.48,v+0.48,0.22,4.85,mat='wall')
            s.box(u-0.58,u+0.58,v-0.58,v+0.58,4.85,5.25,mat='trim')
            s.box(u-0.34,u+0.34,v-0.34,v+0.34,5.25,5.65,mat='trim')
    # stylized metal steeple far back: slender, louvered, capped at total
    s.box(6.45,7.75,-0.65,0.65,9.9,12.15,mat='roof')
    for nx in (-1,1): op(s,6.45 if nx<0 else 7.75,0,0.65,11.0,11.95,nx,0)
    op(s,7.1,-0.65,0.65,11.0,11.95,0,-1); op(s,7.1,0.65,0.65,11.0,11.95,0,1)
    s.pyramid(7.1,0,0.92,0.92,12.15,13.5)
    s.box(-21.14,-20.86,-0.11,0.11,10.85,11.75,mat='trim')
    s.box(-21.14,-20.86,-0.42,0.42,11.32,11.49,mat='trim')
    timber_u(s,13.1,17.4,-20.5,-1,3.6,7.0)
    s.box(13.4,17.1,-21.35,-20.5,0.22,0.75,mat='trim')
    s.box(14.35,16.15,-21.9,-21.35,0,0.42,mat='trim')
    s.band(-21.0,11.0,-7.8,7.8,4.35,4.62,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 13.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
