#!/usr/bin/env python3
"""Ustick School (82000250), 2971 Mumbarto St., Boise
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-33). two-story cream-colored brick, cedar-shingled roof with gabled and hipped sections, pyramidal bell tower, flag pole and attic dormer vent, Colonial Revival entrance porch with denticulated eaves on Ionic columns, round arch inset front door, seven-foot double-hung sash; gabled gymnasium added west then dismantled 1967-1982. Photo view from north-northwest.
MATCH: Chosen 3f196087 dist5.5 area540m2 L-outline 26.5x22.1m includes large c.1993 residential addition documented in 2019 Ustick survey; original four-room school inset at documented/photo scale on demoted plinth, later addition not modelled as historic mass. Hence too-big. Extant as residence/apartments.
Anchor = footprint ring vertex-mean (-116.323616, 43.631773), never NRHP point (-116.32338589199998, 43.631676140000025). Frame u at -1.0 deg from east.
No procedural generator; explicit dimensions from evidence above. Plain dark sash proud of walls; wall texture carries colour, baseColorFactor left white/default. Stage-5 fix: full louvered pyramidal bell tower, open Ionic entrance porch with dentil entablature/rail/steps, paired seven-foot sash, inset quiet plinth."""
import math, sys
from pathlib import Path
REF="82000250"; NAME='Ustick School'; GERS="3f196087-7a72-411b-9c95-004c4b971b83"
ANG=-1.0; EAVE=7.0; TOTAL=11.5
WALL=[0.84, 0.78, 0.66, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.20, 0.28, 0.36, 1]; TEXTURE="brick"
ANCHOR=(-116.323616, 43.631773)
FOOTPRINTS=[{'gersId': '3f196087-7a72-411b-9c95-004c4b971b83', 'version': 2, 'outline': [[-116.323455, 43.631648], [-116.32345, 43.631848], [-116.323614, 43.63185], [-116.323614, 43.631819], [-116.323779, 43.631821], [-116.323784, 43.631652], [-116.323455, 43.631648]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000092ae997cb3145dc0ba4a77d7d9d0454009f9a067b3145dc081053065e0d04540c7a17e17b6145dc022fdf675e0d04540c7a17e17b6145dc0e7feea71dfd045406c088ecbb8145dc088f6b182dfd04540f5bd86e0b8145dc0fc3905f9d9d0454092ae997cb3145dc0ba4a77d7d9d04540",-116.323616,43.631773)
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
    _fp=[(_cx+(x-_cx)*0.88,_cy+(y-_cy)*0.88) for x,y in _raw]  # inset plinth (stage-5)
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
def massing(s):
    plinth(s)  # inset, quiet, clipped
    s.walls(-8.0,8.0,-6.5,6.5,0.22,7.0)
    s.roof_hip(-8.0,8.0,-6.5,6.5,7.0,9.6,inset=5.0,over=0.35)
    s.walls(1.5,8.0,-6.5,1.0,0.22,7.35)
    s.roof_gable(1.5,8.0,-6.5,1.0,7.35,9.7,axis='v',over=0.3)
    # pyramidal bell tower: full tower body above roof, louvered, capped
    s.box(2.9,6.1,-6.9,-3.7,6.9,7.35,mat='trim')
    s.walls(3.0,6.0,-6.8,-3.8,7.2,10.05,mat='wall')
    s.band(3.0,6.0,-6.8,-3.8,9.85,10.12,mat='trim',off=0.1)
    for u,v in [(3.0,-6.8),(6.0,-6.8),(3.0,-3.8),(6.0,-3.8)]:
        s.box(u-0.18,u+0.18,v-0.18,v+0.18,7.2,10.05,mat='trim')
    s.pyramid(4.5,-5.3,1.95,1.95,10.05,11.5)
    s.box(4.42,4.58,-5.38,-5.22,11.25,11.5,mat='trim')
def openings(s):
    for h0,h1 in [(1.2,3.6),(4.6,6.7)]:
        for cu in (-6,-3.5,-1): group_u(s,cu,-6.5,-1,2,0.85,h0,h1,gap=0.18)
        for cu in (-6,-3,0,3,6): group_u(s,cu,6.5,1,2,0.85,h0,h1,gap=0.18)
        for cv in (-4,0,4): group_v(s,-8.0,cv,-1,2,0.85,h0,h1,gap=0.18)
        for cv in (3.5,5.5): op(s,8.0,cv,1.2,h0,h1,1,0)
        op(s,8.0,-2.75,1.35,h0,h1,1,0)
    arch_u(s,4.5,-6.5,-1,1.65,0.3,3.75,mat='roof')
    for cu in (3.35,5.65): op(s,cu,-6.5,0.75,1.2,3.3,0,-1)
    # bell-tower louvers all four faces
    arch_u(s,4.5,-6.8,-1,1.35,8.15,9.85)
    arch_u(s,4.5,-3.8,1,1.35,8.15,9.85)
    arch_v(s,3.0,-5.3,-1,1.35,8.15,9.85)
    arch_v(s,6.0,-5.3,1,1.35,8.15,9.85)
    op(s,-8.0,0,1.3,0.3,3.2,-1,0,mat='roof')
def details(s):
    # Colonial entrance porch: Ionic columns, entablature/dentils, open rail
    s.box(1.7,7.3,-9.15,-6.5,0.22,1.0,mat='trim')
    for u in (2.05,4.5,6.95): s.column(u,-8.8,1.0,4.15,r=0.21,mat='trim')
    s.box(1.55,7.45,-9.3,-6.35,4.15,4.55,mat='trim')
    for i in range(15):
        u=1.85+i*0.38; s.box(u-0.09,u+0.09,-9.38,-9.18,3.88,4.15,mat='trim')
    s.box(1.45,7.55,-9.45,-6.25,4.55,4.82,mat='roof')
    rail_u(s,1.95,3.55,-8.8,1.0); rail_u(s,5.45,7.05,-8.8,1.0)
    rail_v(s,1.95,-8.8,-6.7,1.0); rail_v(s,7.05,-8.8,-6.7,1.0)
    s.box(3.55,5.45,-9.85,-9.15,0,0.62,mat='trim')
    s.box(3.8,5.2,-10.35,-9.85,0,0.32,mat='trim')
    s.band(-8.0,8.0,-6.5,6.5,6.72,7.02,mat='trim',off=0.09)
    s.band(-8.0,8.0,-6.5,6.5,0.95,1.2,mat='trim',off=0.07)
    # attic dormer vent, rear slope, explicit louver window
    s.dormer(-3.5,5.35,'N',7.15,w=1.5,h=1.55,depth=1.6)
    arch_u(s,-3.5,5.35,1,0.85,7.45,8.55)
    s.dormer(-3.5,-5.35,'S',7.15,w=1.5,h=1.55,depth=1.6)
    arch_u(s,-3.5,-5.35,-1,0.85,7.45,8.55)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 11.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
