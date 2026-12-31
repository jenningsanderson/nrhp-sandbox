#!/usr/bin/env python3
"""Reclamation Service Boise Project Office (10000546) -- hand-built from NRHP nomination Section 7 + photos.
Evidence: L-shaped plan with hipped roof following the plan, two storeys plus basement, brick masonry, segmental-arch windows, brick string courses, wood 1/1 sash; symmetrical 8-ft front-entry porch with brick columns, corbelled closed rail and shed roof; wood-shingle roof with four dormers; single brick chimney near east end of north side.
Match: Named candidate 'Reclamation Service Boise Project Office' with matching L-shaped outline, 390.6 m2. It lies 200.3 m from the NRHP point, which is evidently misplaced; nearer candidates are a Chevron and Ronald McDonald House and are rejected on name, use and plan shape.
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

REF = '10000546'; NAME = 'Reclamation Service Boise Project Office'; GERS = 'b4f163e7-7c58-496b-ae23-c5fffdd1c054'
ANG = 0; EAVE = 7.0; TOTAL = 10.6
WALL = [0.62, 0.36, 0.28]; ROOF = [0.42, 0.38, 0.34]; ACCENT = [0.10, 0.14, 0.18]
TEXTURE = 'brick'
ANCHOR = [-116.19295402727272, 43.60922281818182]
FOOTPRINTS = [{'gersId': 'b4f163e7-7c58-496b-ae23-c5fffdd1c054', 'version': 2, 'outline': [[-116.1927923, 43.6093294], [-116.1930763, 43.6093316], [-116.1930783, 43.6092336], [-116.1930053, 43.6092331], [-116.1930053, 43.6092213], [-116.1929723, 43.6092211], [-116.1929573, 43.6092094], [-116.1929523, 43.6092211], [-116.1929293, 43.6092055], [-116.1929303, 43.609123], [-116.1927953, 43.6091219], [-116.1927923, 43.6093294]], 'wkb_hex': '0103000000010000000c000000ebda83b5560c5dc0e3be7a81fecd45407e88b25c5b0c5dc0ad35ef93fecd45404e0416655b0c5dc0ebcfd95dfbcd454019dde6325a0c5dc00212a859fbcd454019dde6325a0c5dc068c3abf6facd45402b627da8590c5dc03e44fef4facd454091419369590c5dc038b5d892facd4540088c9a54590c5dc03e44fef4facd45402c7c22f4580c5dc08c852172facd4540143a54f8580c5dc0e61e12bef7cd4540a41419c2560c5dc081e3d7b4f7cd4540ebda83b5560c5dc0e3be7a81fecd4540'}]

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
    nu = max(1, int((u1-u0)/2.4)); nv = max(1, int((v1-v0)/2.4))
    for i in range(nu):
        for j in range(nv):
            s.box(u0+(u1-u0)*i/nu, u0+(u1-u0)*(i+1)/nu, v0+(v1-v0)*j/nv, v0+(v1-v0)*(j+1)/nv, h-0.12, h, "roof")
def pyramid(s, cu, cv, hu, hv, eave, top, mat="roof"): s.pyramid(cu, cv, hu, hv, eave, top, mat)
def porch(s, u0, u1, v0, v1, deck, roofh, edge):
    s.box(u0, u1, v0, v1, 0, deck, "trim")
    if edge in "EW": shed_u(s, u0, u1, v0, v1, roofh, roofh-0.35) if edge=="E" else shed_u(s, u0, u1, v0, v1, roofh-0.35, roofh)
    else: shed_v(s, u0, u1, v0, v1, roofh-0.35, roofh) if edge=="N" else shed_v(s, u0, u1, v0, v1, roofh, roofh-0.35)
    for u in [u0+0.25, (u0+u1)/2, u1-0.25]:
        for v in [v0+0.25, v1-0.25]: s.column(u, v, deck, roofh-0.3, 0.11, "trim")
    seg = {"E":((u1,v0),(u1,v1)),"W":((u0,v1),(u0,v0)),"N":((u1,v1),(u0,v1)),"S":((u0,v0),(u1,v0))}[edge]
    s.rail(seg, deck+0.05, deck+0.85, 9)
def op(s, seg, t, w, h0, h1): s.win(seg, t, w, h0, h1, "rect", "accent")
def arch(s, seg, t, w, h0, h1): s.win(seg, t, w, h0, h1, "arch", "accent")
def door(s, seg, t, w=1.1): s.win(seg, t, w, 0.15, 2.45, "door", "accent")
def plinth(s, h):
    if h <= 0: return
    kx = 111320*math.cos(math.radians(ANCHOR[1])); a = math.radians(ANG)
    pts = []
    for lon, lat in FOOTPRINTS[0]["outline"][:-1]:
        x, y = (lon-ANCHOR[0])*kx, (lat-ANCHOR[1])*110540
        pts.append((x*math.cos(a)+y*math.sin(a), -x*math.sin(a)+y*math.cos(a)))
    for i in range(len(pts)): segp(s, pts[i], pts[(i+1)%len(pts)], 0, h, "trim")
    cu = sum(p[0] for p in pts)/len(pts); cv = sum(p[1] for p in pts)/len(pts)
    for i in range(len(pts)):
        s.B.g.triangle("trim", P3(s,cu,cv,h), P3(s,*pts[i],h), P3(s,*pts[(i+1)%len(pts)],h))

def massing(s):
    plinth(s, 0)
    walls(s,-9.5,12.5,-0.5,11.5,0,7.0); hip(s,-9.5,12.5,-0.5,11.5,7.0,10.0,4.0)
    walls(s,2.0,12.5,-11.0,1.0,0,7.0); hip(s,2.0,12.5,-11.0,1.0,7.0,10.0,4.0)
    porch(s,10.5,12.7,-7.5,-2.5,0.6,3.6,'E')
def openings(s):
    door(s,((12.5,-6.5),(12.5,-3.5)),0.5)
    for v in (-9.5,-1.0,3.0,7.0,10.0):
        op(s,((12.5,v-1),(12.5,v+1)),0.5,1.0,1.1,3.1); op(s,((12.5,v-1),(12.5,v+1)),0.5,1.0,4.1,6.2)
    for u in (-7,-3,1,5,9):
        op(s,((u-1,11.5),(u+1,11.5)),0.5,1.0,1.1,3.1); op(s,((u-1,11.5),(u+1,11.5)),0.5,1.0,4.1,6.2)
    for u in (4,8,11):
        op(s,((u+1,-11.0),(u-1,-11.0)),0.5,1.0,1.1,3.1); op(s,((u+1,-11.0),(u-1,-11.0)),0.5,1.0,4.1,6.2)
def details(s):
    s.dormer(12.0,-5.0,'E',7.2,1.2,1.4,1.4); s.dormer(2.0,11.0,'N',7.2,1.2,1.4,1.4)
    s.dormer(7.0,-10.5,'S',7.2,1.2,1.4,1.4); s.dormer(-9.0,5.0,'W',7.2,1.2,1.4,1.4)
    s.chimney(10.5,9.5,7.0,10.6,0.8,'wall')
    band(s,2.0,12.5,-11.0,1.0,3.55,3.8)
def make_sculptor():
    pts = footprint_from_wkb(FOOTPRINTS[0]["wkb_hex"], ANCHOR[0], ANCHOR[1])
    T, th = uv_transform(ANG)
    return UVSculptor(pts, T, yaw=th, gable_panel_step=1.2, shed_v_step=1.2)
def build():
    s = make_sculptor(); massing(s); openings(s); details(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'eave 7.0 m, total 10.6 m from nomination stories/photos', photo_credit='NRHP nomination Photos PDF')
def main():
    write_model(SPEC, build().B.g, HERE, "candidate")
if __name__ == "__main__":
    main()
