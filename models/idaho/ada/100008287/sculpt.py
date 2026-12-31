#!/usr/bin/env python3
"""Buckner, Aurelius and Dorothy, House (100008287) -- hand-built from NRHP nomination Section 7 + photos.
Evidence: Completed 1911, one-and-a-half-storey Craftsman bungalow, low-pitched cross-gable roof, open eaves with exposed rafter tails, full-width front porch, original main body about 25x43 ft; concrete foundation, painted-brick porch base/piers, weatherboard, composition shingles, interior brick chimney; west front-gable porch on paired columns over battered brick piers; large rear two-storey addition under construction at nomination.
Match: Point-in candidate 0, 128.5 m2, 13.2x9.7 m, matches the original bungalow body; the documented 36-ft rear addition extends beyond this outline, hence too-small. Rear addition shown compressed within the outline.
No procedural generator; explicit dimensions below. Plain dark sash proud
of walls; wall texture carries colour, baseColorFactor left white/default.
"""
import json, math, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
for _p in HERE.parents:
    if (_p / "pipeline" / "sculpt_lib.py").exists():
        sys.path.insert(0, str(_p / "pipeline")); sys.path.insert(0, str(_p / "pipeline" / "manual")); break
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P

REF = '100008287'; NAME = 'Buckner, Aurelius and Dorothy, House'; GERS = 'e05c890f-2021-4d12-b1a2-76d41d6d23b8'
ANG = 0; EAVE = 3.6; TOTAL = 7.4
WALL = [0.78, 0.8, 0.78]; ROOF = [0.34, 0.34, 0.35]; ACCENT = [0.10, 0.14, 0.18]
TEXTURE = 'clapboard'
ANCHOR = [-116.21185399999999, 43.62966]
FOOTPRINTS = [{'gersId': 'e05c890f-2021-4d12-b1a2-76d41d6d23b8', 'version': 2, 'outline': [[-116.211936, 43.629616], [-116.211772, 43.629616], [-116.211772, 43.629704], [-116.211936, 43.629704], [-116.211936, 43.629616]], 'wkb_hex': '010300000001000000050000001536035c900d5dc0e884d04197d04540588d25ac8d0d5dc0e884d04197d04540588d25ac8d0d5dc0871403249ad045401536035c900d5dc0871403249ad045401536035c900d5dc0e884d04197d04540'}]

def P3(s, u, v, h): return P(s.T(u, v), h)
def segp(s, p, q, h0, h1, mat="wall", off=0.0):
    n = max(1, int(math.hypot(q[0]-p[0], q[1]-p[1]) / 1.2))
    for i in range(n):
        a = (p[0]+(q[0]-p[0])*i/n, p[1]+(q[1]-p[1])*i/n)
        b = (p[0]+(q[0]-p[0])*(i+1)/n, p[1]+(q[1]-p[1])*(i+1)/n)
        s.seg(a, b, h0, h1, mat, off)
def walls(s, u0, u1, v0, v1, h0, h1, mat="wall", sides="NESW"):
    if "N" in sides: segp(s, (u0, v1), (u1, v1), h0, h1, mat)
    if "S" in sides: segp(s, (u1, v0), (u0, v0), h0, h1, mat)
    if "E" in sides: segp(s, (u1, v0), (u1, v1), h0, h1, mat)
    if "W" in sides: segp(s, (u0, v1), (u0, v0), h0, h1, mat)
def band(s, u0, u1, v0, v1, h0, h1, mat="trim"):
    for p, q in [((u0,v1),(u1,v1)),((u1,v0),(u0,v0)),((u1,v0),(u1,v1)),((u0,v1),(u0,v0))]:
        segp(s, p, q, h0, h1, mat, 0.06)
def _quad(s, a, b, c, d, mat="roof"):
    n = max(1, int(math.hypot(b[0]-a[0], b[1]-a[1]) / 1.2))
    for i in range(n):
        t0, t1 = i/n, (i+1)/n
        def L(p, q, t): return (p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t, p[2]+(q[2]-p[2])*t)
        s.B.roof_quad(mat, (s.T(*L(a,b,t0)[:2]), L(a,b,t0)[2]), (s.T(*L(a,b,t1)[:2]), L(a,b,t1)[2]),
                      (s.T(*L(d,c,t1)[:2]), L(d,c,t1)[2]), (s.T(*L(d,c,t0)[:2]), L(d,c,t0)[2]))
