#!/usr/bin/env python3
"""MANUAL bespoke: Jefferson County Courthouse (80002422), Boulder, 1889.
Read nomination text + Photos p.1 (front/south facade looking north, camera
SW) and caption p.2. Evidence: 2.5-story red brick, sandstone quoins,
sandstone foundation ~4ft above ground, main entry south in tall square
tower with large semicircular sandstone arch + elongated keystone, tower
culminating in four gables capped by octagonal spire (clock removed from
front gable; photo shows round clock faces in gablets), quasi-mansard roof
with numerous dormers (photo: steep hipped roof, gabled dormers), turrets
with conical spires on north/rear facade (one visible NE in photo), 1st-floor
2-light double-hung windows stone lintel/sill, 2nd-floor semicircular brick
arches + stone stringer at sill line, smaller brick arches beneath cornice.
Footprint: Overture rotated rectangle 20.85 (S front) x 17.95m. Tower offset
east of centre per photo (3 front bays west of tower, 2 east). Heights:
Overture total 18.95m kept for spire tip; eave 8.7m by photo proportion
(Overture 9.97m is above eave, likely roof ML height). Local u W->E along
south front, v north.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'20e658ce-fd8c-47de-8507-cbbb09c9b388','version':2,
  'outline':[[-112.1216988,46.2362737],[-112.121959,46.236326],[-112.1220246,46.2361702],[-112.1217643,46.2361178],[-112.1216988,46.2362737]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "80002422", "20e658ce-fd8c-47de-8507-cbbb09c9b388"
EU = (0.962, -0.278); EV = (0.278, 0.962); ORIGIN = (-12.55, -5.72)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
U, V, EAVE, TOTAL = 20.85, 17.95, 8.7, 18.95

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"south": S(0,0,U,0), "east": S(U,0,U,V), "north": S(U,V,0,V), "west": S(0,V,0,0)}
    for name, seg in faces.items():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 1.25, "trim", 0.10)          # sandstone foundation
        B.strip(seg[0], seg[1], 4.95, 5.18, "trim", 0.07)       # stone stringer, 2nd sill line
        B.strip(seg[0], seg[1], 8.42, 8.72, "trim", 0.22)       # white cornice
        # small brick arches beneath cornice + sandstone quoins at corners
        L = U if name in ("south", "north") else V
        for i in range(int(L/0.85)):
            B.rect(seg[0], seg[1], (i+0.5)/int(L/0.85), 0.34, 7.88, 8.40, mat="accent", trim=False, mullions=0)
        for t in (0.012, 0.988):
            for k in range(6):
                B.rect(seg[0], seg[1], t, 0.55, 1.35+k*1.18, 1.95+k*1.18, mat="trim", trim=False, mullions=0)
    # fenestration: ground rectangular stone-lintel, upper semicircular arch
    def bays(seg, L, positions, door_at=None):
        for p in positions:
            t = p/L
            if door_at is None or abs(p-door_at) > 0.1:
                B.rect(seg[0], seg[1], t, 1.1, 1.65, 3.85, mullions=1)
            B.arch(seg[0], seg[1], t, 1.15, 5.35, 7.65)
    bays(faces["south"], U, [2.2, 5.0, 7.8, 17.0, 19.3])        # tower covers centre-east
    bays(faces["east"], V, [2.8, 5.6, 9.5, 13.0, 16.2])
    bays(faces["west"], V, [3.2, 7.0, 10.8, 14.6])
    bays(faces["north"], U, [2.6, 5.6, 8.6, 15.4, 18.4], door_at=12.0)
    # rear (Centennial) entrance, north centre
    B.arch(faces["north"][0], faces["north"][1], 12.0/U, 1.7, 0.25, 3.7, mat="accent", keystone=True)
    B.steps(faces["north"][0], faces["north"][1], 12.0/U, w=2.4, top=0.3, n=2)
    # steep quasi-mansard hip roof: steep lower stage, upper hip to ridge
    def frustum(h0, i0, h1, i1):
        a = [(i0,i0),(U-i0,i0),(U-i0,V-i0),(i0,V-i0)]
        c = [(i1,i1),(U-i1,i1),(U-i1,V-i1),(i1,V-i1)]
        for k in range(4):
            g.quad("roof", P(T(*a[k]),h0), P(T(*a[(k+1)%4]),h0),
                   P(T(*c[(k+1)%4]),h1), P(T(*c[k]),h1), u=5, v=2)
    frustum(EAVE-0.05, -0.25, 10.95, 1.65)
    # upper hip: slopes to ridge along u at v=V/2, ridge u 6..14.85, h 14.1
    rl, rr, rv, rh = (6.0, V/2), (U-6.0, V/2), V/2, 14.1
    inset = 1.65
    g.quad("roof", P(T(inset,inset),10.95), P(T(U-inset,inset),10.95), P(T(*rr),rh), P(T(*rl),rh), u=5, v=2)
    g.quad("roof", P(T(U-inset,V-inset),10.95), P(T(inset,V-inset),10.95), P(T(*rl),rh), P(T(*rr),rh), u=5, v=2)
    g.triangle("roof", P(T(U-inset,inset),10.95), P(T(U-inset,V-inset),10.95), P(T(*rr),rh))
    g.triangle("roof", P(T(inset,V-inset),10.95), P(T(inset,inset),10.95), P(T(*rl),rh))
    # gabled dormers on roof slopes
    def dormer(u, v, facing):
        # facing: unit uv direction outward; box 1.2 wide, window on outer face
        wdir = (abs(facing[1]), abs(facing[0]))  # width axis in uv
        cx, cy = u, v
        corners = []
        for s1 in (-0.62, 0.62):
            for s2 in (-0.75, 0.75):
                corners.append((cx + wdir[0]*s1 + facing[0]*s2, cy + wdir[1]*s1 + facing[1]*s2))
        # walls: outer + sides
        outer = [corners[1], corners[3]] if facing[0] or True else corners[:2]
        # build 4 walls in uv order
        ring = [(cx-wdir[0]*0.62-facing[0]*0.75, cy-wdir[1]*0.62-facing[1]*0.75),
                (cx+wdir[0]*0.62-facing[0]*0.75, cy+wdir[1]*0.62-facing[1]*0.75),
                (cx+wdir[0]*0.62+facing[0]*0.75, cy+wdir[1]*0.62+facing[1]*0.75),
                (cx-wdir[0]*0.62+facing[0]*0.75, cy-wdir[1]*0.62+facing[1]*0.75)]
        for k in range(4):
            seg = (T(*ring[k]), T(*ring[(k+1)%4]))
            B.wall(seg[0], seg[1], 10.55, "trim", 8.85, 0)
        seg = (T(*ring[3]), T(*ring[2]))  # outer face
        B.rect(seg[0], seg[1], 0.5, 0.8, 9.15, 10.35, mullions=1)
        # gable cap: ridge along facing direction
        ridge_b = (cx-facing[0]*0.85, cy-facing[1]*0.85); ridge_f = (cx+facing[0]*0.9, cy+facing[1]*0.9)
        g.triangle("trim", P(T(*ring[3]),10.55), P(T(*ring[2]),10.55), P(T(*ridge_f),11.25))
        g.quad("roof", P(T(*ring[2]),10.55), P(T(*ring[1]),10.55), P(T(*ridge_b),11.25), P(T(*ridge_f),11.25), u=1, v=1)
        g.quad("roof", P(T(*ring[0]),10.55), P(T(*ring[3]),10.55), P(T(*ridge_f),11.25), P(T(*ridge_b),11.25), u=1, v=1)
    for u in (2.6, 5.4, 18.2): dormer(u, 1.15, (0,-1))
    for v in (4.2, 8.8, 13.4): dormer(U-1.15, v, (1,0))
    for v in (5.5, 11.5): dormer(1.15, v, (-1,0))
    for u in (4.0, 10.4, 16.8): dormer(u, V-1.15, (0,1))
    # rear turrets with conical spires (north corners)
    for u in (0.7, U-0.7):
        c = T(u, V-0.4)
        g.cylinder("wall", [c[0], 0, -c[1]], 0.95, EAVE+0.4, segments=14)
        g.cylinder("trim", [c[0], 0, -c[1]], 1.05, 1.25, segments=14)
        g.cone("roof", [c[0], EAVE+0.4, -c[1]], 1.15, 3.2, segments=14)
        g.cylinder("accent", [c[0], EAVE+3.7, -c[1]], 0.07, 0.7, segments=6)
    # ---- square tower, projecting south, u 10.8..15.2, v -0.95..3.5
    tu0, tu1, tv0, tv1, th = 10.8, 15.2, -0.95, 3.5, 12.55
    tsegs = {"front": S(tu0,tv0,tu1,tv0), "east": S(tu1,tv0,tu1,tv1),
             "west": S(tu0,tv1,tu0,tv0)}
    for name, seg in tsegs.items():
        B.wall(seg[0], seg[1], th, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 4.05, "trim", 0.09)          # rusticated stone lower tower
        B.strip(seg[0], seg[1], 8.42, 8.72, "trim", 0.18)
        B.strip(seg[0], seg[1], 10.955, 12.05, "trim", 0.16)     # corbelled band under gablets
        for i in range(6):
            B.arch(seg[0], seg[1], (i+0.5)/6, 0.36, 11.15, 10.955, mat="accent")
    f = tsegs["front"]
    B.arch(f[0], f[1], 0.5, 1.95, 0.3, 3.75, mat="accent", keystone=True)  # main entry
    def arch_outline(wid, h0, h1):
        r=wid/2; spring=h1-r; o=[(-.5,h0),(.5,h0),(.5,spring)]
        for i in range(1,9):
            ang=math.pi*i/8; o.append((0.5*math.cos(ang), spring+r*math.sin(ang)))
        o.append((-.5,spring)); return o
    B.poly(f[0], f[1], 0.5, 2.3, arch_outline(2.3,0.22,3.95), "trim", 0.13)
    B.poly(f[0], f[1], 0.5, 1.95, arch_outline(1.95,0.3,3.75), "accent", 0.16)
    B.poly(f[0], f[1], 0.5, 0.24, [(-.5,3.6),(.5,3.6),(.5,4.25),(-.5,4.25)], "trim", 0.18)
    B.steps(f[0], f[1], 0.5, w=2.6, top=0.35, n=2)
    for t in (0.36, 0.64):
        B.arch(f[0], f[1], t, 0.95, 5.35, 7.65)
    # triple window + roundels above cornice (photo)
    B.arch(f[0], f[1], 0.5, 0.8, 9.25, 10.75)
    for t in (0.24, 0.76):
        B.arch(f[0], f[1], t, 0.45, 9.25, 10.2)
        B.disc(f[0], f[1], t, 0.55, 11.05, mat="accent", ring=True)
    for name in ("east", "west"):
        seg = tsegs[name]
        B.arch(seg[0], seg[1], 0.32, 0.9, 5.35, 7.65)
        B.rect(seg[0], seg[1], 0.32, 0.9, 1.65, 3.6, mullions=1)
        B.arch(seg[0], seg[1], 0.32, 0.65, 9.4, 10.7)
    # four clock gablets + octagonal spire + finial
    tc = T((tu0+tu1)/2, (tv0+tv1)/2)
    for seg, t in [(f, 0.5), (tsegs["east"], 0.32), (tsegs["west"], 0.32)]:
        # triangular gablet outline as trim poly via arch keystone-ish: use disc + triangle
        n, L = B.outward(seg[0], seg[1])
        cx = seg[0][0] + (seg[1][0]-seg[0][0])*t; cy = seg[0][1] + (seg[1][1]-seg[0][1])*t
        d = [(seg[1][0]-seg[0][0])/L, (seg[1][1]-seg[0][1])/L]
        a = [cx-d[0]*1.35+n[0]*0.42, cy-d[1]*1.35+n[1]*0.42]
        bb = [cx+d[0]*1.35+n[0]*0.42, cy+d[1]*1.35+n[1]*0.42]
        apex = [cx+n[0]*0.42, cy+n[1]*0.42]
        g.triangle("wall", P(a, 12.45), P(bb, 12.45), P(apex, 14.15))
        B.disc(seg[0], seg[1], t, 0.95, 13.1, mat="trim", off=0.48)
    g.cylinder("roof", [tc[0], 12.45, -tc[1]], 2.75, TOTAL-0.75-12.45, segments=8, radius_top=0.06)
    g.cylinder("accent", [tc[0], TOTAL-0.85, -tc[1]], 0.06, 0.85, segments=6)
    g.sphere("accent", [tc[0], TOTAL-0.45, -tc[1]], 0.17, segments=10, rings=6)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Jefferson County Courthouse", GERS, B,
        [0.48,0.24,0.18,1], [0.30,0.28,0.27,1], [0.13,0.15,0.18,1], EAVE, TOTAL,
        "Manual bespoke from nomination text + Photos p.1 viewed. Red brick, sandstone foundation/quoins, steep quasi-mansard hip roof with gabled dormers, square south tower offset east with arched entry, clock gablets, octagonal spire to Overture total 18.95m; eave 8.7m by photo proportion (Overture 9.97m above eave). Rear turrets conical. No generator, no photo textures.",
        texture="brick")
