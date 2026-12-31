#!/usr/bin/env python3
"""Robbins, Corilla J. and Orlando, House (100005362) -- hand-built from NRHP nomination Section 7 + photos.
Evidence: 1890 two-storey wood-frame Italianate/Queen Anne; near-square primary section
34'4"x25'9" with SHALLOW hipped roof and bracketed cornice; historic gable wing ~36 ft to
rear, later cross-gable rear wing; two-tier full-width south porch projecting 6'3", turned
posts, lower balustrade with turned balusters, upper wood-plank half-wall, spindlework;
three south bays, central doors, three-sided bays, 1/1 sash. Stage-6: shallow hip,
dense balusters/spindle frieze, brackets all elevations, smaller plain sash, white
clapboard, inset quiet plinth. Plain dark sash proud of walls; wall texture carries
colour, baseColorFactor left white/default; trim cream.
"""
import math, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
for _p in HERE.parents:
    if (_p / "pipeline" / "sculpt_lib.py").exists():
        sys.path.insert(0, str(_p / "pipeline")); sys.path.insert(0, str(_p / "pipeline" / "manual")); break
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P

REF = '100005362'; NAME = 'Robbins, Corilla J. and Orlando, House'; GERS = '2c03080d-63a5-4d7e-a781-84249c8eab36'
ANG = 55.0; EAVE = 6.2; TOTAL = 8.15
WALL = [0.97, 0.96, 0.93]; ROOF = [0.32, 0.32, 0.33]; ACCENT = [0.10, 0.14, 0.18]
TEXTURE = 'clapboard'
ANCHOR = [-116.19955838999999, 43.61505783]
FOOTPRINTS = [{'gersId': '2c03080d-63a5-4d7e-a781-84249c8eab36', 'version': 2, 'outline': [[-116.1995886, 43.6150303], [-116.1996313, 43.6150519], [-116.199698, 43.6149826], [-116.1995774, 43.6149218], [-116.1993856, 43.6151213], [-116.199504, 43.615181], [-116.1995576, 43.6151253], [-116.1994988, 43.6150956], [-116.1995622, 43.6150297], [-116.1995804, 43.6150388], [-116.1995886, 43.6150303]], 'wkb_hex': '0103000000010000000b000000e269430fc60c5dc048461850b9ce454082305cc2c60c5dc0dceb4905bace4540e7c41edac70c5dc0f54df5bfb7ce4540538149e0c50c5dc0794ceec1b5ce4540c6d2d1bbc20c5dc05849754bbcce4540f5da6cacc40c5dc06f0f4240bece4540c56a3d8dc50c5dc09a38036dbcce4540d7659d96c40c5dc0edf4de73bbce454024a188a0c50c5dc0cbc80f4bb9ce45400cbbdeecc50c5dc0b3e26597b9ce4540e269430fc60c5dc048461850b9ce4540'}]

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
    # Primary hipped block: SHALLOW hip (ridge 7.45, was 8.6 steep/bulky),
    # wide eaves over the bracketed cornice.
    walls(s, -11, -3, -3.9, 3.9, 0, 6.2); hip(s, -11, -3, -3.9, 3.9, 6.2, 7.45, 2.6)
    walls(s, -3, 7, -3.2, 3.2, 0, 5.5); gable(s, -3, 7, -3.2, 3.2, 5.5, 7.3, 'u')
    walls(s, 7, 12.5, -3.6, 3.6, 0, 5.1); gable(s, 7, 12.5, -3.6, 3.6, 5.1, 6.8, 'v')
    # three-sided bay, west end, two storeys, shallow pyramid cap
    s.prism([(-11,-1.7),(-12.15,-0.95),(-12.15,0.95),(-11,1.7)], 0, 6.0, 'wall')
    s.pyramid(-11.55, 0, 0.8, 1.6, 6.0, 6.55, 'roof')
    # two-tier full-width south porch, open both tiers, turned posts
    porch(s, -11, -3, -5.8, -3.9, 0.5, 3.2, 'S', ncols=5)
    porch(s, -11, -3, -5.8, -3.9, 3.35, 6.05, 'S', ncols=5)

