#!/usr/bin/env python3
"""Schick--Ostolasa Farmstead (06000710) -- hand-built from NRHP nomination Section 7 + photos.
Evidence: seven contributing buildings, farmhouse modelled as principal (one-of-several).
c.1864 one-storey prove-up shack 16x21.5 ft clapboard 4/4 sash; c.1870s two-storey south
addition 16.5x27 ft, central brick chimney through ridge, pedimented first-floor and
segmental-arch second-floor windows, smaller upper sash; c.1940s north kitchen
12.4x16.4 ft; wood-shingle roofs; west open porch on FOUR posts with brackets and
lattice skirt. Stage-6: two-storey block lowered/widened, inset quiet plinth (was dark
dominating slab), varied 4/4 sash, white clapboard. Plain dark sash proud of walls;
wall texture carries colour, baseColorFactor left white/default; trim cream.
"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
for _p in HERE.parents:
    if (_p / "pipeline" / "sculpt_lib.py").exists():
        sys.path.insert(0, str(_p / "pipeline")); sys.path.insert(0, str(_p / "pipeline" / "manual")); break
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P

REF = '06000710'; NAME = 'Schick--Ostolasa Farmstead'; GERS = '9bdf726b-cf13-4fe9-bf92-b120cdb8a13f'
ANG = 53.9; EAVE = 5.0; TOTAL = 7.45
WALL = [0.97, 0.96, 0.92]; ROOF = [0.42, 0.38, 0.33]; ACCENT = [0.10, 0.14, 0.18]
TEXTURE = 'clapboard'
ANCHOR = [-116.2489498, 43.723019175]
FOOTPRINTS = [{'gersId': '9bdf726b-cf13-4fe9-bf92-b120cdb8a13f', 'version': 2, 'outline': [[-116.2490373, 43.7229741], [-116.24895, 43.7229285], [-116.2488178, 43.7230606], [-116.2488823, 43.7230943], [-116.2489468, 43.7230298], [-116.2489671, 43.7230399], [-116.2489901, 43.723016], [-116.249007, 43.7230102], [-116.2490373, 43.7229741]], 'wkb_hex': '01030000000100000009000000fcbe243af00f5dc072ad516a8adc4540b515fbcbee0f5dc0556ccceb88dc4540696a7ea1ec0f5dc05803ef3f8ddc454069c306b0ed0f5dc04636a15a8edc4540681c8fbeee0f5dc04784903d8cdc4540eb11b413ef0f5dc0001a4a928cdc4540c7212c74ef0f5dc00c3ecdc98bdc4540685e0ebbef0f5dc053d625998bdc4540fcbe243af00f5dc072ad516a8adc4540'}]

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
def gable(s, u0, u1, v0, v1, eave, ridge, axis="u", over=0.35):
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
def hip(s, u0, u1, v0, v1, eave, ridge, inset, over=0.45):
    # Shallow hip: low ridge, long ridge line, wide eaves.
    vm=(v0+v1)/2; a,b=u0+inset,u1-inset
    _quad(s,(u0-over,v0-over,eave),(u1+over,v0-over,eave),(b,vm,ridge),(a,vm,ridge))
    _quad(s,(u1+over,v1+over,eave),(u0-over,v1+over,eave),(a,vm,ridge),(b,vm,ridge))
    s.B.g.triangle("roof",P3(s,u1+over,v0-over,eave),P3(s,u1+over,v1+over,eave),P3(s,b,vm,ridge))
    s.B.g.triangle("roof",P3(s,u0-over,v1+over,eave),P3(s,u0-over,v0-over,eave),P3(s,a,vm,ridge))
def shed_v(s, u0, u1, v0, v1, h_v0, h_v1, over=0.25):
    _quad(s,(u0-over,v0-over,h_v0),(u1+over,v0-over,h_v0),(u1+over,v1+over,h_v1),(u0-over,v1+over,h_v1))

def porch(s, u0, u1, v0, v1, deck, roofh, edge, ncols=5):
    # Open porch: thin deck only (never a solid block), posts on the outer
    # edge, shed roof sloping DOWN to the outer edge. Rail/balustrade is
    # added by the caller where documented.
    s.box(u0, u1, v0, v1, max(0.0, deck-0.18), deck, "wall")
    if edge == "N": shed_v(s, u0, u1, v0, v1, roofh, roofh-0.32)
    else: shed_v(s, u0, u1, v0, v1, roofh-0.32, roofh)
    vv = v1-0.22 if edge == "N" else v0+0.22
    us = [u0+0.3+(u1-u0-0.6)*i/(ncols-1) for i in range(ncols)]
    for u in us:
        s.column(u, vv, deck, roofh-0.34, 0.10, "trim")
        s.box(u-0.13, u+0.13, vv-0.13, vv+0.13, deck, deck+0.16, "trim")       # post base
        s.box(u-0.14, u+0.14, vv-0.14, vv+0.14, roofh-0.52, roofh-0.34, "trim")  # capital
    return us, vv

def plinth(s, h=0.16, inset=0.7):
    # Quiet inset ground slab: footprint shrunk toward its centroid, low,
    # wall material (no dark roof slab, no cream trim), panelized cap.
    kx = 111320*math.cos(math.radians(ANCHOR[1])); a = math.radians(ANG)
    raw = []
    for lon, lat in FOOTPRINTS[0]["outline"][:-1]:
        x, y = (lon-ANCHOR[0])*kx, (lat-ANCHOR[1])*110540
        raw.append((x*math.cos(a)+y*math.sin(a), -x*math.sin(a)+y*math.cos(a)))
    cu = sum(p[0] for p in raw)/len(raw); cv = sum(p[1] for p in raw)/len(raw)
    pts = []
    for p in raw:
        d = math.hypot(p[0]-cu, p[1]-cv) or 1.0
        k = max(0.0, d-inset)/d
        pts.append((cu+(p[0]-cu)*k, cv+(p[1]-cv)*k))
    for i in range(len(pts)): segp(s, pts[i], pts[(i+1)%len(pts)], 0, h, "wall")
    def inside(x, y):
        c = False
        for i in range(len(pts)):
            p, q = pts[i], pts[(i+1)%len(pts)]
            if (p[1]>y) != (q[1]>y) and x < (q[0]-p[0])*(y-p[1])/(q[1]-p[1])+p[0]: c = not c
        return c
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    nx = max(1, math.ceil((x1-x0)/1.2)); ny = max(1, math.ceil((y1-y0)/1.2))
    for i in range(nx):
        for j in range(ny):
            xa, xb = x0+(x1-x0)*i/nx, x0+(x1-x0)*(i+1)/nx
            ya, yb = y0+(y1-y0)*j/ny, y0+(y1-y0)*(j+1)/ny
            if inside((xa+xb)/2, (ya+yb)/2) or any(xa <= p[0] <= xb and ya <= p[1] <= yb for p in pts):
                s.B.g.quad("wall", P(s.T(xa,ya),h), P(s.T(xb,ya),h), P(s.T(xb,yb),h), P(s.T(xa,yb),h), normal=[0,1,0])

def _quad2(s, u, v, w, h0, h1, nx, ny, mat, off):
    du, dv = -ny, nx
    pts = [(u-du*w/2+nx*off, v-dv*w/2+ny*off, h0), (u+du*w/2+nx*off, v+dv*w/2+ny*off, h0),
           (u+du*w/2+nx*off, v+dv*w/2+ny*off, h1), (u-du*w/2+nx*off, v-dv*w/2+ny*off, h1)]
    s.B.g.quad(mat, *[P(s.T(a,b),h) for a,b,h in pts], normal=[nx,0,-ny])
def op2(s, u, v, w, h0, h1, nx, ny, vert=False):
    # Plain sash proud of the wall: cream trim frame, dark accent sash,
    # one horizontal meeting rail (+ thin vertical only for documented 4/4).
    _quad2(s, u, v, w+0.18, h0-0.09, h1+0.09, nx, ny, "trim", 0.05)
    _quad2(s, u, v, w, h0, h1, nx, ny, "accent", 0.08)
    _quad2(s, u, v, w, (h0+h1)/2-0.03, (h0+h1)/2+0.03, nx, ny, "trim", 0.10)
    if vert: _quad2(s, u, v, 0.05, h0, h1, nx, ny, "trim", 0.10)
    _quad2(s, u, v, w+0.26, h0-0.16, h0-0.08, nx, ny, "trim", 0.09)  # sill
def door2(s, u, v, w, nx, ny, h0=0.05, h1=2.4):
    _quad2(s, u, v, w+0.2, h0-0.02, h1+0.1, nx, ny, "trim", 0.05)
    _quad2(s, u, v, w, h0, h1, nx, ny, "accent", 0.08)
    _quad2(s, u, v, w*0.6, h1-0.8, h1-0.16, nx, ny, "trim", 0.10)  # glazed upper panel
    op2(s, u, v, w*0.9, h1+0.16, h1+0.44, nx, ny)                  # transom
def rail_seg(s, u0, u1, v, h0, h1, mat="trim", thick=0.07):
    n = max(1, math.ceil(abs(u1-u0)/1.2))
    for i in range(n):
        a, b = u0+(u1-u0)*i/n, u0+(u1-u0)*(i+1)/n
        s.box(a, b, v-thick/2, v+thick/2, h0, h1, mat)
def _panelize(s):
    g = s.B.g; _tri = g.triangle; _quadg = g.quad
    def tri(mat, a, b, c, uv_a=(0,0), uv_b=(1,0), uv_c=(1,1), normal=None):
        if max(math.dist(a,b), math.dist(b,c), math.dist(c,a)) <= 1.25:
            return _tri(mat, a, b, c, uv_a, uv_b, uv_c, normal)
        def mid(p, q): return [(p[i]+q[i])/2 for i in range(3)]
        def miduv(p, q): return ((p[0]+q[0])/2, (p[1]+q[1])/2)
        ab, bc, ca = mid(a,b), mid(b,c), mid(c,a)
        uab, ubc, uca = miduv(uv_a,uv_b), miduv(uv_b,uv_c), miduv(uv_c,uv_a)
        tri(mat,a,ab,ca,uv_a,uab,uca,normal); tri(mat,ab,b,bc,uab,uv_b,ubc,normal)
        tri(mat,ca,bc,c,uca,ubc,uv_c,normal); tri(mat,ab,bc,ca,uab,ubc,uca,normal)
    def quad(mat, a, b, c, d, u=1, v=1, normal=None):
        n = max(1, math.ceil(max(math.dist(a,b), math.dist(d,c))/1.2))
        m = max(1, math.ceil(max(math.dist(b,c), math.dist(a,d))/1.2))
        def pt(i, j):
            t, w = i/n, j/m
            return [(a[k]*(1-t)+b[k]*t)*(1-w)+(d[k]*(1-t)+c[k]*t)*w for k in range(3)]
        g.triangle = _tri
        try:
            for i in range(n):
                for j in range(m):
                    _quadg(mat, pt(i,j), pt(i+1,j), pt(i+1,j+1), pt(i,j+1), u/n, v/m, normal)
        finally:
            g.triangle = tri
    g.triangle = tri; g.quad = quad

def massing(s):
    plinth(s)
    # Two-storey block LOWERED and WIDENED (eave 5.0 was 5.6, ridge 6.75
    # was 7.7, width 5.3): no longer tall/narrow against the photos.
    walls(s, -8.0, 0.2, -2.65, 2.65, 0, 5.0); gable(s, -8.0, 0.2, -2.65, 2.65, 5.0, 6.75, 'u')
    walls(s, 0.2, 6.7, -2.45, 2.45, 0, 2.95); gable(s, 0.2, 6.7, -2.45, 2.45, 2.95, 4.65, 'u')
    walls(s, 6.7, 9.7, -1.9, 1.9, 0, 2.8); gable(s, 6.7, 9.7, -1.9, 1.9, 2.8, 4.05, 'u')
    # West open porch on exactly FOUR posts (documented), open, lattice skirt
    porch(s, -6.8, 3.6, 2.45, 3.8, 0.38, 2.78, 'N', ncols=4)

def openings(s):
    # Varied plain 4/4 sash: smaller upper windows, offset bays (no grid).
    door2(s, -5.6, 2.65, 1.0, 0, 1)  # west door of two-storey section
    for u in (-3.4, -1.0): op2(s, u, 2.65, 0.78, 1.05, 2.55, 0, 1, vert=True)
    for u in (-6.3, -4.0, -1.7): op2(s, u, 2.65, 0.7, 3.35, 4.6, 0, 1, vert=True)
    for u in (-6.4, -4.0, -1.6): op2(s, u, -2.65, 0.78, 1.05, 2.55, 0, -1, vert=True)
    for u in (-5.2, -2.8): op2(s, u, -2.65, 0.7, 3.35, 4.6, 0, -1, vert=True)
    op2(s, -8.0, -1.3, 0.78, 1.05, 2.55, -1, 0, vert=True)
    op2(s, -8.0, 1.3, 0.78, 1.05, 2.55, -1, 0, vert=True)
    op2(s, -8.0, 0, 0.65, 3.4, 4.55, -1, 0, vert=True)  # gable-end upper
    # Prove-up shack: door centred between two windows; south pair
    door2(s, 3.9, 2.45, 1.0, 0, 1)
    for u in (2.2, 5.6): op2(s, u, 2.45, 0.78, 1.0, 2.45, 0, 1, vert=True)
    for u in (2.6, 5.3): op2(s, u, -2.45, 0.78, 1.0, 2.45, 0, -1, vert=True)
    op2(s, 6.7, 0, 0.7, 1.0, 2.4, 1, 0, vert=True)
    # 1940s kitchen: door north, single windows east/west/end
    door2(s, 8.7, 1.9, 0.95, 0, 1)
    op2(s, 7.7, 1.9, 0.75, 1.0, 2.4, 0, 1, vert=True)
    op2(s, 8.2, -1.9, 0.75, 1.0, 2.4, 0, -1, vert=True)
    op2(s, 9.7, 0, 0.75, 1.0, 2.4, 1, 0, vert=True)

def details(s):
    s.chimney(-3.9, 0, 5.0, 7.45, 0.8, 'roof')   # central chimney through ridge
    s.chimney(6.15, 2.6, 2.1, 5.0, 0.55, 'roof')  # elevated bracket chimney, shack north wall
    s.box(5.95, 6.35, 2.42, 2.78, 1.85, 2.12, 'trim')  # its support brackets
    band(s, -8.0, 0.2, -2.65, 2.65, 4.76, 5.0)  # deep eave / crown band
    # Corner boards (documented clapboard corner boards)
    for (u, v, h) in [(-8,-2.65,4.76), (-8,2.65,4.76), (0.2,-2.65,4.76), (0.2,2.65,4.76),
                      (6.7,-2.45,2.95), (6.7,2.45,2.95)]:
        s.box(u-0.08, u+0.08, v-0.08, v+0.08, 0, h, 'trim')
    # Pedimented first-floor heads + segmental-arch upper heads, two-storey
    for u in (-6.4, -4.0, -1.6):
        s.box(u-0.55, u+0.55, -2.78, -2.62, 2.68, 2.84, 'trim')
    for u in (-3.4, -1.0):
        s.box(u-0.55, u+0.55, 2.62, 2.78, 2.68, 2.84, 'trim')
    for u in (-5.2, -2.8):
        s.box(u-0.48, u+0.48, -2.76, -2.63, 4.68, 4.82, 'trim')
    # Porch post brackets (at the four posts only) + lattice skirt
    for u in (-6.5, -3.23, 0.03, 3.3):
        s.box(u-0.07, u+0.07, 3.3, 3.62, 2.02, 2.44, 'trim')
    u = -6.7
    while u <= 3.55:
        s.box(u-0.03, u+0.03, 3.72, 3.79, 0.03, 0.36, 'trim'); u += 0.3
    rail_seg(s, -6.8, 3.6, 3.75, 0.34, 0.42, thick=0.08)
    rail_seg(s, -6.8, 3.6, 3.75, 0.03, 0.1, thick=0.08)

def make_sculptor():
    pts = footprint_from_wkb(FOOTPRINTS[0]["wkb_hex"], ANCHOR[0], ANCHOR[1])
    T, th = uv_transform(ANG)
    return UVSculptor(pts, T, yaw=th, gable_panel_step=1.2, shed_v_step=1.2)
def build():
    s = make_sculptor(); _panelize(s); massing(s); openings(s); details(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'eave 5.0 m, ridge 6.75 m, total 7.45 m (chimney) from nomination stories/photos', photo_credit='NRHP nomination Photos PDF')
def main():
    write_model(SPEC, build().B.g, HERE, "candidate")
if __name__ == "__main__":
    main()
