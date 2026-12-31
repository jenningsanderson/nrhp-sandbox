#!/usr/bin/env python3
"""St. John's Cathedral Block (82000245), 8th and Hays, 9th and Fort Sts., Boise
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-33). Block contains Romanesque revival stone cathedral on southeast corner; two-and-a-half-story brick/stone/stucco Bishop Glorieux house southwest, squarish 43-by-54ft block, slightly flared hipped roof, large gabled half-timbered dormers, brick first story on rusticated stone, porch on double Doric columns, corbelled brick chimney; two-story flat-roofed red brick St Joseph's School northwest, 84ft8in by 61ft8in, entrance centred facing Fort, mission-style gable; two-story concrete gymnasium northeast, eight-bay facade. Photos: Bishop house from southwest, school from southeast, gymnasium.
MATCH: Cathedral 8f21b3b3 named Cathedral of Saint John the Evangelist area1230m2 is anchor; school+gymnasium merged 81ef1603 area2214m2 and Bishop house 68750714 area417m2 modelled as the other block buildings, rejected as anchor. Hence one-of-several. Cathedral stone colour carries wall; brick school/gym in roof-tone two-tone split.
Anchor = footprint ring vertex-mean (-116.19861194285714, 43.62146950714286), never NRHP point (-116.19856234299999, 43.62164064600006). Frame u at 55.6 deg from east.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default. Stage-5 fix: cathedral rose window/triple portal/paired lancets/spire, Bishop open Doric porch and half-timbered dormers, school brick and gym cream secondary walls (no roof-material walls)."""
import math, sys
from pathlib import Path
REF="82000245"; NAME="St. John's Cathedral Block"; GERS="8f21b3b3-d99f-429e-bf06-4896c6af46fa"
ANG=55.6; EAVE=11.0; TOTAL=27.5
WALL=[0.62, 0.54, 0.44, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.20, 0.28, 0.36, 1]; TEXTURE="ashlar"
ANCHOR=(-116.19861194285714, 43.62146950714286)
FOOTPRINTS=[{'gersId': '8f21b3b3-d99f-429e-bf06-4896c6af46fa', 'version': 2, 'outline': [[-116.1987905, 43.621696], [-116.19894, 43.6215367], [-116.1987918, 43.6214635], [-116.1988235, 43.6214298], [-116.1986812, 43.6213597], [-116.1986484, 43.6213946], [-116.1984692, 43.6213062], [-116.1984954, 43.6212783], [-116.1984452, 43.6212536], [-116.1982669, 43.6214432], [-116.1984861, 43.6215512], [-116.1984609, 43.621578], [-116.1986198, 43.6216563], [-116.1986483, 43.621626], [-116.1987905, 43.621696]]}, {'gersId': '81ef1603-182e-4488-84ee-12b4fb24bc67', 'version': 2, 'outline': [[-116.1984638, 43.6220002], [-116.1987524, 43.6221474], [-116.198886, 43.6220101], [-116.1986252, 43.6218771], [-116.1986344, 43.6218676], [-116.1984137, 43.621755], [-116.1984222, 43.6217463], [-116.1984056, 43.6216863], [-116.1984467, 43.621644], [-116.1981026, 43.6214686], [-116.1978612, 43.6217168], [-116.1984484, 43.622016], [-116.1984638, 43.6220002]]}, {'gersId': '68750714-0abb-4339-80a4-a6c8b09f6a2d', 'version': 1, 'outline': [[-116.199045, 43.621519], [-116.198914, 43.621653], [-116.19891, 43.621651], [-116.198862, 43.6217], [-116.199035, 43.621789], [-116.199214, 43.621606], [-116.199045, 43.621519]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f0000005a10cafbb80c5dc0ea060abc93cf45407077d66ebb0c5dc0c3e1bb838ecf4540a1ed3d01b90c5dc02f14b01d8ccf4540488b3386b90c5dc042e1fd028bcf45401f155a31b70c5dc0b446f3b688cf4540c659c7a7b60c5dc09c74b6db89cf4540dad028b8b30c5dc0a9e628f686cf454003da0c26b40c5dc0741b1e0c86cf454015037f53b30c5dc0da42eb3c85cf454046d8a667b00c5dc02a2966738bcf45407a0d0bffb30c5dc010655efd8ecf454039c25895b30c5dc0e0f42ede8fcf4540a355d22fb60c5dc01aed026f92cf4540fcf95ba7b60c5dc0f12bd67091cf45405a10cafbb80c5dc0ea060abc93cf4540",-116.19861194285714,43.62146950714286)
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
def disc_u(s,cu,v,ny,r,hc):
    for rr,mm,off in ((r+0.16,'trim',0.05),(r,'accent',0.075)):
        pts=[(rr*math.cos(2*math.pi*i/16),hc+rr*math.sin(2*math.pi*i/16)) for i in range(16)]
        poly_face(s,cu,v,pts,0,ny,mm,off=off)
    s.box(cu-0.04,cu+0.04,v+ny*0.06-0.04,v+ny*0.06+0.04,hc-r,hc+r,mat='trim')
    # horizontal spoke as thin wall-plane polygon
    poly_face(s,cu,v,[(-r,hc-0.04),(r,hc-0.04),(r,hc+0.04),(-r,hc+0.04)],0,ny,'trim',off=0.09)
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
def timber_v(s,u,v0,v1,nx,h0,h1):
    for v in [v0+(v1-v0)*i/6 for i in range(7)]:
        poly_face(s,u,v,[(-0.07,h0),(0.07,h0),(0.07,h1),(-0.07,h1)],nx,0,'roof',off=0.055)
    n=max(1,int((v1-v0)/2.0)); seg=(v1-v0)/n; hm=(h0+h1)/2
    for i in range(n):
        poly_face(s,u,v0+seg*(i+0.5),[(-seg/2,hm-0.07),(seg/2,hm-0.07),(seg/2,hm+0.07),(-seg/2,hm+0.07)],nx,0,'roof',off=0.055)
def massing(s):
    # Cathedral nave/transept/tower; spire (not pyramid cap), height capped
    s.walls(-8.5,12.5,-19.5,25.8,0,11.0)
    s.roof_gable(-8.5,12.5,-19.5,25.8,11.0,16.5,axis='v',over=0.35)
    s.walls(-13.1,16.6,11.8,25.8,0,10.0)
    s.roof_gable(-13.1,16.6,11.8,25.8,10.0,14.5,axis='u',over=0.3)
    s.walls(-6.5,2.5,-24.4,-16.0,0,19.0)
    s.band(-6.5,2.5,-24.4,-16.0,18.55,19.05,mat='trim',off=0.12)
    s.cone(-2.0,-20.2,3.35,19.0,27.0,seg=8)
    s.box(-2.09,-1.91,-20.29,-20.11,26.7,27.5,mat='trim')
    s.box(-2.45,-1.55,-20.29,-20.11,27.05,27.22,mat='trim')
    for u,v in [(-6.5,-24.4),(2.5,-24.4),(-6.5,-16.0),(2.5,-16.0)]:
        s.box(u-0.55,u+0.55,v-0.55,v+0.55,0,12.0,mat='wall')
        s.box(u-0.42,u+0.42,v-0.42,v+0.42,12.0,19.0,mat='wall')
    s.cyl(10.5,22.0,3.2,0,9.0,mat='wall')
    s.cone(10.5,22.0,3.5,9.0,13.5)
    # Bishop house: brick first story (wall), cream stucco/half-timber upper
    s.walls(-14.8,9.6,31.4,48.2,0,3.4,mat='wall')
    s.walls(-14.8,9.6,31.4,48.2,3.4,7.4,mat='trim')
    s.roof_hip(-14.8,9.6,31.4,48.2,7.4,11.2,inset=5.5,over=0.4)
    # School brick (wall) + gymnasium concrete (cream secondary), no roof walls
    s.walls(36.8,55.2,26.6,52.0,0,8.6,mat='wall')
    cap(s,36.8,55.2,26.6,52.0,8.6)
    s.band(36.8,55.2,26.6,52.0,8.6,9.15,mat='trim',off=0.08)
    s.walls(30.0,54.0,-30.0,-6.0,0,9.4,mat='trim')
    cap(s,30.0,54.0,-30.0,-6.0,9.4)
    s.band(30.0,54.0,-30.0,-6.0,9.4,9.9,mat='wall',off=0.08)
def openings(s):
    # cathedral: paired tall lancets per nave bay, transept triples, rose+portal
    for v in range(-14,24,6):
        for dv in (-0.85,0.85):
            arch_v(s,-8.5,v+dv,-1,0.95,3.0,8.8); arch_v(s,12.5,v+dv,1,0.95,3.0,8.8)
    for cu in (-4.9,-2.0,0.9): arch_u(s,cu,-24.4,-1,1.55,0.1,4.8,mat='roof')
    disc_u(s,-2.0,-24.4,-1,1.65,13.6)
    for cu in (-4.6,0.6): arch_u(s,cu,-24.4,-1,1.0,7.2,11.2)
    arch_u(s,-2.0,-24.4,-1,1.3,15.2,18.4)
    for cv in (-22.6,-17.8):
        arch_v(s,-6.5,cv,-1,1.0,12.0,16.5); arch_v(s,2.5,cv,1,1.0,12.0,16.5)
    group_v(s,-13.1,18.8,-1,3,1.0,3.2,8.2,gap=0.35)
    group_v(s,16.6,18.8,1,3,1.0,3.2,8.2,gap=0.35)
    disc_v(s,-13.1,18.8,-1,1.05,11.6); disc_v(s,16.6,18.8,1,1.05,11.6)
    for cu in (-8,2): group_u(s,cu,25.8,1,2,1.0,3.2,8.0,gap=0.3)
    arch_u(s,10.5,25.2,1,1.1,2.8,7.6)
    # Bishop house all elevations
    for h0,h1 in [(1.1,2.9),(4.1,6.6)]:
        row_u(s,[-11,-6,1,6],31.4,-1,1.15,h0,h1)
        row_u(s,[-11,-6,-1,4,7],48.2,1,1.15,h0,h1)
        row_v(s,[35,40,45],-14.8,-1,1.15,h0,h1)
        row_v(s,[35,40,45],9.6,1,1.15,h0,h1)
    arch_u(s,-2.5,31.4,-1,1.5,0.1,3.1,mat='roof')
    # school + gym: paired/grouped sash, entrances, rear rows
    for h0,h1 in [(1.4,3.8),(5.0,7.6)]:
        for cv in (30,36,42,48):
            group_v(s,55.2,cv,1,2,0.95,h0,h1,gap=0.2)
            group_v(s,36.8,cv,-1,2,0.95,h0,h1,gap=0.2)
        row_u(s,[41,46,51],26.6,-1,1.25,h0,h1)
        row_u(s,[41,46,51],52.0,1,1.25,h0,h1)
    arch_v(s,55.2,39.3,1,2.0,0.1,3.9,mat='roof')
    for h0,h1 in [(1.4,3.8),(5.4,8.2)]:
        for cu in (34,39,44,49):
            group_u(s,cu,-6.0,1,2,1.05,h0,h1,gap=0.2)
            group_u(s,cu,-30.0,-1,2,1.05,h0,h1,gap=0.2)
        row_v(s,[-24,-18,-12],30.0,-1,1.4,h0,h1)
        row_v(s,[-24,-18,-12],54.0,1,1.4,h0,h1)
    arch_u(s,42,-6.0,1,1.9,0.1,3.7,mat='roof')
def details(s):
    # Bishop porch: open, double Doric columns, deck/rail/steps
    s.box(-6.8,1.8,28.7,31.4,0,0.85,mat='trim')
    s.box(-7.0,2.0,28.5,31.55,3.55,3.85,mat='roof')
    s.box(-7.0,2.0,28.45,28.75,3.2,3.55,mat='trim')
    for u in (-6.3,-2.9,-2.1,1.3):
        s.column(u,29.05,0.85,3.55,r=0.16,mat='trim')
    rail_u(s,-6.6,-3.4,29.05,0.85); rail_u(s,-1.4,1.6,29.05,0.85)
    s.box(-3.6,-1.4,27.9,28.7,0,0.55,mat='trim'); s.box(-3.3,-1.7,27.3,27.9,0,0.28,mat='trim')
    # large gabled half-timbered dormers, explicit front windows
    s.dormer(-2.5,31.6,'S',6.55,w=4.5,h=2.35,depth=2.9)
    group_u(s,-2.5,31.6,-1,3,0.95,7.0,8.65,gap=0.3)
    timber_u(s,-4.7,-0.3,31.6,-1,6.55,8.9)
    s.dormer(-14.35,39.8,'W',6.55,w=4.4,h=2.35,depth=2.9)
    group_v(s,-14.35,39.8,-1,3,0.9,7.0,8.65,gap=0.28)
    s.dormer(9.15,39.8,'E',6.55,w=4.4,h=2.35,depth=2.9)
    group_v(s,9.15,39.8,1,3,0.9,7.0,8.65,gap=0.28)
    timber_u(s,-14.8,9.6,31.4,-1,3.4,7.4)
    timber_v(s,-14.8,31.4,48.2,-1,3.4,7.4)
    s.chimney(6.5,34.5,7.0,12.6,w=1.0,mat='wall')
    # school mission gable in cream stone, arch light, cornice
    poly_face(s,55.2,39.3,[(-2.8,9.15),(2.8,9.15),(2.8,10.7),(0,11.9),(-2.8,10.7)],1,0,'trim',off=0.08)
    arch_v(s,55.2,39.3,1,1.1,9.35,11.0)
    s.band(36.8,55.2,26.6,52.0,7.9,8.2,mat='trim',off=0.09)
    s.band(30.0,54.0,-30.0,-6.0,4.55,4.85,mat='wall',off=0.08)
    s.band(-14.8,9.6,31.4,48.2,3.3,3.6,mat='trim',off=0.08)
    for u,v in [(-8.5,-19.5),(12.5,-19.5),(-8.5,25.8),(12.5,25.8)]:
        s.box(u-0.5,u+0.5,v-0.5,v+0.5,0,11.8,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 27.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
