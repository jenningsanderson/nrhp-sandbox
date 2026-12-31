#!/usr/bin/env python3
"""Eichelberger Apartments (82000197), 612-24 N. 9th St., Boise, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-30).
two-story 111-by-45-foot brick and stucco apartments, colonial revival porticos keystones corner quoins strict symmetry, flattened U-shape with main entrance in recessed central section, stocky balconied porticos over main and secondary entrances in forward wings, two-story frame porches at rear, first story rosy brick with paler quoins and quoined keystoned surrounds, second story rough grey stucco, wide coffered frieze under modillion cornice, parapeted roofline, tall random-coursed stone foundations (photos from north and detail from southwest)
MATCH: Nearest outline U-plan 13.4x34.3 m converging with documented 45x111 ft (13.7x33.8 m) flattened U; rectangular neighbouring outlines rejected as they lack the recessed centre.
Anchor = footprint ring vertex-mean (-116.200307025, 43.6204967375), never NRHP point.
No procedural generator; explicit dimensions from evidence above. Plain dark
sash proud of walls; wall texture carries colour, baseColorFactor white/default."""
import math, sys
from pathlib import Path
REF="82000197"; NAME='Eichelberger Apartments'; GERS="c95ca852-bb45-48e5-b677-dd38fd8df765"
ANG=-35; EAVE=7.2; TOTAL=8.0
WALL=[0.71, 0.69, 0.64, 1]; ROOF=[0.56, 0.34, 0.26, 1]; ACCENT=[0.20,0.23,0.26,1]; TEXTURE="stucco"  # fix: upper grey stucco = wall, lower rosy brick = roof-tone; stage-6 accent = dark-grey glazing/flat roof
ANCHOR=(-116.200307025,43.6204967375)
FOOTPRINTS=[{'gersId': 'c95ca852-bb45-48e5-b677-dd38fd8df765', 'version': 2, 'outline': [[-116.2000992, 43.6205801], [-116.2002352, 43.6206489], [-116.2003196, 43.6205615], [-116.2002544, 43.6205285], [-116.2003308, 43.6204495], [-116.2003952, 43.6204821], [-116.2004785, 43.6203959], [-116.2003433, 43.6203274], [-116.2000992, 43.6205801]], 'wkb_hex': '010300000001000000090000002bfddf6cce0c5dc03206312b6fcf454083e04ca7d00c5dc031e6536c71cf4540dcaf4c09d20c5dc00fd4298f6ecf454054b8d4f7d00c5dc033de567a6dcf45406b984638d20c5dc0e7a8a3e36acf4540a0916346d30c5dc06fa01bf56bcf45404643c6a3d40c5dc04789022269cf4540415eb46cd20c5dc007e863e366cf45402bfddf6cce0c5dc03206312b6fcf4540'}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000002bfddf6cce0c5dc03206312b6fcf454083e04ca7d00c5dc031e6536c71cf4540dcaf4c09d20c5dc00fd4298f6ecf454054b8d4f7d00c5dc033de567a6dcf45406b984638d20c5dc0e7a8a3e36acf4540a0916346d30c5dc06fa01bf56bcf45404643c6a3d40c5dc04789022269cf4540415eb46cd20c5dc007e863e366cf45402bfddf6cce0c5dc03206312b6fcf4540",-116.200307025,43.6204967375)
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
    op(s,u,v,w,h0,h1,nx,ny,mat="accent",lintel=True)  # stage-6: dark door leaf, not blank rosy panel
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


def massing(s):
    for v0,v1 in ((-17,-5),(5,17)):
        s.walls(-5,8,v0,v1,0,3.6,mat='roof'); s.walls(-5,8,v0,v1,3.6,7.2)
        # stage-6: stucco frieze + cream cornice only; dark flat roof behind
        # the parapet, not a cream slab
        s.band(-5,8,v0,v1,7.2,7.62,mat='wall',off=0.09)
        s.band(-5,8,v0,v1,7.62,7.9,mat='trim',off=0.16); cap(s,-4.85,7.85,v0+0.15,v1-0.15,7.9,mat='accent')
        s.band(-5,8,v0,v1,0,0.75,mat='trim',off=0.09)  # stone foundation
    s.walls(1,8,-5,5,0,3.6,mat='roof'); s.walls(1,8,-5,5,3.6,7.2)
    s.band(1,8,-5,5,7.2,7.62,mat='wall',off=0.09)
    s.band(1,8,-5,5,7.62,7.9,mat='trim',off=0.16); cap(s,1.15,7.85,-4.85,4.85,7.9,mat='accent')
    s.band(1,8,-5,5,0,0.75,mat='trim',off=0.09)
    # stage-6: balconied porticos OPEN -- square brick posts + low brick
    # walls (text), no solid striped piers hiding the entrances
    for vc in (-11,0,11):
        u0=-7.1 if vc else -1.1
        s.box(u0,u0+2.3,vc-2.7,vc+2.7,0,0.75,mat='trim')
        s.box(u0-0.55,u0+0.1,vc-1.1,vc+1.1,0,0.38,mat='trim')  # steps, aligned with opening
        s.box(u0-0.15,u0+2.45,vc-2.9,vc+2.9,3.45,3.85,mat='trim')  # balcony slab
        for dv in (-2.35,2.35):
            s.box(u0+0.04,u0+0.46,vc+dv-0.21,vc+dv+0.21,0.75,3.45,mat='roof')  # square brick post
            s.box(u0-0.02,u0+0.52,vc+dv-0.27,vc+dv+0.27,3.22,3.45,mat='trim')  # post capital
            s.box(u0,u0+2.3,vc+dv-0.21,vc+dv+0.21,0.75,1.3,mat='roof')  # low brick side wall
            s.box(u0-0.04,u0+2.34,vc+dv-0.25,vc+dv+0.25,1.3,1.38,mat='trim')
        for dv0,dv1 in ((-2.56,-1.1),(1.1,2.56)):  # low front wall, centre open
            s.box(u0+0.02,u0+0.34,vc+dv0,vc+dv1,0.75,1.3,mat='roof')
            s.box(u0-0.02,u0+0.38,vc+dv0,vc+dv1,1.3,1.38,mat='trim')
        # balcony railing: top rail + balusters, front and returns
        s.box(u0-0.12,u0+0.08,vc-2.9,vc+2.9,4.62,4.8,mat='trim')
        for _v in [vc-2.7+0.45*i for i in range(13)]:
            s.box(u0-0.08,u0+0.04,_v-0.05,_v+0.05,3.85,4.62,mat='trim')
        for dv in (-2.85,2.85):
            s.box(u0-0.12,u0+2.4,vc+dv-0.09,vc+dv+0.09,4.62,4.8,mat='trim')
    s.box(8,9.6,-14,14,0,0.6,mat='trim'); s.box(8,9.6,-14,14,3.5,3.75,mat='accent')  # rear frame-porch roof, dark
    for v in range(-13,14,4): s.column(9.35,v,0.6,3.5,r=0.14)
def openings(s):
    door(s,1,0,1.9,-1,0,h0=0.7,h1=3.3); op(s,1,0,1.5,4.5,6.7,-1,0)
    # stage-6: main double door split + corner pilasters, visible through
    # the open portico
    s.box(0.84,0.94,-0.045,0.045,0.7,3.3,mat='trim')
    for dv in (-1.08,1.08): s.box(0.8,1.0,dv-0.13,dv+0.13,0.7,3.45,mat='trim')
    # quoined keystoned surrounds on the brick story, keystones above
    # (stage-6: smaller, less proud -- no oversized horizontal bars)
    def keystone(u,v,h):
        s.box(u-0.22,u-0.02,v-0.18,v+0.18,h,h+0.42,mat='trim')
    for v in (-14.5,-8,8,14.5):
        op(s,-5,v,1.35,1.15,3.25,-1,0); op(s,-5,v,1.3,4.5,6.7,-1,0)
        keystone(-5,v,3.25); keystone(-5,v,6.7)
        for dv in (-0.84,0.84):
            for _h in (1.3,2.0,2.7): s.box(-5.2,-4.96,v+dv-0.14,v+dv+0.14,_h,_h+0.34,mat='trim')
    for v in (-11,11):
        door(s,-5,v,1.3,-1,0,h0=0.7,h1=3.3); op(s,-5,v,1.3,4.5,6.7,-1,0); keystone(-5,v,6.7)
    for v in (-3,3):
        op(s,1,v,1.2,1.15,3.25,-1,0); op(s,1,v,1.15,4.5,6.7,-1,0)
        keystone(1,v,3.25); keystone(1,v,6.7)
    keystone(1,0,6.7)
    for u in (-2,2,6):
        op(s,u,-17,1.05,1.2,3.25,0,-1); op(s,u,-17,1.05,4.5,6.7,0,-1)
        op(s,u,17,1.05,1.2,3.25,0,1); op(s,u,17,1.05,4.5,6.7,0,1)
    # stage-6: rear lower windows too -- no blank rosy rear panels
    for v in range(-14,15,4):
        op(s,8,v,1.0,1.2,3.2,1,0); op(s,8,v,0.95,4.5,6.7,1,0)
def details(s):
    s.band(-5,8,-17,-5,3.45,3.75,mat='trim',off=0.1)
    s.band(-5,8,5,17,3.45,3.75,mat='trim',off=0.1)
    # corner quoins: alternating pale blocks up the brick story corners
    # (stage-6: narrower/shallower -- quoins, not oversized horizontal bars)
    for v in (-17,-5,5,17):
        for i in range(6):
            _h=0.18+i*0.58; _w=0.3 if i%2 else 0.21
            s.box(-5.2,-4.94,v-_w,v+_w,_h,_h+0.36,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 8.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