def gable(s, u0, u1, v0, v1, eave, ridge, axis="u", over=0.3):
    if axis == "u":
        vm = (v0+v1)/2
        _quad(s, (u0-over,v0-over,eave),(u1+over,v0-over,eave),(u1+over,vm,ridge),(u0-over,vm,ridge))
        _quad(s, (u1+over,v1+over,eave),(u0-over,v1+over,eave),(u0-over,vm,ridge),(u1+over,vm,ridge))
        for u in (u0, u1): s.B.g.triangle("wall", P3(s,u,v0,eave), P3(s,u,v1,eave), P3(s,u,vm,ridge))
    else:
        um = (u0+u1)/2
        _quad(s, (u1+over,v0-over,eave),(u1+over,v1+over,eave),(um,v1+over,ridge),(um,v0-over,ridge))
        _quad(s, (u0-over,v1+over,eave),(u0-over,v0-over,eave),(um,v0-over,ridge),(um,v1+over,ridge))
        for v in (v0, v1): s.B.g.triangle("wall", P3(s,u0,v,eave), P3(s,u1,v,eave), P3(s,um,v,ridge))
def hip(s, u0, u1, v0, v1, eave, ridge, inset, over=0.3):
    if (u1-u0) >= (v1-v0):
        vm=(v0+v1)/2; a,b=u0+inset,u1-inset
        _quad(s,(u0-over,v0-over,eave),(u1+over,v0-over,eave),(b,vm,ridge),(a,vm,ridge))
        _quad(s,(u1+over,v1+over,eave),(u0-over,v1+over,eave),(a,vm,ridge),(b,vm,ridge))
        s.B.g.triangle("roof",P3(s,u1+over,v0-over,eave),P3(s,u1+over,v1+over,eave),P3(s,b,vm,ridge))
        s.B.g.triangle("roof",P3(s,u0-over,v1+over,eave),P3(s,u0-over,v0-over,eave),P3(s,a,vm,ridge))
    else:
        um=(u0+u1)/2; a,b=v0+inset,v1-inset
        _quad(s,(u1+over,v0-over,eave),(u1+over,v1+over,eave),(um,b,ridge),(um,a,ridge))
        _quad(s,(u0-over,v1+over,eave),(u0-over,v0-over,eave),(um,a,ridge),(um,b,ridge))
        s.B.g.triangle("roof",P3(s,u0-over,v1+over,eave),P3(s,u1+over,v1+over,eave),P3(s,um,b,ridge))
        s.B.g.triangle("roof",P3(s,u1+over,v0-over,eave),P3(s,u0-over,v0-over,eave),P3(s,um,a,ridge))
def shed_v(s, u0, u1, v0, v1, h_v0, h_v1, over=0.25):
    _quad(s,(u0-over,v0-over,h_v0),(u1+over,v0-over,h_v0),(u1+over,v1+over,h_v1),(u0-over,v1+over,h_v1))
def shed_u(s, u0, u1, v0, v1, h_u0, h_u1, over=0.25):
    _quad(s,(u0-over,v1+over,h_u0),(u0-over,v0-over,h_u0),(u1+over,v0-over,h_u1),(u1+over,v1+over,h_u1))
def flat(s, u0, u1, v0, v1, h, parapet):
    if parapet > h: walls(s, u0, u1, v0, v1, h, parapet, "wall")
    nu = max(1, int((u1-u0)/1.2)); nv = max(1, int((v1-v0)/1.2))
    for i in range(nu):
        for j in range(nv):
            s.box(u0+(u1-u0)*i/nu, u0+(u1-u0)*(i+1)/nu, v0+(v1-v0)*j/nv, v0+(v1-v0)*(j+1)/nv, h-0.12, h, "accent")
def pyramid(s, cu, cv, hu, hv, eave, top, mat="roof"): s.pyramid(cu, cv, hu, hv, eave, top, mat)

