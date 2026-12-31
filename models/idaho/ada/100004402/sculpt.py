#!/usr/bin/env python3
"""Federal Building and U.S. Courthouse (100004402) -- hand-built from NRHP nomination Section 7 + photos.
Evidence: New Formalism concrete/glass/aluminium; five-storey rectangular mass cantilevered over two-storey pedestal; upper footprint 125x305 ft; rises 101 ft at penthouse; 25-ft bays, 11 bays west/east and 4 north/south; precast window modules, grey tinted deep-set glass; lower glass curtain wall; flat membrane roof, metal penthouse; 2004 west entry addition.
Match: Named candidate 'James A. McClure Federal Building', point-in, 3615.1 m2, 93.9x38.6 m outline matching the documented 305x125 ft upper footprint. No credible alternative.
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

REF = '100004402'; NAME = 'Federal Building and U.S. Courthouse'; GERS = 'ff8f7e2e-2f57-4961-9d45-d7895bf5e06b'
ANG = 54.1; EAVE = 27.0; TOTAL = 30.8
WALL = [0.82, 0.81, 0.78]; ROOF = [0.45, 0.45, 0.44]; ACCENT = [0.10, 0.14, 0.18]
TEXTURE = 'ashlar'
ANCHOR = [-116.194300625, 43.620555]
FOOTPRINTS = [{'gersId': 'ff8f7e2e-2f57-4961-9d45-d7895bf5e06b', 'version': 1, 'outline': [[-116.1948367, 43.6203122], [-116.194447, 43.6201099], [-116.193765, 43.6207978], [-116.1941538, 43.6210001], [-116.1948367, 43.6203122]], 'wkb_hex': '01030000000100000005000000e0a35934780c5dc0a827e26366cf45408a73d4d1710c5dc08236dec25fcf4540018750a5660c5dc0e136644d76cf454039590f046d0c5dc0082868ee7ccf4540e0a35934780c5dc0a827e26366cf4540'}]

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
    walls(s,-42,42,-16,16,0,7.0); flat(s,-42,42,-16,16,7.0,7.5)
    walls(s,-46.5,46.5,-19,19,7.0,27.0); flat(s,-46.5,46.5,-19,19,27.0,27.6)
    walls(s,-12,12,-8,8,27.0,30.8); flat(s,-12,12,-8,8,30.8,30.8)
    walls(s,-10,2,16,22.5,0,7.0); flat(s,-10,2,16,22.5,7.0,7.4)
def openings(s):
    for fl in range(5):
        h0=8.2+fl*3.8
        for side in (19,-19):
            for i in range(11):
                u=-41.8+i*8.36
                op(s,((u-3.2,side),(u+3.2,side)) if side>0 else ((u+3.2,side),(u-3.2,side)),0.5,5.6,h0,h0+2.6)
        for side in (46.5,-46.5):
            for i in range(4):
                v=-14.25+i*9.5
                op(s,((side,v-3.2),(side,v+3.2)) if side>0 else ((side,v+3.2),(side,v-3.2)),0.5,5.6,h0,h0+2.6)
    for i in range(11):
        u=-41.8+i*8.36
        op(s,((u-3.2,16),(u+3.2,16)),0.5,5.6,1.0,6.2)
    door(s,((-6,22.5),(2,22.5)),0.5,1.8)
def details(s):
    for i in range(12):
        u=-46.5+i*8.45
        s.column(u,18.6,0,7.0,0.45,'wall'); s.column(u,-18.6,0,7.0,0.45,'wall')
def make_sculptor():
    pts = footprint_from_wkb(FOOTPRINTS[0]["wkb_hex"], ANCHOR[0], ANCHOR[1])
    T, th = uv_transform(ANG)
    return UVSculptor(pts, T, yaw=th, gable_panel_step=1.2, shed_v_step=1.2)
def build():
    s = make_sculptor(); massing(s); openings(s); details(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'eave 27.0 m, total 30.8 m from nomination stories/photos', photo_credit='NRHP nomination Photos PDF')
def main():
    write_model(SPEC, build().B.g, HERE, "candidate")
if __name__ == "__main__":
    main()