def openings(s):
    # Smaller plain 1/1 sash (was oversized black slabs), proud of walls.
    door2(s, -7, -3.9, 1.1, 0, -1); door2(s, -7, -3.9, 1.0, 0, -1, h0=3.45, h1=5.7)
    for u in (-9.8, -4.2):  # three-bay south front flanking centre doors
        op2(s, u, -3.9, 0.85, 1.05, 2.85, 0, -1); op2(s, u, -3.9, 0.8, 4.05, 5.75, 0, -1)
    for u in (-9.8, -7.6, -5.4, -4.0):  # four sash, north side elevation
        op2(s, u, 3.9, 0.8, 1.1, 2.8, 0, 1); op2(s, u, 3.9, 0.8, 4.1, 5.75, 0, 1)
    for (h0, h1) in [(1.05, 2.85), (4.05, 5.75)]:  # bay windows, three faces
        op2(s, -12.15, 0, 1.0, h0, h1, -1, 0)
        op2(s, -11.58, -1.33, 0.65, h0, h1, -0.62, -0.78)
        op2(s, -11.58, 1.33, 0.65, h0, h1, -0.62, 0.78)
    for u in (-1, 1.8, 4.6):  # historic rear wing, tall 2/1 sash
        op2(s, u, 3.2, 0.8, 1.1, 2.75, 0, 1); op2(s, u, 3.2, 0.8, 3.85, 5.2, 0, 1)
        op2(s, u, -3.2, 0.8, 1.1, 2.75, 0, -1); op2(s, u, -3.2, 0.8, 3.85, 5.2, 0, -1)
    for v in (-2.2, 0, 2.2):  # rear cross-gable wing, smaller vinyl sash
        op2(s, 12.5, v, 0.85, 1.1, 2.65, 1, 0); op2(s, 12.5, v, 0.85, 3.75, 4.9, 1, 0)
    op2(s, 9.7, 3.6, 0.8, 1.1, 2.65, 0, 1); op2(s, 9.7, -3.6, 0.8, 1.1, 2.65, 0, -1)
    door2(s, 5.8, -3.2, 1.0, 0, -1)

def details(s):
    s.chimney(-7, 0, 6.2, 8.15, 0.75, 'roof')          # internal brick chimney
    s.chimney(2.0, -3.45, 0, 7.85, 0.7, 'roof')        # external painted-brick, rear wing west
    # Bracketed cornice on ALL primary elevations: frieze band + dense brackets
    band(s, -11, -3, -3.9, 3.9, 5.86, 6.2)
    band(s, -11, -3, -3.9, 3.9, 5.52, 5.64)
    u = -10.7
    while u <= -3.3:
        s.box(u-0.07, u+0.07, -4.08, -3.86, 5.5, 5.9, 'trim')
        s.box(u-0.07, u+0.07, 3.86, 4.08, 5.5, 5.9, 'trim'); u += 0.6
    v = -3.6
    while v <= 3.61:
        s.box(-11.18, -10.96, v-0.07, v+0.07, 5.5, 5.9, 'trim')
        s.box(-3.04, -2.82, v-0.07, v+0.07, 5.5, 5.9, 'trim'); v += 0.6
    # Corner boards, primary block
    for (u, v) in [(-11,-3.9), (-11,3.9), (-3,-3.9), (-3,3.9)]:
        s.box(u-0.09, u+0.09, v-0.09, v+0.09, 0, 5.86, 'trim')
    # Lower porch: dense turned-baluster balustrade (documented spindlework)
    rail_seg(s, -10.95, -3.05, -5.58, 0.58, 0.66); rail_seg(s, -10.95, -3.05, -5.58, 1.28, 1.38)
    u = -10.85
    while u <= -3.15:
        s.box(u-0.025, u+0.025, -5.61, -5.55, 0.66, 1.28, 'trim'); u += 0.19
    for uu in (-10.95, -3.05):  # balustrade returns
        v = -5.5
        while v <= -4.0:
            s.box(uu-0.025, uu+0.025, v-0.025, v+0.025, 0.66, 1.28, 'trim'); v += 0.19
    # Upper porch: documented wood-plank half-wall with trim cap (not spindle)
    n = 7
    for i in range(n):
        a, b = -10.95+7.9*i/n, -10.95+7.9*(i+1)/n
        s.box(a, b, -5.66, -5.52, 3.42, 4.26, 'wall')
    rail_seg(s, -10.95, -3.05, -5.59, 4.26, 4.36, thick=0.2)
    for uu in (-10.95, -3.05):
        s.box(uu-0.07, uu+0.07, -5.66, -3.95, 3.42, 4.26, 'wall')
    # Spindle frieze under both porch roofs, between posts
    for top in (3.2, 6.05):
        rail_seg(s, -10.8, -3.2, -5.58, top-0.62, top-0.56)
        u = -10.7
        while u <= -3.3:
            s.box(u-0.02, u+0.02, -5.61, -5.55, top-0.62, top-0.34, 'trim'); u += 0.24

def make_sculptor():
    pts = footprint_from_wkb(FOOTPRINTS[0]["wkb_hex"], ANCHOR[0], ANCHOR[1])
    T, th = uv_transform(ANG)
    return UVSculptor(pts, T, yaw=th, gable_panel_step=1.2, shed_v_step=1.2)
def build():
    s = make_sculptor(); _panelize(s); massing(s); openings(s); details(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'eave 6.2 m, shallow hip ridge 7.45 m, total 8.15 m (chimney) from nomination/photos', photo_credit='Idaho SHPO nomination PDF')
def main():
    write_model(SPEC, build().B.g, HERE, "candidate")
if __name__ == "__main__":
    main()