def porch(s, u0, u1, v0, v1, deck, roofh, edge):
    # Open porch: thin deck slab only (never a solid block), columns on the
    # outer edge, rail, shed roof. Door/windows behind stay visible.
    s.box(u0, u1, v0, v1, max(0.0,deck-0.18), deck, "wall")
    if edge in "EW": shed_u(s, u0, u1, v0, v1, roofh, roofh-0.35) if edge=="E" else shed_u(s, u0, u1, v0, v1, roofh-0.35, roofh)
    else: shed_v(s, u0, u1, v0, v1, roofh-0.35, roofh) if edge=="N" else shed_v(s, u0, u1, v0, v1, roofh, roofh-0.35)
    if edge in "SN":
        vv=v1-0.22 if edge=="N" else v0+0.22
        n=max(2,int((u1-u0)/2.2)); us=[u0+0.25+(u1-u0-0.5)*i/n for i in range(n+1)]
        for u in us: s.column(u, vv, deck, roofh-0.32, 0.11, "trim")
        seg=((u0,vv),(u1,vv)) if edge=="S" else ((u1,vv),(u0,vv))
    else:
        uu=u1-0.22 if edge=="E" else u0+0.22
        n=max(2,int((v1-v0)/2.2)); vs=[v0+0.25+(v1-v0-0.5)*i/n for i in range(n+1)]
        for v in vs: s.column(uu, v, deck, roofh-0.32, 0.11, "trim")
        seg=((uu,v0),(uu,v1)) if edge=="E" else ((uu,v1),(uu,v0))
    s.rail(seg, deck+0.05, deck+0.85, max(9,int(abs(seg[1][0]-seg[0][0]+seg[1][1]-seg[0][1])*4)))

def op(s, seg, t, w, h0, h1): s.win(seg, t, w, h0, h1, "rect", "accent")
def arch(s, seg, t, w, h0, h1): s.win(seg, t, w, h0, h1, "arch", "accent")
def door(s, seg, t, w=1.1): s.win(seg, t, w, 0.15, 2.45, "door", "accent")

def plinth(s, h):
    # Demoted merged-outline remainder: low quiet ground slab, panelized
    # grid cap, no cream trim, no parapet read.
    if h <= 0: return
    h=min(h,0.35)
    kx = 111320*math.cos(math.radians(ANCHOR[1])); a = math.radians(ANG)
    pts = []
    for lon, lat in FOOTPRINTS[0]["outline"][:-1]:
        x, y = (lon-ANCHOR[0])*kx, (lat-ANCHOR[1])*110540
        pts.append((x*math.cos(a)+y*math.sin(a), -x*math.sin(a)+y*math.cos(a)))
    for i in range(len(pts)): segp(s, pts[i], pts[(i+1)%len(pts)], 0, h, PLINTH_MAT)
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
                s.B.g.quad(PLINTH_MAT,P(s.T(xa,ya),h),P(s.T(xb,ya),h),P(s.T(xb,yb),h),P(s.T(xa,yb),h),normal=[0,1,0])

