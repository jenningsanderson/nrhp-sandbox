#!/usr/bin/env python3
"""Wolters Double Houses (82000256), 712-16, 720-22 N. 8th St., Boise
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-33). pair of two-story bungaloid stone and stucco half-timber apartment buildings from identical plans, first story random-course rock-faced stone, second stucco/half-timber, lateral ridgebeams, large brackets, low wide gabled dormers centre front with shingle sides, centred front porches outset on squared posts, two-story beveled window bay each sidewall with small roofs, U-shaped plans halved front to back, rear extensions and porches; House A enclosed balcony/sun porch, House B open balcony space and stone porch walls. Photo left-to-right houses A and B, view from southwest.
MATCH: House B/A footprints 1a03603b area188m2 and 4ff30518 area130m2 are the identical pair offset along Eighth; 986ae9cc rejected as neighbour across Hays. Both modelled, anchor on first, hence one-of-several. Extant in Fort Street district.
Anchor = footprint ring vertex-mean (-116.19805174999999, 43.62049225), never NRHP point (-116.19808096199995, 43.62055677700005). Frame u at 55.9 deg from east.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default. Stage-5 fix: open centred porches with squared posts/rails, low wide dormers with triple sash, cream stone first story, half-timber upper, beveled side bays panelized per floor, rear porches, eave brackets."""
import math, sys
from pathlib import Path
REF="82000256"; NAME='Wolters Double Houses'; GERS="1a03603b-54a9-4782-9a06-d0c729678a37"
ANG=55.9; EAVE=7.0; TOTAL=10.4
WALL=[0.74, 0.68, 0.58, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.20, 0.28, 0.36, 1]; TEXTURE="stucco"
ANCHOR=(-116.19805174999999, 43.62049225)
FOOTPRINTS=[{'gersId': '1a03603b-54a9-4782-9a06-d0c729678a37', 'version': 2, 'outline': [[-116.198062, 43.620398], [-116.197935, 43.620535], [-116.198042, 43.620586], [-116.198168, 43.62045], [-116.198062, 43.620398]]}, {'gersId': '4ff30518-09db-4279-8838-c4a8a6230b1e', 'version': 1, 'outline': [[-116.19824, 43.620543], [-116.198143, 43.620505], [-116.198055, 43.620621], [-116.198152, 43.620659], [-116.19824, 43.620543]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000024253d0cad0c5dc07d40a03369cf4540f6ee8ff7aa0c5dc0fd82ddb06dcf4540014f5ab8ac0c5dc0802daf5c6fcf454047c7d5c8ae0c5dc0cf66d5e76acf454024253d0cad0c5dc07d40a03369cf4540",-116.19805174999999,43.62049225)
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
def group_u(s,cu,v,ny,n,w,h0,h1,gap=0.22):
    tot=n*w+(n-1)*gap
    for i in range(n): op(s,cu-tot/2+w/2+i*(w+gap),v,w,h0,h1,0,ny)
def timber_u(s,u0,u1,v,ny,h0,h1):
    for u in [u0+(u1-u0)*i/6 for i in range(7)]:
        poly_face(s,u,v,[(-0.07,h0),(0.07,h0),(0.07,h1),(-0.07,h1)],0,ny,'roof',off=0.055)
    n=max(1,int((u1-u0)/2.0)); seg=(u1-u0)/n; hm=(h0+h1)/2
    for i in range(n):
        poly_face(s,u0+seg*(i+0.5),v,[(-seg/2,hm-0.07),(seg/2,hm-0.07),(seg/2,hm+0.07),(-seg/2,hm+0.07)],0,ny,'roof',off=0.055)
def house(s,cu,cv,balcony):
    # stone first story cream secondary; stucco/half-timber upper wall
    s.walls(cu-9.0,cu+9.0,cv-5.0,cv+5.0,0,3.5,mat='trim')
    s.walls(cu-9.0,cu+9.0,cv-5.0,cv+5.0,3.5,7.0)
    s.roof_gable(cu-9.0,cu+9.0,cv-5.0,cv+5.0,7.0,10.4,axis='u',over=0.5)
    # low wide gabled dormer, front face proud of slope
    s.walls(cu-2.45,cu+2.45,cv-5.15,cv-2.2,6.3,8.15)
    s.roof_gable(cu-2.45,cu+2.45,cv-5.35,cv-2.0,8.15,9.35,axis='v',over=0.22)
    poly_face(s,cu,cv-5.15,[(-2.45,8.15),(2.45,8.15),(0,9.25)],0,-1,'trim',off=0.03)
    # beveled two-story side bays with pent roofs
    for sgn in (-1,1):
        x0,x1=cu+sgn*8.75,cu+sgn*9.75
        pts=[(cu+sgn*8.75,cv-2.25),(cu+sgn*9.75,cv-1.45),(cu+sgn*9.75,cv+1.45),(cu+sgn*8.75,cv+2.25)]
        s.prism(pts,0,3.5,mat='trim'); s.prism(pts,3.5,6.45,mat='wall')
        cap_pts=[(cu+sgn*8.6,cv-2.45),(cu+sgn*9.92,cv-1.55),(cu+sgn*9.92,cv+1.55),(cu+sgn*8.6,cv+2.45)]
        s.prism(cap_pts,6.45,6.78,mat='roof',cap='roof')
    # centred outset porch, squared posts, open rail
    s.box(cu-3.4,cu+3.4,cv-6.65,cv-5.0,0,0.9,mat='trim')
    s.box(cu-3.65,cu+3.65,cv-6.9,cv-4.85,3.78,4.08,mat='roof')
    s.box(cu-3.65,cu+3.65,cv-6.92,cv-6.62,3.48,3.78,mat='trim')
    for du in (-3.15,-1.05,1.05,3.15):
        s.box(cu+du-0.25,cu+du+0.25,cv-6.55,cv-6.05,0.9,3.78,mat='trim')
    rail_u(s,cu-3.3,cu-1.35,cv-6.3,0.9); rail_u(s,cu+1.35,cu+3.3,cv-6.3,0.9)
    s.box(cu-1.0,cu+1.0,cv-7.35,cv-6.65,0,0.5,mat='trim')
    if balcony=='enclosed':
        s.walls(cu-3.3,cu+3.3,cv-6.55,cv-5.0,4.08,6.75)
        s.box(cu-3.5,cu+3.5,cv-6.75,cv-4.9,6.75,7.02,mat='roof')
    else:
        rail_u(s,cu-3.35,cu+3.35,cv-6.45,4.08)
        rail_v(s,cu-3.35,cv-6.45,cv-5.1,4.08); rail_v(s,cu+3.35,cv-6.45,cv-5.1,4.08)
    # rear extension porch
    s.box(cu-4.5,cu+4.5,cv+5.0,cv+6.35,0,0.75,mat='trim')
    s.box(cu-4.7,cu+4.7,cv+4.9,cv+6.55,3.45,3.72,mat='roof')
    for du in (-4.2,-1.4,1.4,4.2): s.column(cu+du,cv+6.1,0.75,3.45,r=0.14,mat='trim')
    rail_u(s,cu-4.4,cu-0.6,cv+6.1,0.75); rail_u(s,cu+0.6,cu+4.4,cv+6.1,0.75)
def massing(s):
    house(s,0,0,'open')
    house(s,3.9,12.0,'enclosed')
def house_open(s,cu,cv,balcony):
    for h0,h1 in [(1.1,3.0),(4.2,6.4)]:
        row_u(s,[cu-6.5,cu-3.5,cu+3.5,cu+6.5],cv-5.0,-1,1.2,h0,h1)
        row_u(s,[cu-6,cu-2,cu+2,cu+6],cv+5.0,1,1.2,h0,h1)
    op(s,cu-1.2,cv-5.0,1.15,0.05,2.9,0,-1,mat='roof')
    op(s,cu+1.2,cv-5.0,1.15,0.05,2.9,0,-1,mat='roof')
    op(s,cu,cv+5.0,1.2,0.05,2.9,0,1,mat='roof')
    group_u(s,cu,cv-5.15,-1,3,0.95,6.65,7.95,gap=0.3)
    if balcony=='enclosed':
        group_u(s,cu,cv-6.55,-1,3,1.05,4.55,6.45,gap=0.35)
        op(s,cu-3.3,cv-5.8,1.0,4.55,6.45,-1,0); op(s,cu+3.3,cv-5.8,1.0,4.55,6.45,1,0)
    for sgn in (-1,1):
        for h0,h1 in [(1.15,3.05),(4.15,6.05)]:
            op(s,cu+sgn*9.75,cv,1.65,h0,h1,sgn,0)
            op(s,cu+sgn*9.25,cv-1.85,0.85,h0,h1,sgn*0.62,-0.78)
            op(s,cu+sgn*9.25,cv+1.85,0.85,h0,h1,sgn*0.62,0.78)
def openings(s):
    house_open(s,0,0,'open'); house_open(s,3.9,12.0,'enclosed')
def details(s):
    for cu,cv in [(0,0),(3.9,12.0)]:
        s.band(cu-9.0,cu+9.0,cv-5.0,cv+5.0,3.35,3.65,mat='trim',off=0.08)
        s.band(cu-9.0,cu+9.0,cv-5.0,cv+5.0,6.7,7.0,mat='trim',off=0.08)
        timber_u(s,cu-9.0,cu+9.0,cv-5.0,-1,3.65,6.7)
        timber_u(s,cu-9.0,cu+9.0,cv+5.0,1,3.65,6.7)
        for i in range(13):
            u=cu-8.4+i*1.4
            s.box(u-0.11,u+0.11,cv-5.55,cv-5.0,6.35,6.85,mat='trim')
            s.box(u-0.11,u+0.11,cv+5.0,cv+5.55,6.35,6.85,mat='trim')
        s.chimney(cu+5.5,cv+1.5,8.9,10.4,w=0.8,mat='roof')

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
