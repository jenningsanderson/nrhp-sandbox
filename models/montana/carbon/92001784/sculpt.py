#!/usr/bin/env python3
"""MANUAL bespoke: Greenblatt, Samuel, House (92001784), 1911, Colonial Revival.
Read S7 + Photos pp.1(N+W view SE),3(east gambrel end),7(south front);
pp.5 garage + 9 shed are non-contributing (supplementary record) - NOT modeled.
Evidence: 1.5-story wood-frame, clapboard, concrete foundation, side-gambrel
roof (ridge E-W, gambrel ends E/W, photo p.3 two upper windows) with
intersecting front (south) gambrel, wood shingles in south gambrel peak,
Palladian motif (rect 1/1 flanked by arched 1/1) + round trefoil window
(boarded) in south peak, wide boxed eaves w/ partial returns, brick chimney
at ridge intersection, enclosed near-full-width south porch (clapboard rails,
bands of 1/1 fixed windows, low hip roof, centered 8-light door w/ 10-light
sidelights), enclosed rear porch (sliding windows, half-light door east wall),
centered south main entry w/ oval light flanked by cottage windows.
Principal facade south onto W. River St (text). Footprint ML 11.6x13.1m
rotated ~2deg used as outer envelope: main block 9.6x8.8 + porches N/S.
Heights by photo proportion: wall/gambrel spring 3.5m, break 6.6m, main
ridge 9.6m; Overture ML 6.66m sits mid-gambrel (neither eave nor ridge),
generator total 10.49m slightly high - flagged.
Local: u east along south footprint edge, v north."""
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
 {'gersId':'a8e8ac50-4306-48b2-89f7-f5ea39acc5e4','version':4,
  'outline':[[-108.9098258,45.3921277],[-108.9099747,45.3921242],[-108.9099691,45.3920057],[-108.9098201,45.3920092],[-108.9098258,45.3921277]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "92001784", "a8e8ac50-4306-48b2-89f7-f5ea39acc5e4"
EU = (0.997, 0.033); EV = (-0.033, 0.997)   # along footprint edges
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
SPRING, BREAK, RIDGE = 3.5, 6.0, 9.2
YAW = math.atan2(-EU[1], EU[0])

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g; B.c = (0, 0)
    def lbox(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    # main block walls u -4.8..4.8, v -4.2..4.6
    faces = {"south": S(-4.8,-4.2, 4.8,-4.2), "east": S(4.8,-4.2, 4.8,4.6),
             "north": S(4.8,4.6, -4.8,4.6), "west": S(-4.8,4.6, -4.8,-4.2)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], SPRING, "wall")
        B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.05)          # concrete foundation
        B.strip(seg[0], seg[1], SPRING-0.28, SPRING, "trim", 0.22)  # boxed eave
    # gambrel end walls E/W (profile in v,h): clapboard
    prof = [(-4.2,SPRING),(-3.15,BREAK),(0.2,RIDGE-0.05),(3.55,BREAK),(4.6,SPRING)]
    for u in (4.8, -4.8):
        seg = S(u,-4.2,u,4.6); L = 8.8
        outline = [((v-0.2)/L, h) for v, h in prof] + [( (4.6-0.2)/L, SPRING-0.1), ((-4.2-0.2)/L, SPRING-0.1)]
        B.poly(seg[0], seg[1], 0.5, L, outline, "wall", 0.0)
        # partial eave returns at gambrel spring corners
        for v in (-4.2, 4.6):
            lbox("trim", u-0.15, u+0.15, v-0.5 if v>0 else v, v+0.5 if v<0 else v, SPRING-0.28, SPRING)
    # side gambrel roof: lower steep + upper slopes N/S, ridge E-W at v=0.2
    for sgn, ve, vb in ((-1,-4.55,-3.15),(1,4.95,3.55)):
        B.roof_quad("roof", (T(-5.15,ve),SPRING), (T(5.15,ve),SPRING), (T(5.15,vb),BREAK), (T(-5.15,vb),BREAK))
        B.roof_quad("roof", (T(-5.15,vb),BREAK), (T(5.15,vb),BREAK), (T(5.15,0.2),RIDGE), (T(-5.15,0.2),RIDGE))
    # intersecting front gambrel: width u -2.6..2.6, south end v=-4.2, ridge N-S h8.9
    fseg = S(-3.2,-4.25, 3.2,-4.25)
    fout = [(-0.5,SPRING),(-2.15/6.4,6.1),(0,8.55),(2.15/6.4,6.1),(0.5,SPRING),(0.5,SPRING-0.1),(-0.5,SPRING-0.1)]
    B.poly(fseg[0], fseg[1], 0.5, 6.4, fout, "wall", 0.02)
    # wood-shingle peak overlay (roof mat) above Palladian
    B.poly(fseg[0], fseg[1], 0.5, 6.4, [(-1.5/6.4,6.9),(0,8.5),(1.5/6.4,6.9)], "roof", 0.06)
    for sgn in (-1, 1):
        B.roof_quad("roof", (T(sgn*3.45,-4.55),SPRING), (T(sgn*3.45,0.4),SPRING+1.1),
                    (T(sgn*2.15,0.4),6.1+0.85), (T(sgn*2.15,-4.55),6.1))
        B.roof_quad("roof", (T(sgn*2.15,-4.55),6.1), (T(sgn*2.15,0.4),6.95),
                    (T(0,0.4),9.1), (T(0,-4.55),8.55))
    # Palladian motif + round trefoil (boarded -> trim disc w/ spokes)
    B.rect(fseg[0], fseg[1], 0.5, 0.8, 4.5, 5.95, mullions=0)
    for t in (0.5-1.15/6.4, 0.5+1.15/6.4):
        B.arch(fseg[0], fseg[1], t, 0.58, 4.5, 5.85)
    B.disc(fseg[0], fseg[1], 0.5, 0.6, 7.3, "roof", 0.09, ring=True)  # boarded trefoil
    for ang in (90, 210, 330):  # trefoil spokes
        dx, dy = 0.24*math.cos(math.radians(ang)), 0.24*math.sin(math.radians(ang))
        B.poly(fseg[0], fseg[1], 0.5+dx/2/6.4, abs(dx)+0.06,
               [(-0.5,7.3+dy/2-0.03),(0.5,7.3+dy/2-0.03),(0.5,7.3+dy/2+0.03),(-0.5,7.3+dy/2+0.03)], "accent", 0.11)
    # south main entry (behind enclosed porch) + cottage windows
    sf = faces["south"]
    B.door(sf[0], sf[1], 0.5, w=1.05, h0=0.45, h1=2.6, transom=False)
    B.disc(sf[0], sf[1], 0.5, 0.42, 2.15, "accent", 0.1)  # oval light approx
    for t in (0.22, 0.78):
        B.rect(sf[0], sf[1], t, 1.5, 1.0, 2.7, mullions=1)  # cottage windows
    # enclosed front porch: u -5.3..5.3, v -6.5..-4.2, low hip roof
    pf = {"south": S(-5.3,-6.5, 5.3,-6.5), "east": S(5.3,-6.5, 5.3,-4.2), "west": S(-5.3,-4.2, -5.3,-6.5)}
    for seg in pf.values():
        B.wall(seg[0], seg[1], 2.95, "wall")
        B.strip(seg[0], seg[1], 0, 0.4, "trim", 0.05)
    # hip roof over porch (local, via roof quads)
    B.roof_quad("roof", (T(-5.55,-6.75),3.0), (T(5.55,-6.75),3.0), (T(4.2,-4.1),3.85), (T(-4.2,-4.1),3.85))
    for sgn in (-1, 1):
        g.triangle("roof", P(T(sgn*5.55,-6.75),3.0), P(T(sgn*5.55,-4.1),3.0), P(T(sgn*4.2,-4.1),3.85))
    ps = pf["south"]
    B.door(ps[0], ps[1], 0.5, w=1.0, h0=0.4, h1=2.55, transom=False)
    for t in (0.5-0.85/10.6, 0.5+0.85/10.6):  # 10-light sidelights
        B.rect(ps[0], ps[1], t, 0.42, 0.75, 2.55, mullions=0)
    for t in (0.10, 0.24, 0.76, 0.90):        # bands of fixed 1/1 windows
        B.rect(ps[0], ps[1], t, 1.25, 1.05, 2.6, mullions=1)
    for name in ("east", "west"):
        seg = pf[name]; B.rect(seg[0], seg[1], 0.5, 1.3, 1.05, 2.6, mullions=1)
    B.steps(ps[0], ps[1], 0.5, w=1.8, top=0.4, n=2)
    # enclosed rear porch: u -3.4..3.4, v 4.6..6.5, shed/hip roof, sliding windows
    rf = {"north": S(3.4,6.5, -3.4,6.5), "east": S(3.4,4.6, 3.4,6.5), "west": S(-3.4,6.5, -3.4,4.6)}
    for seg in rf.values():
        B.wall(seg[0], seg[1], 2.8, "wall"); B.strip(seg[0], seg[1], 0, 0.4, "trim", 0.05)
    B.roof_quad("roof", (T(3.6,6.7),2.85), (T(-3.6,6.7),2.85), (T(-3.6,4.5),3.5), (T(3.6,4.5),3.5))
    for t in (0.25, 0.5, 0.75):
        B.rect(rf["north"][0], rf["north"][1], t, 1.1, 1.1, 2.45, mullions=1)
    B.door(rf["east"][0], rf["east"][1], 0.5, w=0.95, h0=0.4, h1=2.45, transom=False)  # half-light east door
    B.rect(rf["west"][0], rf["west"][1], 0.5, 1.0, 1.1, 2.45, mullions=1)
    # E/W gambrel ends: two upper (photo p.3), two ground; N upper pair
    for name in ("east", "west"):
        seg = faces[name]
        for t in (0.32, 0.68):
            B.rect(seg[0], seg[1], t, 0.85, 4.7, 6.15, mullions=0)
            B.rect(seg[0], seg[1], t, 0.95, 1.05, 2.75, mullions=0)
    nf = faces["north"]
    for t in (0.14, 0.86):
        B.rect(nf[0], nf[1], t, 0.95, 1.05, 2.75, mullions=0)
    # brick chimney at ridge intersection (wall mat reads brick-red? use roof-dark box + trim cap)
    c = T(0, 0.2); g.box("roof", [c[0], 9.55, -c[1]], [0.7, 1.3, 0.7], yaw=YAW)
    g.box("trim", [c[0], 10.22, -c[1]], [0.86, 0.14, 0.86], yaw=YAW)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Greenblatt, Samuel, House", GERS, B,
        [0.90,0.87,0.80,1], [0.34,0.29,0.25,1], [0.16,0.20,0.24,1], SPRING, 10.3,
        "Manual bespoke from S7+Photos pp.1,3,7 viewed (garage/shed non-contributing, not modeled). "
        "1.5-story clapboard Colonial Revival, side gambrel + intersecting south gambrel, shingle peak, "
        "Palladian + boarded round trefoil window, enclosed front porch w/ window bands + sidelight door, "
        "enclosed rear porch, brick chimney at ridge crossing. Gambrel spring 3.5m ridge 9.2m chimney 10.3m "
        "by photo proportion; Overture ML height 6.66m is mid-gambrel, not eave/ridge (flagged). "
        "ML footprint 11.6x13.1m used as envelope incl porches. No generator, no photo textures.",
        texture="clapboard")