def _quad2(s,u,v,w,h0,h1,nx,ny,mat,off):
    du,dv=-ny,nx
    pts=[(u-du*w/2+nx*off,v-dv*w/2+ny*off,h0),(u+du*w/2+nx*off,v+dv*w/2+ny*off,h0),
         (u+du*w/2+nx*off,v+dv*w/2+ny*off,h1),(u-du*w/2+nx*off,v-dv*w/2+ny*off,h1)]
    s.B.g.quad(mat,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
def op2(s,u,v,w,h0,h1,nx,ny,mat="accent",frame=True):
    if frame: _quad2(s,u,v,w+0.2,h0-0.1,h1+0.1,nx,ny,"trim",0.05)
    _quad2(s,u,v,w,h0,h1,nx,ny,mat,0.08)
    if frame and w>=0.7:
        _quad2(s,u,v,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,nx,ny,"trim",0.1)
def door2(s,u,v,w,nx,ny,h0=0.05,h1=2.45,mat="accent"):
    _quad2(s,u,v,w+0.22,h0-0.02,h1+0.12,nx,ny,"trim",0.05)
    _quad2(s,u,v,w,h0,h1,nx,ny,mat,0.08)
    _quad2(s,u,v,w*0.62,h1-0.85,h1-0.18,nx,ny,"trim",0.1)
    op2(s,u+nx*0.0,v+ny*0.0,w,h1+0.18,h1+0.52,nx,ny)
def arch2(s,u,v,w,h0,h1,nx,ny):
    # Strip-built round arch: vertical accent strips under arc, wide
    # rusticated trim arch band (segment quads) + keystone. No fan fill.
    r=w/2; spring=h1-r; n=9
    for i in range(n):
        x=-r+w*(i+0.5)/n; top=spring+math.sqrt(max(0.0,r*r-x*x))
        du,dv=-ny,nx
        _quad2(s,u+du*x,v+dv*x,w/n+0.02,h0,top,nx,ny,"accent",0.08)
    _quad2(s,u,v,w+0.34,h0-0.05,spring,nx,ny,"trim",0.04)
    # re-cover centre so only side trim shows below spring
    for i in range(n):
        x=-r+w*(i+0.5)/n; top=spring+math.sqrt(max(0.0,r*r-x*x))
        du,dv=-ny,nx
        _quad2(s,u+du*x,v+dv*x,w/n+0.02,h0,top,nx,ny,"accent",0.08)
    for i in range(10):
        a0=math.pi*i/10; a1=math.pi*(i+1)/10; du,dv=-ny,nx
        def pt(rr,a,off):
            x=rr*math.cos(a); return (u+du*x+nx*off, v+dv*x+ny*off, spring+rr*math.sin(a))
        s.B.g.quad("trim",P(s.T(*pt(r+0.02,a0,0.1)[:2]),pt(r+0.02,a0,0.1)[2]),
                   P(s.T(*pt(r+0.02,a1,0.1)[:2]),pt(r+0.02,a1,0.1)[2]),
                   P(s.T(*pt(r+0.34,a1,0.1)[:2]),pt(r+0.34,a1,0.1)[2]),
                   P(s.T(*pt(r+0.34,a0,0.1)[:2]),pt(r+0.34,a0,0.1)[2]),normal=[nx,0,-ny])
    _quad2(s,u,v,0.3,h1-0.1,h1+0.42,nx,ny,"trim",0.12)  # keystone
    _quad2(s,u,v,w+0.3,h0-0.16,h0-0.02,nx,ny,"trim",0.1)
def disc2(s,u,v,d,hc,nx,ny):
    r=d/2; n=9
    for i in range(n):
        x=-r+d*(i+0.5)/n; dy=math.sqrt(max(0.0,r*r-x*x)); du,dv=-ny,nx
        _quad2(s,u+du*x,v+dv*x,d/n+0.02,hc-dy,hc+dy,nx,ny,"accent",0.08)
def tri2(s,u,v,half,h0,h1,nx,ny):
    # Triangular glazing as horizontal bands with trim mullions.
    bands=5
    for i in range(bands):
        ha=h0+(h1-h0)*i/bands; hb=h0+(h1-h0)*(i+1)/bands
        wdt=2*half*(1-(ha-h0)/(h1-h0))
        _quad2(s,u,v,max(0.15,wdt),ha,hb,nx,ny,"accent",0.08)
        _quad2(s,u,v,max(0.15,wdt),hb-0.05,hb,nx,ny,"trim",0.1)
    _quad2(s,u,v,0.09,h0,h1-0.2,nx,ny,"trim",0.1)
def batten(s,u,v,h0,h1,nx,ny,mat="accent"):
    _quad2(s,u,v,0.14,h0,h1,nx,ny,mat,0.06)
def _panelize(s):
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
        g.triangle=_tri
        try:
            for i in range(n):
                for j in range(m):
                    _quad(mat,pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1),u/n,v/m,normal)
        finally:
            g.triangle=tri
    g.triangle=tri; g.quad=quad


PLINTH_MAT='roof'

# --- stage-5 fix helpers: openings proud of exterior with explicit normals ---
def _quad2(s,u,v,w,h0,h1,nx,ny,mat,off):
    du,dv=-ny,nx
    pts=[(u-du*w/2+nx*off,v-dv*w/2+ny*off,h0),(u+du*w/2+nx*off,v+dv*w/2+ny*off,h0),
         (u+du*w/2+nx*off,v+dv*w/2+ny*off,h1),(u-du*w/2+nx*off,v-dv*w/2+ny*off,h1)]
    s.B.g.quad(mat,*[P(s.T(a,b),h) for a,b,h in pts],normal=[nx,0,-ny])
