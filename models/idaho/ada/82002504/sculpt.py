#!/usr/bin/env python3
"""Murphy, Daniel F., House (82002504), 1608 N. 9th St., Boise -- hand-built.
Evidence (NPS Section 7 + Photos, cache-tranche2-33; matches README/JUDGE):
two-story sawn coursed ashlar Boise sandstone, 57x30 ft, L-plan with
hip-roofed street outset and square front porch in the L intersection,
Roman Doric porch columns supporting second-story corner balcony
balustrade, quarry-faced foundation, molded water table + sill course
coping, large lower double-hung multi-paned upper sash, upper double
casements with bracketed bevelled sills, east butt-shingle upper wall
flaring at floor line, carved exposed rafters, crenellated pressed-
metal cresting on street ridge, central sandstone chimney, picture
window in porch street wall, rear corner porch, north side door.
Stage-6 final: true L massing + two hips (was plain rectangle),
balcony/porch in the intersection, connected cresting, butt-shingle
east wall with flare/courses, dense rafter tails, inset quiet plinth.
Plain dark accent sash proud of walls; ashlar texture carries wall
colour, baseColorFactor white/default; trim cream secondary.
"""
import math, sys
from pathlib import Path
REF="82002504"; NAME="Murphy, Daniel F., House"; GERS="df026301-e37c-41db-bb8c-3e4788479f47"
ANG=0; EAVE=7.0; TOTAL=9.6
WALL=[0.72, 0.61, 0.48, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="ashlar"
ANCHOR=(-116.198423, 43.628729)
FOOTPRINTS=[{'gersId': 'df026301-e37c-41db-bb8c-3e4788479f47', 'version': 2, 'outline': [[-116.19853, 43.628684], [-116.198316, 43.628684], [-116.198316, 43.628774], [-116.19853, 43.628774], [-116.19853, 43.628684]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000098512cb7b40c5dc05dc2a1b778d0454082919735b10c5dc05dc2a1b778d0454082919735b10c5dc09d499baa7bd0454098512cb7b40c5dc09d499baa7bd0454098512cb7b40c5dc05dc2a1b778d04540",ANCHOR[0],ANCHOR[1])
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
    # True L-plan (was plain rectangle): main block east + hip-roofed outset
    # toward street (west/north), square porch in the L intersection (SW).
    walls(s,-1.5,8.5,-4.9,4.9,0,1.05,"roof")      # quarry-faced foundation
    walls(s,-1.5,8.5,-4.9,4.9,1.05,7.0,"wall")    # coursed ashlar
    walls(s,-8.5,-1.5,0.6,4.9,0,1.05,"roof")
    walls(s,-8.5,-1.5,0.6,4.9,1.05,7.0,"wall")
    hip(s,-1.5,8.5,-4.9,4.9,7.0,9.25,3.1)         # main hip
    hip(s,-8.5,-1.5,0.6,4.9,7.0,9.05,1.9)         # outset hip, valley between
    # East/rear butt-shingle upper wall: roof-tone panel, flared skirt at
    # floor line, horizontal shingle courses (was absent).
    segp(s,(8.5,-4.9),(8.5,4.9),3.75,7.0,"roof",0.06)
    quad(s,(8.95,-4.9,3.35),(8.95,4.9,3.35),(8.56,4.9,3.85),(8.56,-4.9,3.85),"roof")
    for h in (4.35,5.05,5.75,6.45):
        segp(s,(8.5,-4.9),(8.5,4.9),h,h+0.09,"trim",0.10)
    # Square L-porch: stone porch walls/coping, Roman Doric columns,
    # entablature, second-story corner balcony with dense balustrade.
    s.box(-8.5,-1.5,-4.9,0.6,0,1.05,"wall")
    s.box(-8.62,-1.38,-5.02,0.72,1.05,1.20,"trim")
    for u in (-8.0,-5.0,-2.0): col(s,u,-4.45,1.20,4.20,r=0.26)
    col(s,-8.0,-1.9,1.20,4.20,r=0.26); col(s,-8.0,0.15,1.20,4.20,r=0.26)
    s.box(-8.62,-1.38,-4.85,-4.05,4.20,4.48,"trim")
    s.box(-8.62,-7.82,-4.85,0.72,4.20,4.48,"trim")
    s.box(-8.62,-1.38,-5.02,0.72,4.48,4.66,"trim")   # balcony deck
    rail_u(s,-8.45,-1.65,-4.72,4.66); rail_v(s,-8.45,-4.72,0.45,4.66)
    rail_u(s,-8.3,-5.7,-4.45,1.20); rail_u(s,-4.3,-2.3,-4.45,1.20)
    rail_v(s,-8.0,-4.15,-2.2,1.20)
    s.box(-6.1,-3.9,-6.1,-5.02,0,0.55,"wall")        # steps
    s.box(-5.8,-4.2,-5.55,-5.02,0.55,1.05,"trim")
    # Enclosed rear corner porch (NE), square Doric posts, hipped cap.
    walls(s,6.6,8.5,4.9,5.75,0,3.35,"wall",sides="NEW")
    hip(s,6.6,8.5,4.9,5.75,3.35,4.25,0.45,over=0.28)
def openings(s):
    # Large lower double-hung, multi-paned upper sash; upper double
    # casements with bracketed bevelled sills (street/south).
    for cu in (1.0,4.0,7.0):
        op(s,cu,-4.9,1.45,1.55,3.95,0,-1,vert=True)
        for du in (-0.48,0.48): op(s,cu+du,-4.9,0.78,4.75,6.6,0,-1,vert=True)
        s.box(cu-1.05,cu+1.05,-5.22,-4.86,4.40,4.62,"trim")
        for du in (-0.75,0.75): s.box(cu+du-0.09,cu+du+0.09,-5.18,-4.88,4.05,4.40,"trim")
    for cv in (-2.4,1.4):  # west outset face
        op(s,-8.5,cv+2.6,1.35,1.55,3.95,-1,0,vert=True)
        for dv in (-0.45,0.45): op(s,-8.5,cv+2.6+dv,0.74,4.75,6.6,-1,0,vert=True)
    for cu in (-6.5,-3.5,1.5,4.5):  # north
        op(s,cu,4.9,1.25,1.55,3.9,0,1,vert=True)
        op(s,cu,4.9,1.05,4.75,6.6,0,1)
    door(s,7.0,4.9,1.05,0,1)         # north side doorway
    for cv in (-3.0,0.0,3.0):        # east, through butt shingles above
        op(s,8.62,cv,1.2,1.55,3.7,1,0,vert=True)
        op(s,8.62,cv,1.05,4.75,6.6,1,0)
    # Porch: picture window in street-facing porch wall, south main door,
    # balcony door above.
    op(s,-5.0,0.6,1.55,1.35,3.45,0,-1)
    door(s,-1.5,-2.2,1.15,-1,0,h0=1.20,h1=3.75)
    door(s,-1.5,-2.2,1.05,-1,0,h0=4.66,h1=6.75)
    op(s,-5.0,0.6,1.2,4.75,6.6,0,-1,vert=True)
    op(s,7.55,5.75,1.0,1.3,2.9,0,1)
def details(s):
    band(s,-1.5,8.5,-4.9,4.9,1.05,1.32,"trim",0.08)   # molded water table
    band(s,-8.5,-1.5,0.6,4.9,1.05,1.32,"trim",0.08)
    band(s,-1.5,8.5,-4.9,4.9,4.08,4.32,"trim",0.08)   # projecting sill course
    band(s,-8.5,-1.5,0.6,4.9,4.08,4.32,"trim",0.08)
    # Carved exposed rafter tails, dense, all eaves (was absent/token).
    u=-1.2
    while u<=8.3:
        s.box(u-0.08,u+0.08,-5.38,-4.86,6.66,6.96,"trim")
        s.box(u-0.08,u+0.08,4.86,5.38,6.66,6.96,"trim"); u+=0.62
    u=-8.2
    while u<=-1.8:
        s.box(u-0.08,u+0.08,4.86,5.38,6.66,6.96,"trim")
        s.box(u-0.08,u+0.08,0.12,0.64,6.66,6.96,"trim"); u+=0.62
    v=-4.6
    while v<=4.7:
        s.box(8.46,8.98,v-0.08,v+0.08,6.66,6.96,"trim"); v+=0.62
    # Crenellated pressed-metal cresting: connected base rail + teeth on
    # the street-facing (outset) ridge, capped at total height (was tokens).
    s.box(-6.7,-3.3,2.66,2.84,9.02,9.20,"trim")
    u=-6.6
    while u<=-3.4:
        s.box(u-0.11,u+0.11,2.65,2.85,9.20,9.60,"trim"); u+=0.44
    s.chimney(3.5,0,8.1,9.6,w=1.0,mat="wall")  # central quarry sandstone

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.2,shed_v_step=1.2); _panelize(s)
    massing(s); openings(s); details(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
               "Eave 7.0m/total 9.6m (chimney/cresting) from nomination/photos.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
