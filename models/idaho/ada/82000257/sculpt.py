#!/usr/bin/env python3
"""Zurcher Apartments (82000257), 102 S. 17th St., Boise
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-33). two-story brick with stone trim on triangular lot bounded by Seventeenth, Main and Fairview, pairs of two-story frame porches outset at either end, two units each floor through outset entry porch centred between shallow slightly outset bays, three-element ABA sitting-room window groups each level each bay with denticulated stone sills, continuous upper lintel band, narrow attic lights with peaked lintels, parapet drawn into low gable-like peak over each bay, blocky brick porch piers, side porches now low shed roofs. Photo view from northeast.
MATCH: Chosen f4273f62 named The Zurcher Building dist30.5 area205m2 20.7x10.6m with porch notches; nearer 7a98e6e5/3a6bd91f rejected as buildings north across Main/Fairview, Bush/Watercooler apartments rejected. NRHP point is offset from triangular lot. Hence none. Extant, noted in 2019 West Downtown plan.
Anchor = footprint ring vertex-mean (-116.21404931666666, 43.62074009166667), never NRHP point (-116.21431126899995, 43.62102956500007). Frame u at 54.1 deg from east.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default. Stage-5 fix: ABA window groups with stone sills, outset entry porch with brick piers, open two-story end porches with rails both levels, end-wall openings, attic lights with peaked lintels."""
import math, sys
from pathlib import Path
REF="82000257"; NAME='Zurcher Apartments'; GERS="f4273f62-1dbf-4b93-aa86-a0b4a92db045"
ANG=54.1; EAVE=7.4; TOTAL=8.6
WALL=[0.56, 0.34, 0.26, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.20, 0.28, 0.36, 1]; TEXTURE="brick"
ANCHOR=(-116.21404931666666, 43.62074009166667)
FOOTPRINTS=[{'gersId': 'f4273f62-1dbf-4b93-aa86-a0b4a92db045', 'version': 2, 'outline': [[-116.213987, 43.6208196], [-116.214032, 43.6208433], [-116.2141812, 43.6206932], [-116.2141292, 43.6206663], [-116.2141069, 43.6206888], [-116.214088, 43.620679], [-116.2141073, 43.6206595], [-116.2140712, 43.6206408], [-116.2139243, 43.6207894], [-116.2139679, 43.620812], [-116.2139896, 43.62079], [-116.2140072, 43.6207992], [-116.213987, 43.6208196]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000003ab187f6b10d5dc09f5b430477cf45400a1346b3b20d5dc069b812cb77cf4540c15a1025b50d5dc0bf6cf1df72cf454098c7f54ab40d5dc05b1d4afe71cf454045566dedb30d5dc02b7f08bb72cf4540d49d279eb30d5dc03128d36872cf45406ed51aefb30d5dc0d2393fc571cf4540fec0b057b30d5dc01948612871cf454076148cefb00d5dc00b5aed0676cf454034396ba6b10d5dc0707b82c476cf4540c96b6f01b20d5dc088d7f50b76cf4540f246414bb20d5dc005b1225976cf45403ab187f6b10d5dc09f5b430477cf4540",-116.21404931666666,43.62074009166667)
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
def massing(s):
    # main block inset at ends/front so outset porches sit in footprint bbox;
    # shallow bays proud at front, parapet peaks over bays
    s.walls(-8.6,8.6,-4.9,4.6,0,7.4)
    for cu in (-6.2,6.2):
        s.walls(cu-3.1,cu+3.1,4.6,5.5,0,7.4)
    cap(s,-8.6,8.6,-4.9,5.5,7.4)
    s.band(-8.6,8.6,-4.9,5.5,7.4,8.05,mat='wall',off=0.09)
    s.band(-8.6,8.6,-4.9,5.5,8.0,8.18,mat='trim',off=0.12)
    for cu in (-6.2,6.2):
        poly_face(s,cu,5.5,[(-3.4,8.05),(3.4,8.05),(0,8.6)],0,1,'wall',off=0.1)
    # two-story end frame porches, open both levels
    for sgn in (-1,1):
        u0,u1=(8.6,10.55) if sgn>0 else (-10.55,-8.6)
        s.box(u0,u1,-4.3,4.9,0,0.7,mat='trim')
        s.box(u0-0.12,u1+0.12,-4.5,5.1,3.72,3.98,mat='roof')
        s.box(u0-0.12,u1+0.12,-4.5,5.1,6.95,7.25,mat='roof')
        for v in (-4.05,0.3,4.65):
            s.box(u0+ (0.12 if sgn>0 else 1.55),u0+(0.44 if sgn>0 else 1.87),v-0.16,v+0.16,0.7,6.95,mat='trim')
            s.box(u0+(1.55 if sgn>0 else 0.12),u0+(1.87 if sgn>0 else 0.44),v-0.16,v+0.16,0.7,6.95,mat='trim')
def openings(s):
    # ABA sitting-room groups: narrow-wide-narrow, stone sills
    for h0,h1 in [(1.2,3.4),(4.5,6.7)]:
        for cu in (-6.2,6.2):
            op(s,cu-1.35,5.5,0.72,h0,h1,0,1); op(s,cu,5.5,1.35,h0,h1,0,1); op(s,cu+1.35,5.5,0.72,h0,h1,0,1)
            s.box(cu-1.95,cu+1.95,5.48,5.72,h0-0.22,h0-0.05,mat='trim')
        row_u(s,[-1.5,1.5],4.6,1,1.05,h0,h1)
        row_u(s,[-7,-3.5,0,3.5,7],-4.9,-1,1.2,h0,h1)
        # end walls behind porches: windows + doors, no blank ends
        for u,nx in ((-8.6,-1),(8.6,1)):
            for cv in (-2.6,2.9): op(s,u,cv,1.15,h0,h1,nx,0)
            if h0<2: op(s,u,0.15,1.2,0.7,3.35,nx,0,mat='roof')
    op(s,0,4.6,1.8,0.35,3.45,0,1,mat='roof')
    for cu in (-6.2,6.2):
        op(s,cu,5.5,0.72,6.88,7.88,0,1)
        poly_face(s,cu,5.5,[(-0.55,7.88),(0.55,7.88),(0,8.28)],0,1,'trim',off=0.09)
def details(s):
    # outset entry porch between bays: brick piers, columns, open rail
    s.box(-2.7,2.7,4.6,6.55,0,0.95,mat='trim')
    s.box(-2.95,2.95,4.5,6.8,3.95,4.28,mat='roof')
    s.box(-2.95,2.95,6.52,6.82,3.62,3.95,mat='trim')
    for u in (-2.45,2.45):
        s.box(u-0.34,u+0.34,5.95,6.55,0.95,3.95,mat='wall')
    for u in (-1.25,1.25): s.column(u,6.28,0.95,3.95,r=0.15,mat='trim')
    rail_u(s,-2.35,-0.55,6.28,0.95); rail_u(s,0.55,2.35,6.28,0.95)
    s.box(-0.85,0.85,6.55,7.25,0,0.55,mat='trim')
    # end porch rails, both levels, outer + side edges
    for sgn in (-1,1):
        uo=sgn*10.38
        for h0 in (0.7,3.98):
            rail_v(s,uo,-4.15,4.8,h0)
            rail_u(s,min(sgn*8.75,uo),max(sgn*8.75,uo),4.8,h0)
            rail_u(s,min(sgn*8.75,uo),max(sgn*8.75,uo),-4.15,h0)
    s.band(-8.6,8.6,-4.9,5.5,6.72,7.02,mat='trim',off=0.09)
    s.band(-8.6,8.6,-4.9,5.5,3.62,3.86,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
