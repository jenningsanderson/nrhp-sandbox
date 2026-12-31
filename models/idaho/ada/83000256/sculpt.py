#!/usr/bin/env python3
"""Funsten, Bishop, House (83000256), 2420 Old Penitentiary Rd., Boise.
Evidence (NPS Section 7 + Photos, cache-tranche2-33; matches README/JUDGE):
two-and-a-half-story Queen Anne, tall hipped block, gabled ells front/
sides, hipped rear, random-coursed Boise sandstone first story + porch
walls/column bases, porch curves right past side ell and left to outset
corner gazebo then terrace, gazebo hipped roof + metal finial, conical
turret of 2.5-story round tower right front, Doric column groups,
pediment gablets, small balcony left of tower, Palladianesque gable
windows with Doric dividers/flared heads, upper shaped shingles in
bands flared at base, stone chimneys absent.
Stage-6 final: ashlar-textured stone first story/porch vs cream
shaped-shingle upper with contrasting bands + flare, CURVED segmented
wrap porch (was squared), dense balustrade, inset quiet plinth.
Plain dark accent sash proud of walls; ashlar texture carries stone
colour, baseColorFactor white/default; trim cream secondary.
"""
import math, sys
from pathlib import Path
REF="83000256"; NAME="Funsten, Bishop, House"; GERS="ea598426-7a44-48bd-bc29-ba533a396b98"
ANG=84.2; EAVE=7.4; TOTAL=12.8
WALL=[0.74, 0.64, 0.51, 1]; ROOF=[0.36, 0.32, 0.29, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-116.16274849999999, 43.60322475)
FOOTPRINTS=[{'gersId': 'ea598426-7a44-48bd-bc29-ba533a396b98', 'version': 2, 'outline': [[-116.162839, 43.603152], [-116.16268, 43.60314], [-116.162658, 43.603298], [-116.162817, 43.603309], [-116.162839, 43.603152]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000dbe044f46b0a5dc02d42b11534cd4540a6ed5f59690a5dc0697407b133cd4540b29b19fd680a5dc001df6dde38cd4540e78efe976b0a5dc0f530b43a39cd4540dbe044f46b0a5dc02d42b11534cd4540",ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)

def P3(s,u,v,h): return P(s.T(u,v),h)
def segp(s,p,q,h0,h1,mat="wall",off=0.0):
    n=max(1,int(math.hypot(q[0]-p[0],q[1]-p[1])/1.2))
    for i in range(n):
        a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n)
        b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
        s.seg(a,b,h0,h1,mat,off)
def walls(s,u0,u1,v0,v1,h0,h1,mat="wall",sides="NESW"):
    if "N" in sides: segp(s,(u0,v1),(u1,v1),h0,h1,mat)
    if "S" in sides: segp(s,(u1,v0),(u0,v0),h0,h1,mat)
    if "E" in sides: segp(s,(u1,v0),(u1,v1),h0,h1,mat)
    if "W" in sides: segp(s,(u0,v1),(u0,v0),h0,h1,mat)
def band(s,u0,u1,v0,v1,h0,h1,mat="trim",off=0.06):
    for p,q in [((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))]:
        segp(s,p,q,h0,h1,mat,off)
def quad(s,a,b,c,d,mat="roof"):
    n=max(1,int(math.hypot(b[0]-a[0],b[1]-a[1])/1.2))
    for i in range(n):
        t0,t1=i/n,(i+1)/n
        def L(p,q,t): return (p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,p[2]+(q[2]-p[2])*t)
        s.B.roof_quad(mat,(s.T(*L(a,b,t0)[:2]),L(a,b,t0)[2]),(s.T(*L(a,b,t1)[:2]),L(a,b,t1)[2]),
                      (s.T(*L(d,c,t1)[:2]),L(d,c,t1)[2]),(s.T(*L(d,c,t0)[:2]),L(d,c,t0)[2]))
def gable(s,u0,u1,v0,v1,eave,ridge,axis="u",over=0.35,gmat="trim"):
    if axis=="u":
        vm=(v0+v1)/2
        quad(s,(u0-over,v0-over,eave),(u1+over,v0-over,eave),(u1+over,vm,ridge),(u0-over,vm,ridge))
        quad(s,(u1+over,v1+over,eave),(u0-over,v1+over,eave),(u0-over,vm,ridge),(u1+over,vm,ridge))
        for u in (u0,u1): s.B.g.triangle(gmat,P3(s,u,v0,eave),P3(s,u,v1,eave),P3(s,u,vm,ridge))
    else:
        um=(u0+u1)/2
        quad(s,(u1+over,v0-over,eave),(u1+over,v1+over,eave),(um,v1+over,ridge),(um,v0-over,ridge))
        quad(s,(u0-over,v1+over,eave),(u0-over,v0-over,eave),(um,v0-over,ridge),(um,v1+over,ridge))
        for v in (v0,v1): s.B.g.triangle(gmat,P3(s,u0,v,eave),P3(s,u1,v,eave),P3(s,um,v,ridge))
def hip(s,u0,u1,v0,v1,eave,ridge,inset,over=0.45):
    if (u1-u0)>=(v1-v0):
        vm=(v0+v1)/2; a,b=u0+inset,u1-inset
        quad(s,(u0-over,v0-over,eave),(u1+over,v0-over,eave),(b,vm,ridge),(a,vm,ridge))
        quad(s,(u1+over,v1+over,eave),(u0-over,v1+over,eave),(a,vm,ridge),(b,vm,ridge))
        s.B.g.triangle("roof",P3(s,u1+over,v0-over,eave),P3(s,u1+over,v1+over,eave),P3(s,b,vm,ridge))
        s.B.g.triangle("roof",P3(s,u0-over,v1+over,eave),P3(s,u0-over,v0-over,eave),P3(s,a,vm,ridge))
    else:
        um=(u0+u1)/2; a,b=v0+inset,v1-inset
        quad(s,(u1+over,v0-over,eave),(u1+over,v1+over,eave),(um,b,ridge),(um,a,ridge))
        quad(s,(u0-over,v1+over,eave),(u0-over,v0-over,eave),(um,a,ridge),(um,b,ridge))
        s.B.g.triangle("roof",P3(s,u0-over,v1+over,eave),P3(s,u1+over,v1+over,eave),P3(s,um,b,ridge))
        s.B.g.triangle("roof",P3(s,u1+over,v0-over,eave),P3(s,u0-over,v0-over,eave),P3(s,um,a,ridge))
def shed_v(s,u0,u1,v0,v1,h_v0,h_v1,over=0.25,mat="roof"):
    quad(s,(u0-over,v0-over,h_v0),(u1+over,v0-over,h_v0),(u1+over,v1+over,h_v1),(u0-over,v1+over,h_v1),mat)
def poly_face(s,u,v,pts,nx,ny,mat,off=0.07):
    du,dv=-ny,nx
    pp=[(u+du*a+nx*off,v+dv*a+ny*off,h) for a,h in pts]
    cen=(sum(p[0] for p in pp)/len(pp),sum(p[1] for p in pp)/len(pp),sum(p[2] for p in pp)/len(pp))
    for i in range(len(pp)):
        a,b=pp[i],pp[(i+1)%len(pp)]
        s.B.g.triangle(mat,P(s.T(cen[0],cen[1]),cen[2]),P(s.T(a[0],a[1]),a[2]),P(s.T(b[0],b[1]),b[2]),normal=[nx,0,-ny])
def _q2(s,u,v,w,h0,h1,nx,ny,mat,off):
    du,dv=-ny,nx
    pts=[(u-du*w/2+nx*off,v-dv*w/2+ny*off,h0),(u+du*w/2+nx*off,v+dv*w/2+ny*off,h0),
         (u+du*w/2+nx*off,v+dv*w/2+ny*off,h1),(u-du*w/2+nx*off,v-dv*w/2+ny*off,h1)]
    s.B.g.quad(mat,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
def op(s,u,v,w,h0,h1,nx,ny,vert=False):
    # Plain sash proud of wall: cream trim frame, dark accent sash, meeting
    # rail; thin verticals in upper sash only where multi-paned documented.
    _q2(s,u,v,w+0.18,h0-0.09,h1+0.09,nx,ny,"trim",0.05)
    _q2(s,u,v,w,h0,h1,nx,ny,"accent",0.08)
    hm=(h0+h1)/2
    _q2(s,u,v,w,hm-0.035,hm+0.035,nx,ny,"trim",0.10)
    if vert:
        for fx in (-0.25,0.0,0.25):
            du,dv=-ny,nx
            _q2(s,u+du*w*fx,v+dv*w*fx,0.045,hm,h1,nx,ny,"trim",0.10)
        _q2(s,u,v,w,(hm+h1)/2-0.03,(hm+h1)/2+0.03,nx,ny,"trim",0.10)
    _q2(s,u,v,w+0.26,h0-0.17,h0-0.08,nx,ny,"trim",0.09)
def door(s,u,v,w,nx,ny,h0=0.05,h1=2.45):
    _q2(s,u,v,w+0.2,h0-0.02,h1+0.1,nx,ny,"trim",0.05)
    _q2(s,u,v,w,h0,h1,nx,ny,"accent",0.08)
    _q2(s,u,v,w*0.62,h1-0.85,h1-0.18,nx,ny,"trim",0.10)
def arch(s,cu,v,ny,w,h0,h1):
    for ww,mm,off in ((w+0.26,"trim",0.05),(w,"accent",0.08)):
        rr=ww/2; sp=h1-rr
        pts=[(-rr,h0),(rr,h0),(rr,sp)]+[(rr*math.cos(math.pi*i/8),sp+rr*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-rr,sp)]
        poly_face(s,cu,v,pts,0,ny,mm,off=off)
def arch_e(s,u,cv,nx,w,h0,h1):
    for ww,mm,off in ((w+0.26,"trim",0.05),(w,"accent",0.08)):
        rr=ww/2; sp=h1-rr
        pts=[(-rr,h0),(rr,h0),(rr,sp)]+[(rr*math.cos(math.pi*i/8),sp+rr*math.sin(math.pi*i/8)) for i in range(1,8)]+[(-rr,sp)]
        poly_face(s,u,cv,pts,nx,0,mm,off=off)
def rail_pts(s,pts,h0,dense=0.22):
    # Balustrade following a polyline (straight or curved porch edge).
    for (a,b) in zip(pts,pts[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(2,int(L/dense))
        for i in range(n+1):
            u,v=a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n
            s.box(u-0.03,u+0.03,v-0.03,v+0.03,h0,h0+0.68,"trim")
        # top/bottom rails as segmented boxes along the segment
        m=max(1,int(L/1.2))
        for i in range(m):
            p=(a[0]+(b[0]-a[0])*i/m,a[1]+(b[1]-a[1])*i/m)
            q=(a[0]+(b[0]-a[0])*(i+1)/m,a[1]+(b[1]-a[1])*(i+1)/m)
            segp(s,p,q,h0+0.68,h0+0.82,"trim",0.045)
            segp(s,p,q,h0+0.02,h0+0.12,"trim",0.045)
def rail_u(s,u0,u1,v,h0): rail_pts(s,[(u0,v),(u1,v)],h0)
def rail_v(s,u,v0,v1,h0): rail_pts(s,[(u,v0),(u,v1)],h0)
def col(s,u,v,h0,h1,r=0.15):
    s.box(u-r-0.07,u+r+0.07,v-r-0.07,v+r+0.07,h0,h0+0.18,"trim")
    s.column(u,v,h0+0.18,h1-0.18,r=r,mat="trim")
    s.box(u-r-0.08,u+r+0.08,v-r-0.08,v+r+0.08,h1-0.18,h1,"trim")
def finial(s,u,v,h0,h1):
    s.cyl(u,v,0.09,h0,h1-0.22,mat="trim",seg=8)
    s.cone(u,v,0.20,h1-0.42,h1,mat="trim",seg=8)
def plinth(s,h=0.16,inset=0.7):
    # Quiet inset ground slab: footprint shrunk toward centroid, low,
    # wall material (no dark slab, no cream parapet), panelized cap.
    kx=111320*math.cos(math.radians(ANCHOR[1])); a=math.radians(ANG); raw=[]
    for lon,lat in FOOTPRINTS[0]["outline"][:-1]:
        x,y=(lon-ANCHOR[0])*kx,(lat-ANCHOR[1])*110540
        raw.append((x*math.cos(a)+y*math.sin(a),-x*math.sin(a)+y*math.cos(a)))
    cu=sum(p[0] for p in raw)/len(raw); cv=sum(p[1] for p in raw)/len(raw); pts=[]
    for p in raw:
        d=math.hypot(p[0]-cu,p[1]-cv) or 1.0; k=max(0.0,d-inset)/d
        pts.append((cu+(p[0]-cu)*k,cv+(p[1]-cv)*k))
    for i in range(len(pts)): segp(s,pts[i],pts[(i+1)%len(pts)],0,h,"wall")
    def inside(x,y):
        c=False
        for i in range(len(pts)):
            p,q=pts[i],pts[(i+1)%len(pts)]
            if (p[1]>y)!=(q[1]>y) and x<(q[0]-p[0])*(y-p[1])/(q[1]-p[1])+p[0]: c=not c
        return c
    x0,x1=min(p[0] for p in pts),max(p[0] for p in pts)
    y0,y1=min(p[1] for p in pts),max(p[1] for p in pts)
    nx=max(1,math.ceil((x1-x0)/1.2)); ny=max(1,math.ceil((y1-y0)/1.2))
    for i in range(nx):
        for j in range(ny):
            xa,xb=x0+(x1-x0)*i/nx,x0+(x1-x0)*(i+1)/nx
            ya,yb=y0+(y1-y0)*j/ny,y0+(y1-y0)*(j+1)/ny
            if inside((xa+xb)/2,(ya+yb)/2) or any(xa<=p[0]<=xb and ya<=p[1]<=yb for p in pts):
                s.B.g.quad("wall",P(s.T(xa,ya),h),P(s.T(xb,ya),h),P(s.T(xb,yb),h),P(s.T(xa,yb),h),normal=[0,1,0])
def _panelize(s):
    g=s.B.g; _tri=g.triangle; _quadg=g.quad
    def tri(mat,a,b,c,uv_a=(0,0),uv_b=(1,0),uv_c=(1,1),normal=None):
        if max(math.dist(a,b),math.dist(b,c),math.dist(c,a))<=1.25:
            return _tri(mat,a,b,c,uv_a,uv_b,uv_c,normal)
        def mid(p,q): return [(p[i]+q[i])/2 for i in range(3)]
        def miduv(p,q): return ((p[0]+q[0])/2,(p[1]+q[1])/2)
        ab,bc,ca=mid(a,b),mid(b,c),mid(c,a)
        uab,ubc,uca=miduv(uv_a,uv_b),miduv(uv_b,uv_c),miduv(uv_c,uv_a)
        tri(mat,a,ab,ca,uv_a,uab,uca,normal); tri(mat,ab,b,bc,uab,uv_b,ubc,normal)
        tri(mat,ca,bc,c,uca,ubc,uv_c,normal); tri(mat,ab,bc,ca,uab,ubc,uca,normal)
    def quadp(mat,a,b,c,d,u=1,v=1,normal=None):
        n=max(1,math.ceil(max(math.dist(a,b),math.dist(d,c))/1.2))
        m=max(1,math.ceil(max(math.dist(b,c),math.dist(a,d))/1.2))
        def pt(i,j):
            t,w=i/n,j/m
            return [(a[k]*(1-t)+b[k]*t)*(1-w)+(d[k]*(1-t)+c[k]*t)*w for k in range(3)]
        g.triangle=_tri
        try:
            for i in range(n):
                for j in range(m):
                    _quadg(mat,pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1),u/n,v/m,normal)
        finally: g.triangle=tri
    g.triangle=tri; g.quad=quadp

def massing(s):
    plinth(s)
    # Stone first story (ashlar texture, wall mat) vs cream shaped-shingle
    # upper (trim secondary) -- was one plain cream band.
    walls(s,-8.4,8.4,-5.6,5.6,0,3.4,"wall")
    walls(s,-8.4,8.4,-5.6,5.6,3.4,7.4,"trim")
    band(s,-8.4,8.4,-5.6,5.6,3.28,3.62,"trim",0.14)      # flared skirt base
    for h in (4.15,4.95,5.75,6.55):                       # shaped-shingle bands,
        band(s,-8.4,8.4,-5.6,5.6,h,h+0.10,"roof",0.05)    # contrasting square rows
    hip(s,-8.4,8.4,-5.6,5.6,7.4,10.7,4.8)
    # Gabled ells: front (Palladian), left side, right/rear.
    walls(s,-3.2,1.2,-6.4,-2.0,0,3.4,"wall"); walls(s,-3.2,1.2,-6.4,-2.0,3.4,8.2,"trim")
    gable(s,-3.2,1.2,-6.4,-2.0,8.2,10.9,axis="v",gmat="trim")
    walls(s,-8.4,-4.2,-5.6,0.8,3.4,8.3,"trim")
    gable(s,-8.4,-4.2,-5.6,0.8,8.3,11.0,axis="u",gmat="trim")
    walls(s,4.2,8.4,1.2,5.6,3.4,8.0,"trim")
    gable(s,4.2,8.4,1.2,5.6,8.0,10.5,axis="u",gmat="trim")
    for h in (4.95,5.75,6.55):
        band(s,-3.2,1.2,-6.4,-2.0,h,h+0.10,"roof",0.05)
    # Round tower right front: stone lower, shingle upper, conical cap.
    s.cyl(6.6,-4.4,2.38,0,3.4,mat="wall",seg=16)
    s.cyl(6.6,-4.4,2.34,3.4,9.0,mat="trim",seg=16)
    s.cyl(6.6,-4.4,2.52,3.28,3.62,mat="trim",seg=16)
    s.cyl(6.6,-4.4,2.50,6.85,7.15,mat="trim",seg=16)
    s.cyl(6.6,-4.4,2.56,8.72,9.02,mat="trim",seg=16)   # bracket ring
    s.cone(6.6,-4.4,2.78,9.0,12.35,seg=16); finial(s,6.6,-4.4,12.15,12.8)
    # Outset corner gazebo left front: stone base, open columns, hip/cone.
    s.cyl(-7.6,-6.0,1.95,0,0.95,mat="wall",seg=16)
    s.cyl(-7.6,-6.0,2.05,0.95,1.12,mat="trim",seg=16)
    for i in range(7):
        a=math.pi*(0.05+0.9*i/6)
        col(s,-7.6+1.72*math.cos(a),-6.0-1.72*math.sin(a),1.12,4.35,r=0.13)
    s.cyl(-7.6,-6.0,2.02,4.18,4.48,mat="trim",seg=16)  # fascia bands
    s.cone(-7.6,-6.0,2.32,4.45,6.95,seg=16); finial(s,-7.6,-6.0,6.8,7.4)
def openings(s):
    for cu in (-6.2,-4.6,2.6,4.4):   # front, stone story + upper
        op(s,cu,-5.6,1.15,1.15,3.05,0,-1)
        op(s,cu,-5.6,1.05,4.25,6.7,0,-1)
    door(s,-1.0,-6.4,1.25,0,-1,h0=0.95,h1=3.3)
    op(s,-2.35,-6.4,0.95,1.15,3.05,0,-1); op(s,0.35,-6.4,0.95,1.15,3.05,0,-1)
    for cu in (-6,-2,2,6):
        op(s,cu,5.6,1.1,1.15,3.05,0,1); op(s,cu,5.6,1.0,4.25,6.7,0,1)
    for cv in (-3,0,3):
        op(s,-8.4,cv,1.1,1.15,3.05,-1,0); op(s,-8.4,cv,1.0,4.25,6.7,-1,0)
    for cv in (-1,3):
        op(s,8.4,cv,1.1,1.15,3.05,1,0); op(s,8.4,cv,1.0,4.25,6.7,1,0)
    for h0,h1 in [(1.2,3.0),(4.3,6.7),(7.35,8.7)]:   # tower, 3 levels
        op(s,6.6,-6.78,1.1,h0,h1,0,-1)
        op(s,4.95,-6.05,0.9,h0,h1,-0.7,-0.71); op(s,8.25,-6.05,0.9,h0,h1,0.7,-0.71)
    # Palladianesque gable groups: arched centre, side sash, Doric dividers,
    # flared heads.
    arch(s,-1.0,-6.4,-1,1.2,8.45,10.45)
    for du in (-1.45,1.45): op(s,-1.0+du,-6.4,0.8,8.45,9.95,0,-1)
    for du in (-0.78,0.78): col(s,-1.0+du,-6.52,8.45,10.05,r=0.09)
    poly_face(s,-1.0,-6.4,[(-2.15,10.42),(2.15,10.42),(0,10.92)],0,-1,"trim",off=0.05)
    arch(s,-6.3,-5.6,-1,1.1,8.5,10.35)
    for du in (-1.3,1.3): op(s,-6.3+du,-5.6,0.75,8.5,9.85,0,-1)
    arch(s,6.3,5.6,1,1.05,8.2,9.95)
    for du in (-1.25,1.25): op(s,6.3+du,5.6,0.75,8.2,9.6,0,1)
def details(s):
    # CURVED wrap porch (was squared): stone deck/walls following an arc
    # from gazebo, across the facade, around the right side past the ell.
    outer=[(-7.6,-7.95),(-5.2,-8.25),(-2.4,-8.42),(0.6,-8.42),(3.6,-8.25),
           (6.2,-7.95),(8.3,-7.05),(9.25,-5.2),(9.35,-2.6),(9.35,0.4)]
    inner=[(8.4,0.4),(8.4,-5.6),(-5.8,-5.6),(-7.6,-5.6)]
    s.prism(outer+inner,0,0.95,mat="wall",cap="trim")   # stone porch walls
    # Segmented porch roof + fascia following the curve.
    for a,b in zip(outer,outer[1:]):
        ia=(max(-5.8,min(8.4,a[0])),-5.6 if a[1]<-5.6 else a[1])
        ib=(max(-5.8,min(8.4,b[0])),-5.6 if b[1]<-5.6 else b[1])
        if a[0]>8.4: ia=(8.4,a[1])
        if b[0]>8.4: ib=(8.4,b[1])
        quad(s,(a[0],a[1],3.82),(b[0],b[1],3.82),(ib[0],ib[1],4.28),(ia[0],ia[1],4.28))
        segp(s,a,b,3.52,3.82,"trim",0.05)
    # Doric column GROUPS along the curve, stone bases.
    for (u,v) in [(-5.2,-7.9),(-2.4,-8.05),(0.6,-8.05),(3.6,-7.9),(8.95,-5.2),(9.0,-2.6)]:
        for du,dv in ((-0.34,0),(0.34,0)):
            s.box(u+du-0.24,u+du+0.24,v+dv-0.24,v+dv+0.24,0.95,1.30,"wall")
            col(s,u+du,v+dv,1.30,3.82,r=0.14)
    rail_pts(s,[(-7.3,-7.75),(-5.9,-7.95)],1.12)
    rail_pts(s,[(-4.5,-8.08),(-3.1,-8.12)],1.12)
    rail_pts(s,[(-1.7,-8.12),(-0.1,-8.12)],1.12)
    rail_pts(s,[(1.3,-8.12),(2.9,-8.05)],1.12)
    rail_pts(s,[(4.3,-7.95),(5.9,-7.8)],1.12)
    rail_pts(s,[(9.05,-4.5),(9.08,-3.3)],1.12)
    # Pediment gablets over entrances on the porch roof.
    for cu in (-1.0,3.6):
        poly_face(s,cu,-8.35,[(-1.15,3.82),(1.15,3.82),(0,4.75)],0,-1,"trim",off=0.05)
        quad(s,(cu-1.2,-8.45,3.82),(cu,-8.45,4.78),(cu,-6.6,4.55),(cu-1.2,-6.6,3.95))
        quad(s,(cu+1.2,-8.45,3.82),(cu+1.2,-6.6,3.95),(cu,-6.6,4.55),(cu,-8.45,4.78))
    s.box(-1.9,0.0,-9.35,-8.42,0,0.5,"wall")           # entrance steps
    s.box(7.4,8.8,-8.75,-7.85,0,0.5,"wall")
    # Small open balcony left of tower, Doric supports (documented).
    s.box(2.7,5.1,-7.05,-5.6,4.28,4.48,"trim")
    for u in (3.0,4.8): col(s,u,-6.85,4.48,6.95,r=0.13)
    rail_u(s,2.85,4.95,-6.92,4.48)
    shed_v(s,2.6,5.2,-7.2,-5.5,6.95,7.30,over=0.15)
    band(s,-8.4,8.4,-5.6,5.6,7.12,7.42,"trim",0.08)
    # No chimneys: original stone chimneys absent after 1976 move.

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
               "Eave 7.4m/total 12.8m (turret finial) from nomination/photos.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
