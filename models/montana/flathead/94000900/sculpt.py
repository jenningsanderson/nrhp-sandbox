#!/usr/bin/env python3
"""MANUAL bespoke: Liebig House (94000900; manifest 'Leibig'), Kalispell, ca.1912.
Read Section 7 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12:
from NE, E, SE, NW, SW, W).
Evidence: two-story Queen Anne, complex plan, wrap-around porch, decorative
wood shinglework in gable ends, leaded-glass windows, scrollwork, canted
corners, turned porch supports, composition-shingle hipped-and-gabled roof,
clapboard walls, random-rubble basement, small hipped dormers north+east,
two (former) main entrances, one at south end of porch.
Photos: east front (p.3) porch across front, door south part, front cross-
gable north part with shinglework + 3 small attic windows over canted bay;
north side (p.1) 3 shuttered bays/floor east part, north + east hipped
dormers, brick chimney SE slope; south side (p.5) porch wraps with canted
SE corner above, tall narrow windows; NW (p.7) long side, canted corner,
dormer; west rear (p.11) full gable, shinglework, 2 attic windows, chimney
at ridge, 2+2 windows, basement window, 1-story rear wing at south with
door/steps, canted bay at north.
Footprint OSM rectangle u(east,15deg)-8.33..8.3, v(north)-5.05..5.05
(16.6x10.1m) incl. porch; main inset east/south for wrap porch.
Heights: eave 6.3m, ridge 9.6m by photo proportion; Overture ML 5.38 /
manifest total 7.71 rejected too low for 2 stories + steep roof (flagged).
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
 {'gersId':'5d85e609-3bef-4848-b545-55d22bf79faa','version':2,
  'outline':[[-114.310003,48.204916],[-114.310219,48.204877],[-114.310182,48.204789],[-114.309967,48.204828],[-114.310003,48.204916]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000900", "5d85e609-3bef-4848-b545-55d22bf79faa"
A = math.radians(15.1); EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
YAW = math.atan2(-EU[1], EU[0]); EAVE, RIDGE = 6.3, 9.6

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def W(a, bb, h, mat="wall", h0=0.0, off=0.0): B.wall(T(*a), T(*bb), h, mat, h0, off)
    def R(a, bb, t, w, h0, h1, mat="accent", trim=True, mull=0):
        B.rect(T(*a), T(*bb), t, w, h0, h1, mat=mat, trim=trim, mullions=mull)
    def Q(p4, mat="roof"): g.quad(mat, *[P(T(u, v), h) for u, v, h in p4], u=3, v=2)
    def TRI(p3, mat="wall"): g.triangle(mat, *[P(T(u, v), h) for u, v, h in p3])
    def BOX(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    # main L plan: west block u-8.3..-1 v-5.05..5.05; east block u-1..6.1 v-3.35..5.05
    segs = [((6.1,-3.35),(6.1,5.05)),          # east front
            ((6.1,5.05),(-8.3,5.05)),          # north
            ((-8.3,5.05),(-8.3,-5.05)),        # west rear
            ((-8.3,-5.05),(-1,-5.05)),         # south-west
            ((-1,-5.05),(-1,-3.35)),           # porch return jog
            ((-1,-3.35),(6.1,-3.35))]          # south-east (behind porch)
    for a, bb in segs:
        W(a, bb, EAVE); W(a, bb, 0.85, "trim", 0, 0.07)        # rubble basement
        W(a, bb, EAVE, "trim", EAVE-0.35, 0.12)                # boxed eave/frieze
        W(a, bb, 3.55, "trim", 3.38, 0.06)                     # floor band
    for cu, cv in [(6.1,5.05),(6.1,-3.35),(-8.3,5.05),(-8.3,-5.05)]:
        BOX("trim", cu-0.1, cu+0.1, cv-0.1, cv+0.1, 0.85, EAVE-0.35)
    def shutter_win(a, bb, t, w=0.95, h0=1.25, h1=2.95, shutters=True):
        R(a, bb, t, w, h0, h1, mull=1)
        if shutters:
            n, L = B.outward(T(*a), T(*bb))
            for s in (-1, 1):
                R(a, bb, t+s*(w/2+0.20)/L, 0.34, h0, h1, mat="roof", trim=False)
    # east front: door south, windows center/north; upper canted bays NE + SE
    E = segs[0]
    def te(v): return (v+3.35)/8.4
    B.door(T(*E[0]), T(*E[1]), te(2.2), w=1.05, h0=0.75, h1=2.95, transom=False)
    shutter_win(E[0], E[1], te(-0.4), 0.95, 1.15, 3.0, shutters=False)
    shutter_win(E[0], E[1], te(-2.3), 0.95, 1.15, 3.0, shutters=False)
    for v in (-1.9, 0.4): shutter_win(E[0], E[1], te(v), 0.82, 4.15, 5.85)
    # canted corner bays (angled wall + window) NE upper, SE upper, NW
    def canted(a, bb, h0, h1):
        W(a, bb, h1, "wall", h0, 0.02); R(a, bb, 0.5, 0.75, h0+0.35, h1-0.45)
    canted((6.35,3.45),(5.35,5.3), 3.55, EAVE)
    canted((6.35,-1.75),(5.15,-3.6), 3.55, EAVE)
    canted((-8.55,3.6),(-7.55,5.3), 0.85, EAVE)
    # north side shuttered bays
    N = segs[1]
    def tn(u): return (6.1-u)/14.4
    for u in (4.6, 1.8, -1.2, -4.6):
        shutter_win(N[0], N[1], tn(u), 0.95, 4.15, 5.85)
        shutter_win(N[0], N[1], tn(u), 0.95, 1.25, 2.95)
    R(N[0], N[1], tn(-7.2), 0.8, 0.25, 0.75)                   # basement
    # south sides
    SWs, SEs = segs[3], segs[5]
    for u in (-6.8, -4.2, -2.2):
        shutter_win(SWs[0], SWs[1], (u+8.3)/7.3, 0.9, 4.15, 5.85)
        shutter_win(SWs[0], SWs[1], (u+8.3)/7.3, 0.9, 1.25, 2.95)
    for u in (0.8, 3.4):
        R(SEs[0], SEs[1], (u+1)/7.1, 0.85, 4.15, 5.9)          # tall narrow upper (p.5)
        R(SEs[0], SEs[1], (u+1)/7.1, 0.95, 1.15, 3.0)
    B.door(T(*SEs[0]), T(*SEs[1]), (5.2+1)/7.1, w=1.0, h0=0.75, h1=2.9, transom=False)  # 2nd entrance
    # west rear (p.11): 2 second-floor, single+paired ground, basement, gable attic
    Wf = segs[2]
    def tw(v): return (5.05-v)/10.1
    for v in (2.3, -2.3): R(Wf[0], Wf[1], tw(v), 0.95, 4.15, 5.85)
    R(Wf[0], Wf[1], tw(2.3), 0.95, 1.25, 2.95)
    R(Wf[0], Wf[1], tw(-2.3), 1.7, 1.45, 2.85, mull=1)
    R(Wf[0], Wf[1], tw(2.6), 1.6, 0.2, 0.7)
    # 1-story rear wing south-west, door + steps west (within footprint south edge)
    BOX("wall", -8.3, -5.6, -5.05, -3.1, 0.85, 3.3)
    Q([(-8.55,-5.3,3.3),(-5.35,-5.3,3.3),(-5.35,-3.0,3.85),(-8.55,-3.0,3.85)])
    B.door(T(-8.3,-5.05), T(-8.3,-3.1), 0.5, w=0.95, h0=0.85, h1=2.9, transom=False)
    B.steps(T(-8.3,-5.05), T(-8.3,-3.1), 0.5, w=1.4, top=0.85, n=4)
    # ---- roof: main gable ridge v=0 u-8.55..3.2, hip to east; west gable wall
    Q([(-8.55,5.35,EAVE),(3.2,5.35,EAVE),(3.2,0,RIDGE),(-8.55,0,RIDGE)])       # north slope
    Q([(3.2,-5.35,EAVE),(-8.55,-5.35,EAVE),(-8.55,0,RIDGE),(3.2,0,RIDGE)])    # south slope
    TRI([(6.4,-3.6,EAVE),(6.4,5.35,EAVE),(3.2,0,RIDGE)], "roof")               # east hip
    Q([(3.2,5.35,EAVE),(6.4,5.35,EAVE),(3.2,0,RIDGE),(3.2,0,RIDGE)])
    Q([(6.4,-3.6,EAVE),(3.2,-5.35,EAVE),(3.2,0,RIDGE),(3.2,0,RIDGE)])
    TRI([(-8.3,-5.05,EAVE),(-8.3,5.05,EAVE),(-8.3,0,RIDGE)])                   # west shingle gable
    for v in (1.35, -1.35): R(Wf[0], Wf[1], tw(v), 0.7, 7.15, 8.35)
    B.disc(T(*Wf[0]), T(*Wf[1]), 0.5, 0.55, 8.95, mat="trim", ring=True)        # gable ornament
    # front cross-gable north-east: ridge v=3.1, east gable face u=6.35
    Q([(1.6,5.35,EAVE),(6.55,5.35,EAVE),(6.55,3.45,9.05),(1.6,3.45,9.05)])
    Q([(6.55,1.55,EAVE),(1.6,1.55,EAVE),(1.6,3.45,9.05),(6.55,3.45,9.05)])
    TRI([(6.35,1.65,EAVE),(6.35,5.25,EAVE),(6.35,3.45,9.05)])
    for v in (2.7, 3.45, 4.2): R((6.35,1.65),(6.35,5.25), (v-1.65)/3.6, 0.45, 6.7, 7.55)
    B.disc(T(6.35,1.65), T(6.35,5.25), 0.5, 0.45, 8.15, mat="trim", ring=True)
    # hipped dormers north (u-1.8) + east hip (v-1.6)
    def dormer(u, v, face):
        BOX("wall", u-0.75, u+0.75, v-0.65, v+0.65, 6.9, 8.15)
        Q([(u-0.95,v-0.85,8.15),(u+0.95,v-0.85,8.15),(u+0.45,v,8.75),(u-0.45,v,8.75)])
        Q([(u+0.95,v+0.85,8.15),(u-0.95,v+0.85,8.15),(u-0.45,v,8.75),(u+0.45,v,8.75)])
        TRI([(u+0.95,v-0.85,8.15),(u+0.95,v+0.85,8.15),(u+0.45,v,8.75)], "roof")
        TRI([(u-0.95,v+0.85,8.15),(u-0.95,v-0.85,8.15),(u-0.45,v,8.75)], "roof")
        if face == "N": R((u-0.75,v+0.65),(u+0.75,v+0.65), 0.5, 0.85, 7.15, 8.0)
        else: R((u+0.75,v-0.65),(u+0.75,v+0.65), 0.5, 0.85, 7.15, 8.0)
    dormer(-1.8, 3.55, "N"); dormer(4.9, -1.7, "E")
    # chimneys: west ridge + SE slope brick
    BOX("roof", -8.15, -7.45, -0.35, 0.35, 8.6, 10.45); BOX("trim", -8.22, -7.38, -0.42, 0.42, 10.3, 10.48)
    BOX("roof", 3.9, 4.6, -2.2, -1.5, 7.6, 9.95); BOX("trim", 3.83, 4.67, -2.27, -1.43, 9.8, 9.98)
    # ---- wrap porch east + south: deck, turned posts, railing, hip/flat roof
    BOX("trim", 6.1, 8.3, -5.05, 5.05, 0.35, 0.75)
    BOX("trim", -1.0, 6.1, -5.05, -3.35, 0.35, 0.75)
    BOX("wall", 6.1, 8.3, -5.05, 5.05, 0, 0.35); BOX("wall", -1.0, 6.1, -5.05, -3.35, 0, 0.35)
    posts = [(8.05,v) for v in (-4.8,-2.4,0.0,2.4,4.8)] + [(u,-4.8) for u in (-0.7,1.7,4.1)]
    for u, v in posts:
        c = T(u, v); B.column(c[0], c[1], 0.75, 3.35, r=0.09)
        BOX("trim", u-0.15, u+0.15, v-0.15, v+0.15, 3.05, 3.35)   # scroll bracket block
    # porch roof slabs (slight slope) + fascia
    Q([(5.95,-5.3,3.72),(5.95,5.3,3.72),(8.55,5.3,3.38),(8.55,-5.3,3.38)])
    Q([(-1.2,-3.2,3.72),(6.2,-3.2,3.72),(8.55,-5.3,3.38),(-1.2,-5.3,3.38)])
    BOX("trim", 8.42, 8.56, -5.3, 5.3, 3.12, 3.4); BOX("trim", -1.2, 8.55, -5.42, -5.28, 3.12, 3.4)
    def rail(u0, u1, v0, v1):
        BOX("trim", min(u0,u1), max(u0,u1) if u0!=u1 else u0+0.08,
            min(v0,v1), max(v0,v1) if v0!=v1 else v0+0.08, 1.55, 1.66)
        n = max(2, int(math.hypot(u1-u0, v1-v0)/0.18))
        for i in range(n+1):
            u = u0+(u1-u0)*i/n; v = v0+(v1-v0)*i/n
            BOX("trim", u-0.022, u+0.022, v-0.022, v+0.022, 0.75, 1.57)
    rail(8.05, 8.05, -4.8, 1.4); rail(8.05, 8.05, 3.1, 4.8)   # gap at east door
    rail(-0.7, 8.05, -4.8, -4.8); rail(8.05, 6.2, 4.8, 4.8)
    B.steps(T(*E[0]), T(*E[1]), te(2.2), w=1.6, top=0.75, n=3)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Liebig House", GERS, B,
        [0.87,0.85,0.80,1],[0.34,0.33,0.32,1],[0.16,0.20,0.22,1], EAVE, RIDGE,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. 2-story Queen Anne clapboard, hipped+gabled roof, front cross-gable w/ shinglework, canted corners, wrap porch E+S on turned posts, hipped dormers N+E, shuttered windows, west shingle gable, rear wing. Eave 6.3m ridge 9.6m by photo proportion; Overture ML 5.38/manifest 7.71 rejected too low (flagged). No generator, no photo textures.",
        texture="clapboard")
