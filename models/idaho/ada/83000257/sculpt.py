#!/usr/bin/env python3
"""Pierce-Borah House (83000257), W of Garden City off US 26 -- hand-built.
Evidence (NPS Section 7 + Photos, cache-tranche2-33; matches README/JUDGE):
Queen Anne cottage, seven steep gables, flared eaves, individually
decorated bargeboards, short ells from hipped main block, gables two
each north/south/east, square two-story tent-roofed tower behind left
of entrance, low conical turret over gazebo porch SE corner, taller
thinner conical cap over round bay, each cap own finial/brackets,
lower clapboard, upper shaped shingles, Palladian window variants,
Doric porch columns/pilasters, pergola to front walk, cresting lost.
Stage-6 final: shallow main hip + narrow separated gables (was merged
roof mass), thick bargeboards/pendants, distinct tent tower, pergola
added, white clapboard + cream secondary, inset quiet plinth.
Plain dark accent sash proud of walls; clapboard texture carries wall
colour, baseColorFactor white/default; trim cream secondary.
"""
import math, sys
from pathlib import Path
REF="83000257"; NAME="Pierce-Borah House"; GERS="4604c429-c53b-4776-b2c5-bd03910bf248"
ANG=-19.1; EAVE=5.8; TOTAL=10.8
WALL=[0.94, 0.92, 0.86, 1]; ROOF=[0.40, 0.36, 0.32, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-116.3035185, 43.65892075)
FOOTPRINTS=[{'gersId': '4604c429-c53b-4776-b2c5-bd03910bf248', 'version': 2, 'outline': [[-116.30342, 43.658843], [-116.303375, 43.658938], [-116.303617, 43.658998], [-116.303662, 43.658904], [-116.30342, 43.658843]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000f33cb83b6b135dc06919a9f754d4454023dbf97e6a135dc0bb0b941458d445409e60ff756e135dc09010e50b5ad445406ec2bd326f135dc00f9a5df756d44540f33cb83b6b135dc06919a9f754d44540",ANCHOR[0],ANCHOR[1])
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

def barge(s,cu,v,sgn,half,eave,peak):
    # Decorated bargeboards: thick rake strips + peak pendant, both slopes.
    poly_face(s,cu,v,[(-half-0.22,eave-0.15),(-half+0.18,eave-0.15),(0.20,peak),(-0.20,peak)],0,sgn,"trim",off=0.10)
    poly_face(s,cu,v,[(half-0.18,eave-0.15),(half+0.22,eave-0.15),(0.20,peak),(-0.20,peak)],0,sgn,"trim",off=0.10)
    s.box(cu-0.09,cu+0.09,v+sgn*0.02-0.09,v+sgn*0.02+0.09,peak-0.55,peak+0.18,"trim")
def barge_e(s,u,cv,sgn,half,eave,peak):
    poly_face(s,u,cv,[(-half-0.22,eave-0.15),(-half+0.18,eave-0.15),(0.20,peak),(-0.20,peak)],sgn,0,"trim",off=0.10)
    poly_face(s,u,cv,[(half-0.18,eave-0.15),(half+0.22,eave-0.15),(0.20,peak),(-0.20,peak)],sgn,0,"trim",off=0.10)
    s.box(u+sgn*0.02-0.09,u+sgn*0.02+0.09,cv-0.09,cv+0.09,peak-0.55,peak+0.18,"trim")
def side_gable(s,cu,sgn):
    # Narrow steep ell, separated from neighbours (was merged roof mass).
    v0,v1=(3.2,5.55) if sgn>0 else (-5.55,-3.2)
    walls(s,cu-1.7,cu+1.7,v0,v1,0,3.5,"wall")
    walls(s,cu-1.7,cu+1.7,v0,v1,3.5,6.0,"trim")
    gable(s,cu-1.7,cu+1.7,v0,v1,6.0,8.65,axis="v",over=0.42,gmat="trim")
    barge(s,cu,sgn*5.55,sgn,1.7,6.0,8.65)
    arch(s,cu,sgn*5.55,sgn,0.95,6.35,8.05)
    for du in (-1.05,1.05): op(s,cu+du,sgn*5.55,0.85,1.1,3.0,0,sgn)
    op(s,cu,sgn*5.55,1.0,3.9,5.6,0,sgn)
def massing(s):
    plinth(s)
    # Cottage scale restored: shallow main hip, lower ridges (was
    # roof-dominated); white clapboard lower, cream shaped-shingle upper.
    walls(s,-9.6,9.6,-5.0,5.0,0,3.5,"wall")
    walls(s,-9.6,9.6,-5.0,5.0,3.5,5.8,"trim")
    band(s,-9.6,9.6,-5.0,5.0,3.38,3.66,"trim",0.12)
    hip(s,-9.6,9.6,-5.0,5.0,5.8,7.7,4.6,over=0.55)   # flared eaves
    for cu in (-6.4,-1.6): side_gable(s,cu,-1); side_gable(s,cu,1)  # 4 gables
    # Front (east) entrance ell gable + rear (west) gable.
    walls(s,6.8,10.1,-3.2,0.4,0,3.5,"wall"); walls(s,6.8,10.1,-3.2,0.4,3.5,6.3,"trim")
    gable(s,6.8,10.1,-3.2,0.4,6.3,9.3,axis="u",over=0.42,gmat="trim")
    barge_e(s,10.1,-1.4,1,1.8,6.3,9.3)
    walls(s,-10.1,-7.4,-1.6,1.6,0,3.5,"wall"); walls(s,-10.1,-7.4,-1.6,1.6,3.5,6.0,"trim")
    gable(s,-10.1,-7.4,-1.6,1.6,6.0,8.8,axis="u",over=0.4,gmat="trim")
    barge_e(s,-10.1,0,-1,1.6,6.0,8.8)
    # Seventh gable: steep front dormer, separated, bargeboarded.
    walls(s,2.2,4.2,-5.35,-3.6,5.3,6.9,"trim")
    gable(s,2.2,4.2,-5.35,-3.6,6.9,8.25,axis="v",over=0.35,gmat="trim")
    barge(s,3.2,-5.35,-1,1.0,6.9,8.25)
    # Square two-story tent-roofed tower: distinct, pilasters, brackets.
    walls(s,3.9,7.1,1.8,5.0,0,3.5,"wall"); walls(s,3.9,7.1,1.8,5.0,3.5,8.2,"trim")
    for u,v in [(3.9,1.8),(7.1,1.8),(3.9,5.0),(7.1,5.0)]:
        s.box(u-0.18,u+0.18,v-0.18,v+0.18,0,8.2,"trim")
    band(s,3.9,7.1,1.8,5.0,7.82,8.2,"trim",0.16)
    u=4.15
    while u<=6.9:
        s.box(u-0.07,u+0.07,4.98,5.30,7.42,7.86,"trim"); u+=0.55
    s.pyramid(5.5,3.4,1.92,1.92,8.2,10.42)
    finial(s,5.5,3.4,10.25,10.8)
    # Low conical gazebo porch turret (SE) + taller thinner round bay.
    s.cyl(8.7,-4.2,1.78,0,0.8,mat="trim",seg=16)
    for i in range(6):
        a=math.pi*(0.05+0.9*i/5)
        col(s,8.7+1.55*math.cos(a),-4.2-1.55*math.sin(a),0.8,3.45,r=0.12)
    s.cyl(8.7,-4.2,1.86,3.28,3.56,mat="trim",seg=16)
    s.cone(8.7,-4.2,2.08,3.5,6.05,seg=16); finial(s,8.7,-4.2,5.9,6.45)
    s.cyl(7.5,4.55,1.55,0,3.5,mat="wall",seg=16)
    s.cyl(7.5,4.55,1.52,3.5,5.7,mat="trim",seg=16)
    s.cyl(7.5,4.55,1.72,5.5,5.78,mat="trim",seg=16)   # flared eave ring
    s.cone(7.5,4.55,1.88,5.7,8.5,seg=16); finial(s,7.5,4.55,8.35,8.9)
def openings(s):
    # Front gable Palladian triple + geometric shingle panel below.
    arch_e(s,10.1,-1.4,1,1.05,7.15,8.95)
    for dv in (-1.05,1.05): op(s,10.1,-1.4+dv,0.72,7.15,8.45,1,0)
    poly_face(s,10.1,-1.4,[(-1.45,6.35),(1.45,6.35),(1.1,7.05),(-1.1,7.05)],1,0,"roof",off=0.06)
    door(s,10.1,-1.4,1.2,1,0,h0=0.8,h1=3.15)
    op(s,10.1,-2.75,0.95,1.1,3.0,1,0); op(s,10.1,-0.05,0.95,1.1,3.0,1,0)
    op(s,10.1,-1.4,1.0,4.0,5.85,1,0)
    op(s,-10.1,0,1.0,1.1,3.0,-1,0); op(s,-10.1,0,0.95,6.35,7.95,-1,0)
    op(s,3.2,-5.35,0.85,5.65,6.75,0,-1)
    for h0,h1 in [(1.1,3.0),(3.9,5.55)]:
        for cu in (-8.8,2.6,5.4): op(s,cu,-5.0,1.05,h0,h1,0,-1)
        for cu in (-8.8,2.2): op(s,cu,5.0,1.05,h0,h1,0,1)
        op(s,-9.6,-3.6,1.05,h0,h1,-1,0); op(s,-9.6,3.6,1.05,h0,h1,-1,0)
    for h0,h1 in [(1.2,3.05),(4.1,5.8),(6.35,7.85)]:  # tower, two faces
        op(s,5.5,5.0,1.1,h0,h1,0,1); op(s,7.1,3.4,1.1,h0,h1,1,0)
    for h0,h1 in [(1.2,3.0),(3.95,5.5)]:              # round bay
        op(s,7.5,6.1,1.0,h0,h1,0,1)
        op(s,6.4,5.65,0.85,h0,h1,-0.7,0.71); op(s,8.6,5.65,0.85,h0,h1,0.7,0.71)
def details(s):
    # Front porch: deck, Doric columns/pilasters, rail, shed roof, steps.
    s.box(6.6,10.45,-5.7,-3.3,0,0.8,"trim")
    shed_v(s,6.5,10.6,-5.95,-3.2,3.35,3.72,over=0.15)
    for u in (7.0,8.7,10.25): col(s,u,-5.42,0.8,3.35,r=0.15)
    rail_u(s,7.25,8.45,-5.42,0.8); rail_v(s,10.35,-5.42,-3.6,0.8)
    s.box(9.7,11.0,-4.7,-3.65,0,0.42,"trim")
    band(s,-9.6,9.6,-5.0,5.0,5.52,5.8,"trim",0.08)
    # PERGOLA to front walk (was absent): two Doric columns, beams, rafters.
    for v in (-2.7,-0.1):
        s.box(11.75,12.35,v-0.3,v+0.3,0,0.35,"trim")
        col(s,12.05,v,0.35,3.05,r=0.21)
    s.box(11.82,12.28,-3.25,0.45,3.05,3.38,"trim")          # main beam
    s.box(10.55,12.55,-2.92,-2.48,3.38,3.62,"trim")         # side beams
    s.box(10.55,12.55,-0.32,0.12,3.38,3.62,"trim")
    v=-3.15
    while v<=0.4:                                            # open rafters
        s.box(10.7,12.75,v-0.07,v+0.07,3.62,3.82,"trim"); v+=0.59
    # No chimney/cresting: cresting lost, none documented standing.

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
               "Eave 5.8m/total 10.8m (tower finial) from nomination/photos.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
