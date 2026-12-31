#!/usr/bin/env python3
"""Ada Theater (74000724) -- hand-built from NRHP nomination Section 7 + photos.
Evidence: Two-storey rectangular reinforced concrete incised as large rock blocks, arch-truss roof, red-tile shed roofs over front/side bays; two square battered three-storey towers flank a two-storey front bay with three shop openings below and three tall windows above; tall tower windows with pilasters/balconies, cornice with sacred vulture, sphinxes on front shed roof; main entrance at southeast corner under tower with marquee.
Match: Named candidate 'The Egyptian Theatre', 32.7 m from point, 1080.5 m2 auditorium block, modelled with its tower/front-bay composition inset. Point-in 'Perrault Building' and neighbouring strips are the street-front fragments and are not modelled as separate buildings, hence one-of-several.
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

REF = '74000724'; NAME = 'Ada Theater'; GERS = 'd7f88a5d-6a1e-459f-98fd-177e084ae556'
ANG = 54.6; EAVE = 10.0; TOTAL = 14.8
WALL = [0.86, 0.8, 0.68]; ROOF = [0.52, 0.38, 0.3]; ACCENT = [0.10, 0.14, 0.18]
TEXTURE = 'ashlar'
ANCHOR = [-116.20237680000001, 43.615326333333336]
FOOTPRINTS = [{'gersId': 'd7f88a5d-6a1e-459f-98fd-177e084ae556', 'version': 1, 'outline': [[-116.2023533, 43.6151824], [-116.2023087, 43.6152287], [-116.202305, 43.6152325], [-116.2023104, 43.6152349], [-116.2020932, 43.615458], [-116.2023901, 43.6156086], [-116.2025508, 43.615441], [-116.2026558, 43.6153329], [-116.2024239, 43.615218], [-116.2023533, 43.6151824]], 'wkb_hex': '0103000000010000000a000000366f415bf30c5dc09389004cbece4540908c30a0f20c5dc0c20765d0bfce45404eb4ab90f20c5dc0d97745f0bfce454001e951a7f20c5dc0cd6d6704c0ce45409d2f5118ef0c5dc0e107e753c7ce454030229bf5f30c5dc074113a43ccce4540d571a197f60c5dc00bcf4bc5c6ce454010560850f80c5dc090d37c3ac3ce4540719b5f83f40c5dc08cf4a276bfce4540366f415bf30c5dc09389004cbece4540'}]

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


PLINTH_MAT='wall'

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
    plinth(s, 0.35)
    walls(s,-15,11,-11,11,0,10.0); flat(s,-15,11,-11,11,10.0,10.55)
    walls(s,11,15,-6,6,0,8.2)
    # battered three-storey towers: stacked shrinking tiers, well above bay
    for cv in (-8.5,8.5):
        walls(s,10.3,15.7,cv-2.7,cv+2.7,0,5.0)
        walls(s,10.55,15.45,cv-2.45,cv+2.45,5.0,9.5)
        walls(s,10.8,15.2,cv-2.2,cv+2.2,9.5,14.2)
        flat(s,10.8,15.2,cv-2.2,cv+2.2,14.2,14.75)


def openings(s):
    for v in (-3.8,0,3.8):  # three shop openings + three tall upper windows
        op2(s,15,v,2.3,0.55,3.6,1,0); op2(s,15,v,1.6,4.7,7.6,1,0)
    for v in (-8.5,8.5):  # tall tower windows
        op2(s,15.45,v,1.25,5.4,9.2,1,0); op2(s,15.2,v,1.1,10.1,13.5,1,0)
        op2(s,13.0,v+ (2.45 if v>0 else -2.45),1.1,5.4,9.2,0,1 if v>0 else -1)
    door2(s,15.7,-8.5,1.9,1,0)  # main entrance under SE tower
    for u in (-11,-6,-1,4,8.5):
        op2(s,u,-11,1.5,1.0,4.2,0,-1); op2(s,u,-11,1.3,5.4,8.6,0,-1)
        op2(s,u,11,1.5,1.0,4.2,0,1); op2(s,u,11,1.3,5.4,8.6,0,1)
    for v in (-6,0,6): op2(s,-15,v,1.5,1.0,4.2,-1,0)


def details(s):
    # red-tile shed roof over front bay + tile ridges
    shed_u(s,10.9,15.35,-6,6,9.35,8.35,over=0.05)
    v=-5.8
    while v<=5.85:
        s.box(11.0,15.3,v-0.07,v+0.07,8.62,8.95,'roof'); v+=0.55
    # side red-tile shed roofs over side bays
    shed_v(s,-14,10.5,-11.6,-10.2,8.15,9.0,over=0.02)
    shed_v(s,-14,10.5,10.2,11.6,9.0,8.15,over=0.02)
    # marquee over SE entrance: slab, fascia, rods
    s.box(15.4,18.3,-10.6,-6.4,3.55,3.85,'accent')
    s.box(18.05,18.3,-10.6,-6.4,3.15,3.85,'trim')
    s.box(15.4,18.3,-10.6,-10.35,3.15,3.85,'trim'); s.box(15.4,18.3,-6.65,-6.4,3.15,3.85,'trim')
    for v in (-10.2,-6.8): s.column(18.0,v,0,3.55,0.07,'accent')
    # pilasters + balconies at tower windows
    for v in (-10.6,-6.4,6.4,10.6):
        _quad2(s,15.5,v,0.5,4.9,9.5,1,0,"trim",0.06)
    for v in (-8.5,8.5):
        s.box(15.3,16.15,v-1.0,v+1.0,5.05,5.3,'trim')
        s.rail(((16.05,v-0.95),(16.05,v+0.95)),5.3,6.05,9)
    # sphinxes on front shed roof (body + head blocks, wall material)
    for v in (-4.6,4.6):
        s.box(13.4,14.9,v-0.42,v+0.42,8.75,9.35,'wall')
        s.box(14.55,15.05,v-0.3,v+0.3,9.35,10.05,'wall')
    # sacred-vulture cornice: band + central disc over front bay
    band(s,11,15,-6,6,7.85,8.2)
    disc2(s,15.0,0,1.15,8.75,1,0)
    band(s,-15,11,-11,11,9.68,10.0)

def make_sculptor():
    pts = footprint_from_wkb(FOOTPRINTS[0]["wkb_hex"], ANCHOR[0], ANCHOR[1])
    T, th = uv_transform(ANG)
    return UVSculptor(pts, T, yaw=th, gable_panel_step=1.2, shed_v_step=1.2)
def build():
    s = make_sculptor(); _panelize(s); massing(s); openings(s); details(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'eave 10.0 m, total 13.0 m from nomination stories/photos', photo_credit='NRHP nomination Photos PDF')
def main():
    write_model(SPEC, build().B.g, HERE, "candidate")
if __name__ == "__main__":
    main()