def op2(s,u,v,w,h0,h1,nx,ny,mat="accent",frame=True):
    if frame: _quad2(s,u,v,w+0.2,h0-0.1,h1+0.1,nx,ny,"trim",0.05)
    _quad2(s,u,v,w,h0,h1,nx,ny,mat,0.08)
    if frame and w>=0.7:
        _quad2(s,u,v,w,(h0+h1)/2-0.035,(h0+h1)/2+0.035,nx,ny,"trim",0.1)
def door2(s,u,v,w,nx,ny,h0=0.05,h1=2.45,mat="accent"):
    _quad2(s,u,v,w+0.22,h0-0.02,h1+0.12,nx,ny,"trim",0.05)
    _quad2(s,u,v,w,h0,h1,nx,ny,mat,0.08)
    _quad2(s,u,v,w*0.62,h1-0.85,h1-0.18,nx,ny,"trim",0.1)
    op2(s,u+nx*0.0,v+ny*0.0,w,h1+0.18,h1+0.52,nx,ny)
def arch2(s,u,v,w,h0,h1,nx,ny):
    # Strip-built round arch: vertical accent strips under arc, wide
    # rusticated trim arch band (segment quads) + keystone. No fan fill.
    r=w/2; spring=h1-r; n=9
    for i in range(n):
        x=-r+w*(i+0.5)/n; top=spring+math.sqrt(max(0.0,r*r-x*x))
        du,dv=-ny,nx
        _quad2(s,u+du*x,v+dv*x,w/n+0.02,h0,top,nx,ny,"accent",0.08)
    _quad2(s,u,v,w+0.34,h0-0.05,spring,nx,ny,"trim",0.04)
    # re-cover centre so only side trim shows below spring
    for i in range(n):
        x=-r+w*(i+0.5)/n; top=spring+math.sqrt(max(0.0,r*r-x*x))
        du,dv=-ny,nx
        _quad2(s,u+du*x,v+dv*x,w/n+0.02,h0,top,nx,ny,"accent",0.08)
    for i in range(10):
        a0=math.pi*i/10; a1=math.pi*(i+1)/10; du,dv=-ny,nx
        def pt(rr,a,off):
            x=rr*math.cos(a); return (u+du*x+nx*off, v+dv*x+ny*off, spring+rr*math.sin(a))
        s.B.g.quad("trim",P(s.T(*pt(r+0.02,a0,0.1)[:2]),pt(r+0.02,a0,0.1)[2]),
                   P(s.T(*pt(r+0.02,a1,0.1)[:2]),pt(r+0.02,a1,0.1)[2]),
                   P(s.T(*pt(r+0.34,a1,0.1)[:2]),pt(r+0.34,a1,0.1)[2]),
                   P(s.T(*pt(r+0.34,a0,0.1)[:2]),pt(r+0.34,a0,0.1)[2]),normal=[nx,0,-ny])
    _quad2(s,u,v,0.3,h1-0.1,h1+0.42,nx,ny,"trim",0.12)  # keystone
    _quad2(s,u,v,w+0.3,h0-0.16,h0-0.02,nx,ny,"trim",0.1)
def disc2(s,u,v,d,hc,nx,ny):
    r=d/2; n=9
    for i in range(n):
        x=-r+d*(i+0.5)/n; dy=math.sqrt(max(0.0,r*r-x*x)); du,dv=-ny,nx
        _quad2(s,u+du*x,v+dv*x,d/n+0.02,hc-dy,hc+dy,nx,ny,"accent",0.08)
def tri2(s,u,v,half,h0,h1,nx,ny):
    # Triangular glazing as horizontal bands with trim mullions.
    bands=5
    for i in range(bands):
        ha=h0+(h1-h0)*i/bands; hb=h0+(h1-h0)*(i+1)/bands
        wdt=2*half*(1-(ha-h0)/(h1-h0))
        _quad2(s,u,v,max(0.15,wdt),ha,hb,nx,ny,"accent",0.08)
        _quad2(s,u,v,max(0.15,wdt),hb-0.05,hb,nx,ny,"trim",0.1)
    _quad2(s,u,v,0.09,h0,h1-0.2,nx,ny,"trim",0.1)
def batten(s,u,v,h0,h1,nx,ny,mat="accent"):
    _quad2(s,u,v,0.14,h0,h1,nx,ny,mat,0.06)
