#!/usr/bin/env python3
"""Roosevelt School (82000236), 908 E. Jefferson St., Boise, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-32). "two-story brick and concrete flat-roofed school" "parapet roof and bands of large windows which extend across the facade on both the first and second stories" entrances at either end with segmental pediments, engaged Tuscan columns; small one-story 1946 addition. Photo view from west.
MATCH: Point-in 984a4f26 v2 score90 dist0 area1721m2; outline merges main school, addition and yard-scale appendages, so main block and east addition inset with demoted plinth.
Anchor = footprint ring vertex-mean (-116.18267303571429, 43.60974207142857), never NRHP point (-116.18274523499997, 43.60986838500003). Frame u at -30 deg from east.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default."""
import math, sys
from pathlib import Path
REF="82000236"; NAME='Roosevelt School'; GERS="984a4f26-f3d7-4400-9f0e-a2791ffe17e5"
ANG=-30; EAVE=8.0; TOTAL=9.0
WALL=[0.54, 0.32, 0.24, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.18267303571429, 43.60974207142857)
FOOTPRINTS=[{'gersId': '984a4f26-f3d7-4400-9f0e-a2791ffe17e5', 'version': 2, 'outline': [[-116.182402, 43.6097504], [-116.182432, 43.6097633], [-116.1825037, 43.6096754], [-116.1827803, 43.6097935], [-116.1827047, 43.6098863], [-116.1829143, 43.6099759], [-116.1829915, 43.6098811], [-116.1830687, 43.6099141], [-116.1831912, 43.6097638], [-116.1826252, 43.609522], [-116.1826449, 43.6094978], [-116.1825155, 43.6094425], [-116.1822733, 43.6097397], [-116.1823752, 43.6097832], [-116.182402, 43.6097504]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000662e7079ac0b5dc0895c154d0cce45409c6f44f7ac0b5dc088e64bb90cce454089b9ff23ae0b5dc07e16f0d709ce454099b624acb20b5dc01de8a1b60dce4540d5d40d6fb10b5dc0a46318c110ce4540201e2edeb40b5dc091ecb6b013ce45408bfcfa21b60b5dc06979799510ce4540f6dac765b70b5dc0446f4caa11ce45408f3a9567b90b5dc071a47dbd0cce45403b5b9b21b00b5dc0a41820d104ce4540ff113c74b00b5dc0f2fd1e0604ce4540d6e07d55ae0b5dc070253b3602ce4540c79ba15daa0b5dc0534953f30bce45407ee60709ac0b5dc03bd33a600dce4540662e7079ac0b5dc0895c154d0cce4540",-116.18267303571429,43.60974207142857)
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



def blk(s,u0,u1,v0,v1,h0,h1,mat="wall"):
    s.walls(u0,u1,v0,v1,h0,h1,mat=mat)
def flat(s,u0,u1,v0,v1,h,par=0.45):
    cap(s,u0,u1,v0,v1,h)
    s.walls(u0,u1,v0,v1,h,h+par,mat="wall")
    s.band(u0,u1,v0,v1,h+par-0.12,h+par,mat="trim",off=0.08)
def gableU(s,u0,u1,v0,v1,eave,ridge,gable="wall"):
    s.roof_gable(u0,u1,v0,v1,eave,ridge,axis="u",over=0.35,gable=gable)
def gableV(s,u0,u1,v0,v1,eave,ridge,gable="wall"):
    s.roof_gable(u0,u1,v0,v1,eave,ridge,axis="v",over=0.35,gable=gable)
def hip(s,u0,u1,v0,v1,eave,ridge,inset=None):
    if inset is None: inset=min(u1-u0,v1-v0)/2*0.92
    s.roof_hip(u0,u1,v0,v1,eave,ridge,inset,over=0.35)
def porch(s,u0,u1,v0,v1,deck,roofh,roof="shedS"):
    s.box(u0,u1,v0,v1,0,deck,mat="roof")
    if roof=="shedS": s.roof_shed_v(u0,u1,v0,v1,roofh,roofh+0.55,over=0.22)
    elif roof=="shedN": s.roof_shed_v(u0,u1,v0,v1,roofh+0.55,roofh,over=0.22)
    elif roof=="shedW": s.roof_shed_u(u0,u1,v0,v1,roofh,roofh+0.55,over=0.22)
    elif roof=="shedE": s.roof_shed_u(u0,u1,v0,v1,roofh+0.55,roofh,over=0.22)
    elif roof=="hip": hip(s,u0,u1,v0,v1,roofh,roofh+0.85)
    elif roof=="gableV": gableV(s,u0,u1,v0,v1,roofh,roofh+0.95)
    elif roof=="gableU": gableU(s,u0,u1,v0,v1,roofh,roofh+0.95)
    elif roof=="flat": flat(s,u0,u1,v0,v1,roofh,par=0.3)
def cols(s,pts,h0,h1,r=0.11):
    for u,v in pts: s.column(u,v,h0,h1,r=r,mat="trim")
def bay(s,cu,vf,w,dep,h0,h1,sgn=-1,mat="wall"):
    # beveled bay outset from front plane vf toward sgn in v
    pts=[(cu-w/2,vf),(cu-w*0.32,vf+sgn*dep),(cu+w*0.32,vf+sgn*dep),(cu+w/2,vf)]
    s.prism(pts,h0,h1,mat=mat)
    return pts
def bayU(s,uf,cv,w,dep,h0,h1,sgn=1,mat="wall"):
    pts=[(uf,cv-w/2),(uf+sgn*dep,cv-w*0.32),(uf+sgn*dep,cv+w*0.32),(uf,cv+w/2)]
    s.prism(pts,h0,h1,mat=mat)
    return pts
def turret(s,u,v,r,h0,h1,caph):
    s.cyl(u,v,r,h0,h1,mat="wall",seg=12)
    s.cone(u,v,r+0.28,h1,caph,mat="roof",seg=12)
    s.box(u-0.05,u+0.05,v-0.05,v+0.05,caph-0.05,caph+0.35,mat="trim")
def dorm(s,u,v,face,hb,w=1.3,h=1.35,dep=1.5):
    # massing only; window placed in openings()
    if face in "SN":
        sgn=1 if face=="S" else -1; v1=v+sgn*dep
        s.walls(u-w/2,u+w/2,min(v,v1),max(v,v1),hb,hb+h,sides="EW"+face)
        gableV(s,u-w/2,u+w/2,min(v,v1),max(v,v1),hb+h,hb+h+w*0.5)
    else:
        sgn=1 if face=="W" else -1; u1=u+sgn*dep
        s.walls(min(u,u1),max(u,u1),v-w/2,v+w/2,hb,hb+h,sides="NS"+face)
        gableU(s,min(u,u1),max(u,u1),v-w/2,v+w/2,hb+h,hb+h+w*0.5)
def winF(s,us,v,w,h0,h1,nx=0,ny=-1):
    for u in us: op(s,u,v,w,h0,h1,nx,ny)
def winS(s,vs,u,w,h0,h1,nx=1,ny=0):
    for v in vs: op(s,u,v,w,h0,h1,nx,ny)
def archF(s,us,v,w,h0,h1,ny=-1):
    for u in us:
        poly_face(s,u,v,[(-w/2-0.1,h0-0.08),(w/2+0.1,h0-0.08),(w/2+0.1,h1-w/2)]+[( (w/2+0.1)*math.cos(math.pi*i/8),h1-w/2+(w/2+0.1)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-w/2-0.1,h1-w/2)],0,ny,"trim",off=0.045)
        poly_face(s,u,v,[(-w/2,h0),(w/2,h0),(w/2,h1-w/2)]+[( (w/2)*math.cos(math.pi*i/8),h1-w/2+(w/2)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-w/2,h1-w/2)],0,ny,"accent",off=0.07)
def archS(s,vs,u,w,h0,h1,nx=1):
    for v in vs:
        poly_face(s,u,v,[(-w/2-0.1,h0-0.08),(w/2+0.1,h0-0.08),(w/2+0.1,h1-w/2)]+[( (w/2+0.1)*math.cos(math.pi*i/8),h1-w/2+(w/2+0.1)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-w/2-0.1,h1-w/2)],nx,0,"trim",off=0.045)
        poly_face(s,u,v,[(-w/2,h0),(w/2,h0),(w/2,h1-w/2)]+[( (w/2)*math.cos(math.pi*i/8),h1-w/2+(w/2)*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-w/2,h1-w/2)],nx,0,"accent",off=0.07)

def massing(s):
    plinth(s)
    blk(s,-32,15,-10,11,0,8.0); flat(s,-32,15,-10,11,8.0,par=0.7)
    blk(s,15,26,-19,-3,0,4.2); flat(s,15,26,-19,-3,4.2,par=0.5)
    for _u in (-28.5,11.5):
        blk(s,_u-2.5,_u-1.7,11,12.4,0,6.2); blk(s,_u+1.7,_u+2.5,11,12.4,0,6.2)

def openings(s):
    door(s,-28.5,11,1.7,0,1,h0=0.15,h1=3.1); door(s,11.5,11,1.7,0,1,h0=0.15,h1=3.1)
    op(s,-28.5,11,1.4,4.2,5.8,0,1); op(s,11.5,11,1.4,4.2,5.8,0,1)
    _b=[-23.5+3.45*i for i in range(10)]
    winF(s,_b,11,2.9,1.1,3.5,ny=1); winF(s,_b,11,2.9,4.7,7.1,ny=1)
    winF(s,[-24,-16,-8,0,8],-10,2.6,1.1,3.5); winF(s,[-24,-16,-8,0,8],-10,2.6,4.7,7.1)
    winS(s,[-6,-1,4],-32,2.4,1.1,3.5,nx=-1); winS(s,[-6,-1,4],-32,2.4,4.7,7.1,nx=-1)
    winF(s,[18,21,24],-3,1.8,1.1,3.2,ny=1)

def details(s):
    s.band(-32,15,-10,11,3.6,3.85,mat='trim',off=0.09)
    s.band(-32,15,-10,11,7.2,7.5,mat='trim',off=0.09)
    s.band(-32,15,-10,11,0.95,1.12,mat='trim',off=0.07)
    for u in (-28.5,11.5):
     s.box(u-2.8,u+2.8,11.0,12.6,6.2,6.55,mat='trim')
     half_arch(s,u,12.55,2.3,6.55,0,1)
     cols(s,[(u-2.1,12.3),(u+2.1,12.3)],0.15,6.2,r=0.19)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 9.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
