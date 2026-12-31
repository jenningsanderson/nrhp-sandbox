#!/usr/bin/env python3
"""Jacobs, Cyrus, House (72000434) -- hand-built from NRHP nomination Section 7 + photos.
Evidence: c.1864 brick dwelling enlarged 1878 with rear ell (dining/kitchen below, two bedrooms above); original long axis parallel to street, ell centred at rear making a T; flat-arched dormers on ell; verandah around two sides on open lattice supports; large stone outbuilding behind (not modelled).
Match: Named candidate 'Cyrus Jacobs House', 11.3 m from point, 202.9 m2, chosen over the point-in 587.0 m2 merged block. Rotated rectangle matches street-parallel main block; T ell modelled within it.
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

REF = '72000434'; NAME = 'Jacobs, Cyrus, House'; GERS = 'fbb3af44-c7b7-4365-ab0e-40bf23aa949c'
ANG = 56.6; EAVE = 6.0; TOTAL = 9.8
WALL = [0.6, 0.35, 0.27]; ROOF = [0.4, 0.38, 0.36]; ACCENT = [0.10, 0.14, 0.18]
TEXTURE = 'brick'
ANCHOR = [-116.20245125, 43.61365755]
FOOTPRINTS = [{'gersId': 'fbb3af44-c7b7-4365-ab0e-40bf23aa949c', 'version': 1, 'outline': [[-116.2024503, 43.6135631], [-116.202331, 43.6136949], [-116.2024525, 43.613752], [-116.2025712, 43.6136202], [-116.2024503, 43.6135631]], 'wkb_hex': '010300000001000000050000002f641af2f40c5dc02544543c89ce4540e3fdb8fdf20c5dc06a9cf28d8dce4540959f54fbf40c5dc063edef6c8fce454022c731edf60c5dc01e95511b8bce45402f641af2f40c5dc02544543c89ce4540'}]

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
    plinth(s, 0.35)
    walls(s,-7,7,-3.8,3.8,0,6.0); gable(s,-7,7,-3.8,3.8,6.0,9.2,'u')
    walls(s,-2.2,2.2,-9.0,-3.8,0,5.6); gable(s,-2.2,2.2,-9.0,-3.8,5.6,8.2,'v')
    porch(s,-7,7,3.8,5.4,0.5,3.4,'N'); porch(s,7,8.6,-3.8,3.8,0.5,3.4,'E')
def openings(s):
    door(s,((-1,3.8),(1,3.8)),0.5)
    for u in (-5,-2.8,2.8,5):
        op(s,((u-0.8,3.8),(u+0.8,3.8)),0.5,0.95,1.0,3.0); op(s,((u-0.8,3.8),(u+0.8,3.8)),0.5,0.95,4.0,5.7)
    for v in (-7.5,-5.5):
        op(s,((-2.2,v-0.8),(-2.2,v+0.8)),0.5,0.9,3.8,5.3); op(s,((2.2,v+0.8),(2.2,v-0.8)),0.5,0.9,3.8,5.3)
def details(s):
    s.chimney(-5,0,6.5,9.8,0.8,'wall'); s.chimney(5,0,6.5,9.8,0.8,'wall')
    s.dormer(0,-6.4,'S',5.8,1.1,1.3,1.2)
def make_sculptor():
    pts = footprint_from_wkb(FOOTPRINTS[0]["wkb_hex"], ANCHOR[0], ANCHOR[1])
    T, th = uv_transform(ANG)
    return UVSculptor(pts, T, yaw=th, gable_panel_step=1.2, shed_v_step=1.2)
def build():
    s = make_sculptor(); massing(s); openings(s); details(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'eave 6.0 m, total 9.8 m from nomination stories/photos', photo_credit='NRHP nomination Photos PDF')
def main():
    write_model(SPEC, build().B.g, HERE, "candidate")
if __name__ == "__main__":
    main()