def _panelize(s):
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
        g.triangle=_tri
        try:
            for i in range(n):
                for j in range(m):
                    _quad(mat,pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1),u/n,v/m,normal)
        finally:
            g.triangle=tri
    g.triangle=tri; g.quad=quad

def massing(s):
    plinth(s, 0)
    walls(s,-6.4,2.0,-3.8,3.8,0,3.6); gable(s,-6.4,2.0,-3.8,3.8,3.6,6.3,'u')
    walls(s,-4.5,0.5,-4.9,4.9,0,3.4); gable(s,-4.5,0.5,-4.9,4.9,3.4,5.6,'v')
    # rear two-storey addition: lower than before, fenestrated, subordinate
    walls(s,2.0,6.4,-3.4,3.4,0,4.9); gable(s,2.0,6.4,-3.4,3.4,4.9,6.6,'u')
    porch(s,-6.6,-4.6,-3.8,3.8,0.55,3.3,'W')


def openings(s):
    door2(s,-6.4,0,1.1,-1,0)
    op2(s,-6.4,-2.4,1.05,0.95,2.8,-1,0); op2(s,-6.4,2.5,1.05,1.0,2.7,-1,0)
    op2(s,-6.4,-0.75,0.8,4.15,5.5,-1,0); op2(s,-6.4,0.75,0.8,4.15,5.5,-1,0)
    for u in (-4.2,-1.2,1.2):
        op2(s,u,4.9,0.95,1.0,2.75,0,1) if u<0.5 else None
        op2(s,u,-4.9,0.95,1.0,2.75,0,-1) if u<0.5 else None
    for u in (-3.5,0.0):
        op2(s,u,3.8,0.95,1.0,2.75,0,1); op2(s,u,-3.8,0.95,1.0,2.75,0,-1)
    # rear addition fenestration, both floors, three faces
    for u in (3.2,5.2):
        for v,ny in [(3.4,1),(-3.4,-1)]:
            op2(s,u,v,0.95,0.95,2.6,0,ny); op2(s,u,v,0.95,3.15,4.65,0,ny)
    for v in (-1.8,0,1.8):
        op2(s,6.4,v,0.95,0.95,2.6,1,0); op2(s,6.4,v,0.95,3.15,4.65,1,0)
    door2(s,4.2,-3.4,1.05,0,-1)


def details(s):
    s.chimney(1.0,0,4.5,7.0,0.7,'roof')
    # battered painted-brick porch piers (stepped) + paired columns
    for v in (-3.55,3.55):
        s.box(-6.75,-5.95,v-0.42,v+0.42,0,0.45,'roof')
        s.box(-6.68,-6.02,v-0.36,v+0.36,0.45,0.85,'roof')
        s.box(-6.62,-6.08,v-0.30,v+0.30,0.85,1.15,'roof')
        s.column(-6.48,v-0.18,1.15,3.05,0.09,'trim')
        s.column(-6.48,v+0.18,1.15,3.05,0.09,'trim')
    s.box(-6.6,-4.6,-3.8,3.8,0,0.5,'roof')  # painted-brick porch base
    # exposed rafter tails under front/side eaves
    v=-3.6
    while v<=3.65:
        s.box(-6.85,-6.35,v-0.06,v+0.06,3.32,3.48,'trim'); v+=0.72
    u=-6.2
    while u<=1.9:
        s.box(u-0.06,u+0.06,3.75,4.22,3.32,3.48,'trim')
        s.box(u-0.06,u+0.06,-4.22,-3.75,3.32,3.48,'trim'); u+=0.72

def make_sculptor():
    pts = footprint_from_wkb(FOOTPRINTS[0]["wkb_hex"], ANCHOR[0], ANCHOR[1])
    T, th = uv_transform(ANG)
    return UVSculptor(pts, T, yaw=th, gable_panel_step=1.2, shed_v_step=1.2)
def build():
    s = make_sculptor(); _panelize(s); massing(s); openings(s); details(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'eave 3.6 m, total 7.4 m from nomination stories/photos', photo_credit='Idaho SHPO nomination PDF')
def main():
    write_model(SPEC, build().B.g, HERE, "candidate")
if __name__ == "__main__":
    main()
