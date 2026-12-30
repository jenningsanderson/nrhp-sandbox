#!/usr/bin/env python3
"""MANUAL bespoke: Ringleberg, Cornelius, House (86003673), Kalispell, ca.1901.
Read nomination text + Photos pp.1,3,5,7 viewed (captions 2,4,6,8).
Evidence: "2 1/2 story, wood frame, late Queen Anne"; "four intersecting
gables with a wide, balconied front porch, two story corner turret, and an
enclosed back porch"; "foundation of argilite rubble stone... drop siding
and a variety of patterned shinglework... boxed cornices"; east primary
facade "projecting, pedimented side entrance and full width raised porch...
Ionic columns resting on paneled wooden pedestals... hipped roof porch...
closed rail... lattice work below"; "half-hexagonal bay on both the northern
and southern facades"; "Palladian window with a small, diamond-shaped motif
above, placed in the recessed arch of the gable"; "open rail balcony...
above the porch roof"; "two story turret with a conical roof... northeast
corner... two 1/1 double hung windows on both floors"; "one story, hipped
with intersecting gable roof rear wing... enclosed porch to the west".
Photo p.1 east: steep front gable, big recessed arch, turret right, pediment
entry left-of-center. P.3 north+east: turret, cross gable, half-hex bay.
P.5 west: 1-story rear wing, diamond motif in gable. P.7 south facade.
Footprint Overture 19.1x9.6m rotated rectangle fits porch+main+rear wing
depth; turret/bays project ~0.4m beyond it (flagged minor). Eave 6.4m ~
Overture ML height 6.34m; gable 10.6m, turret cone 11.4m by photo proportion.
Local frame u=east along footprint long axis, v=north.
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
 {'gersId':'a16aa998-9cc8-4207-890e-ee262051b5d8','version':2,
  'outline':[[-114.3146958,48.1877261],[-114.3149473,48.1876896],[-114.3149194,48.1876043],[-114.314668,48.1876408],[-114.3146958,48.1877261]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86003673", "a16aa998-9cc8-4207-890e-ee262051b5d8"
EU = (0.978, 0.209); EV = (-0.209, 0.978)
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
EAVE, GABLE, TURRET_TOP = 6.4, 10.6, 11.4
YAW = math.atan2(-EU[1], EU[0])

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def qf(a, bb, t, w, h0, h1, mat, off=0.08):
        n, L = B.outward(a, bb); d = [(bb[0]-a[0])/L, (bb[1]-a[1])/L]
        cx = a[0]+(bb[0]-a[0])*t+n[0]*off; cy = a[1]+(bb[1]-a[1])*t+n[1]*off
        c1 = [cx-d[0]*w/2, cy-d[1]*w/2]; c2 = [cx+d[0]*w/2, cy+d[1]*w/2]
        g.quad(mat, P(c1,h0), P(c2,h0), P(c2,h1), P(c1,h1), normal=[n[0],0,-n[1]])
    def win(a, bb, t, w=0.95, h0=1.5, h1=3.1):
        qf(a, bb, t, w+0.18, h0-0.06, h1+0.06, "trim", 0.055)
        qf(a, bb, t, w, h0, h1, "accent", 0.08)
        qf(a, bb, t, w, (h0+h1)/2-0.035, (h0+h1)/2+0.035, "trim", 0.095)
    def block(u0, u1, v0, v1, h, base=True):
        faces = {"east": (T(u1,v0), T(u1,v1)), "north": (T(u1,v1), T(u0,v1)),
                 "west": (T(u0,v1), T(u0,v0)), "south": (T(u0,v0), T(u1,v0))}
        for a, bb in faces.values():
            B.wall(a, bb, h, "wall", 0, 0)
            if base:
                B.strip(a, bb, 0, 0.72, "trim", 0.09)        # argilite stone foundation
        return faces
    # ---- main block + rear wing
    main = block(-3.2, 7.3, -4.35, 4.35, EAVE)
    for name in ("north", "south", "east"):
        a, bb = main[name]
        B.strip(a, bb, 3.32, 3.52, "trim", 0.10)             # floor band / shingle break
        B.strip(a, bb, EAVE-0.28, EAVE, "trim", 0.16)        # boxed cornice
    rear = block(-9.55, -3.2, -3.6, 3.6, 3.35)
    # ---- roofs: main ridge along u, cross gables N/S, rear hip/gable
    def roofq(a, bb, c, d): B.roof_quad("roof", a, bb, c, d)
    roofq((T(-3.6,-4.75),EAVE),(T(7.65,-4.75),EAVE),(T(7.65,0),GABLE),(T(-3.6,0),GABLE))
    roofq((T(7.65,4.75),EAVE),(T(-3.6,4.75),EAVE),(T(-3.6,0),GABLE),(T(7.65,0),GABLE))
    # east gable triangle (shingle) + west gable of main block
    for u in (7.3, -3.2):
        g.triangle("wall", P(T(u,-4.35),EAVE), P(T(u,4.35),EAVE), P(T(u,0),GABLE))
    for sgn in (1, -1):                                      # cross gables
        vc, uc, hw, peak = sgn*4.35, 1.8, 1.7, 9.7
        roofq((T(uc-hw,sgn*4.8),EAVE),(T(uc-hw,0),peak),(T(uc+hw,0),peak),(T(uc+hw,sgn*4.8),EAVE)) \
            if False else None
        # two planes: ridge along v at uc
        B.roof_quad("roof", (T(uc-hw, sgn*4.8), EAVE), (T(uc-hw, sgn*0.4), EAVE+1.2),
                    (T(uc, sgn*0.4), peak), (T(uc, sgn*4.8), peak))
        B.roof_quad("roof", (T(uc+hw, sgn*0.4), EAVE+1.2), (T(uc+hw, sgn*4.8), EAVE),
                    (T(uc, sgn*4.8), peak), (T(uc, sgn*0.4), peak))
        g.triangle("wall", P(T(uc-hw,vc),EAVE), P(T(uc+hw,vc),EAVE), P(T(uc,vc),peak))
    # rear wing roof: hip-ish gable ridge along u
    roofq((T(-9.8,-3.95),3.35),(T(-3.0,-3.95),3.35),(T(-3.0,0),5.3),(T(-9.8,0),5.3))
    roofq((T(-3.0,3.95),3.35),(T(-9.8,3.95),3.35),(T(-9.8,0),5.3),(T(-3.0,0),5.3))
    g.triangle("wall", P(T(-9.55,-3.6),3.35), P(T(-9.55,3.6),3.35), P(T(-9.55,0),5.3))
    # ---- NE turret: cylinder + conical roof + finial
    tc = T(6.9, 3.55)
    g.cylinder("wall", [tc[0], 0, -tc[1]], 1.45, 6.95, segments=18)
    g.cylinder("trim", [tc[0], 0, -tc[1]], 1.52, 0.72, segments=18)
    g.cylinder("trim", [tc[0], 3.35, -tc[1]], 1.53, 0.2, segments=18)
    g.cone("roof", [tc[0], 6.85, -tc[1]], 1.72, TURRET_TOP-6.85, segments=18)
    g.sphere("trim", [tc[0], TURRET_TOP+0.12, -tc[1]], 0.13, segments=10, rings=6)
    for ang_deg in (0, 55, 110):                             # turret windows E/NE/N
        a = math.radians(ang_deg)
        diru, dirv = math.cos(a), math.sin(a)
        c = T(6.9+1.47*diru, 3.55+1.47*dirv)
        tang = T(6.9+1.47*diru-0.5*dirv, 3.55+1.47*dirv+0.5*diru)
        tang2 = T(6.9+1.47*diru+0.5*dirv, 3.55+1.47*dirv-0.5*diru)
        for h0, h1 in ((1.45,3.15),(4.0,5.9)):
            win(tang, tang2, 0.5, 0.78, h0, h1)
    # ---- east facade: recessed arch + Palladian + diamond + attic window
    a, bb = main["east"]                                     # t: v=-4.35..4.35
    def tv(v): return (v + 4.35) / 8.7
    B.arch(a, bb, tv(-0.7), 3.1, 4.15, 8.55, mat="trim")     # recessed arch field
    B.arch(a, bb, tv(-0.7), 1.15, 4.7, 7.15)                 # Palladian center
    win(a, bb, tv(-2.05), 0.8, 4.85, 6.35); win(a, bb, tv(0.65), 0.8, 4.85, 6.35)
    B.disc(a, bb, tv(-0.7), 0.42, 8.95, "accent", 0.10, ring=True, seg=4)  # diamond motif
    win(a, bb, tv(-0.7), 0.72, 9.25, 10.05)                  # attic 6/1
    win(a, bb, tv(-3.3), 0.95, 1.5, 3.1); win(a, bb, tv(1.9), 0.95, 1.5, 3.1)
    win(a, bb, tv(-3.3), 0.9, 4.15, 5.95)
    B.door(a, bb, tv(-1.35), w=1.15, h0=0.78, h1=3.05, transom=True)  # entry (behind porch)
    # ---- full-width raised front porch, hipped roof, balcony above
    pf = (T(9.5,-4.5), T(9.5,2.6))                           # porch front (turret at NE)
    for v in (-4.35, -2.9, -0.35, 1.15, 2.55):               # Ionic columns on pedestals
        c = T(9.35, v)
        g.box("trim", [c[0], 1.05, -c[1]], [0.46, 0.62, 0.46], yaw=YAW)   # pedestal
        B.column(c[0], c[1], 1.36, 3.42, r=0.13)
    c = T(7.55, -4.35); B.column(c[0], c[1], 1.36, 3.42, r=0.13)
    # porch floor, closed rail, lattice below
    c = T(8.45, -0.95); g.box("trim", [c[0], 0.72, -c[1]], [2.3, 0.16, 7.3], yaw=YAW)
    B.wall(pf[0], pf[1], 1.72, "wall", 0.78, 0)              # closed rail
    B.strip(pf[0], pf[1], 0.05, 0.68, "accent", 0.02)        # lattice shadow band
    B.strip(pf[0], pf[1], 1.72, 1.84, "trim", 0.06)
    side = (T(7.3,-4.5), T(9.5,-4.5))
    B.wall(side[0], side[1], 1.72, "wall", 0.78, 0)
    B.strip(side[0], side[1], 0.05, 0.68, "accent", 0.02)
    # hipped porch roof
    B.roof_quad("roof", (T(7.2,-4.85),3.55), (T(9.85,-4.85),3.55),
                (T(9.85,2.95),3.55), (T(7.2,2.95),3.55)) if False else None
    roofq((T(9.85,-4.85),3.5),(T(9.85,2.95),3.5),(T(8.9,2.2),4.25),(T(8.9,-4.1),4.25))
    roofq((T(7.2,-4.85),3.5),(T(9.85,-4.85),3.5),(T(8.9,-4.1),4.25),(T(7.2,-4.1),4.25))
    roofq((T(9.85,2.95),3.5),(T(7.2,2.95),3.5),(T(7.2,2.2),4.25),(T(8.9,2.2),4.25))
    c = T(8.05, -0.95); g.box("roof", [c[0], 4.22, -c[1]], [1.8, 0.1, 6.4], yaw=YAW)
    # pedimented entry projection over steps (photo p.1)
    for v in (-2.15, -0.55):
        c = T(9.75, v); B.column(c[0], c[1], 0.78, 3.3, r=0.12)
    g.triangle("trim", P(T(9.85,-2.45),3.35), P(T(9.85,0.75-1.5),3.35), P(T(9.85,-1.35),4.25))
    roofq((T(9.95,-2.55),3.35),(T(8.6,-2.55),3.35),(T(8.6,-1.35),4.3),(T(9.95,-1.35),4.3))
    roofq((T(8.6,-0.15),3.35),(T(9.95,-0.15),3.35),(T(9.95,-1.35),4.3),(T(8.6,-1.35),4.3))
    B.steps(pf[0], pf[1], ( -1.35 + 4.5) / 7.1, w=1.9, top=0.78, n=4)
    # balcony rail above porch roof, in front of Palladian (photo p.1/3)
    bf = (T(8.75,-2.6), T(8.75,1.2))
    B.strip(bf[0], bf[1], 5.18, 5.28, "trim", 0.03)
    for i in range(13):
        t = i / 12
        qf(bf[0], bf[1], t, 0.07, 4.3, 5.22, "trim", 0.03)
    # ---- north & south facades: half-hex bays + windows
    for name, sgn in (("north", 1), ("south", -1)):
        a, bb = main[name]
        def tu(u, a=a, bb=bb):  # u from -3.2..7.3 mapped on face direction
            return (7.3 - u) / 10.5 if sgn > 0 else (u + 3.2) / 10.5
        for u in (-1.8, 0.2, 4.6, 6.2):
            win(a, bb, tu(u), 0.92, 4.15, 5.95)
        for u in (-1.8, 5.9):
            win(a, bb, tu(u), 0.95, 1.5, 3.15)
        win(a, bb, tu(1.8), 0.72, 7.3, 8.6)                  # cross-gable attic
        B.disc(a, bb, tu(1.8), 0.36, 9.05, "accent", 0.10, ring=True, seg=4)
        # half-hexagonal bay at u=2.9, 1 story + hipped cap
        bu, bv = 2.9, sgn * 4.35
        bay = [T(bu-1.25, bv), T(bu-0.75, bv+sgn*0.78), T(bu+0.75, bv+sgn*0.78), T(bu+1.25, bv)]
        for i in range(3):
            B.wall(bay[i], bay[i+1], 3.3, "wall", 0, 0)
            B.strip(bay[i], bay[i+1], 0, 0.72, "trim", 0.09)
            win(bay[i], bay[i+1], 0.5, 0.85, 1.35, 3.0)
        bc = T(bu, bv + sgn*0.35)
        g.cone("roof", [bc[0], 3.3, -bc[1]], 1.55, 0.85, segments=6)
    # ---- rear wing windows/doors (text: N sash, W enclosed porch, S colored pair)
    a, bb = rear["north"]; win(a, bb, 0.5, 0.9, 1.4, 2.9)
    a, bb = rear["south"]
    win(a, bb, 0.42, 0.8, 1.5, 2.6); win(a, bb, 0.58, 0.8, 1.5, 2.6)
    a, bb = rear["west"]
    win(a, bb, 0.28, 1.15, 1.15, 2.75); win(a, bb, 0.72, 1.15, 1.15, 2.75)
    B.disc(a, bb, 0.5, 0.5, 4.35, "accent", 0.10, ring=True, seg=4)  # west diamond (p.5)
    B.door(a, bb, 0.5, w=1.05, h0=0.35, h1=2.6, transom=False)
    # chimney
    c = T(4.4, 1.6); g.box("wall", [c[0], 9.6, -c[1]], [0.75, 2.6, 0.75], yaw=YAW)
    g.box("trim", [c[0], 10.92, -c[1]], [0.92, 0.14, 0.92], yaw=YAW)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Ringleberg, Cornelius, House", GERS, B,
        [0.93, 0.90, 0.84, 1], [0.30, 0.28, 0.27, 1], [0.15, 0.18, 0.22, 1],
        EAVE, TURRET_TOP + 0.25,
        "Manual bespoke from nomination text + Photos pp.1,3,5,7. Late Queen "
        "Anne 2.5-story wood frame on Overture 19.1x9.6m footprint: steep "
        "intersecting gables, NE two-story turret with conical roof, east "
        "recessed arch + Palladian window + diamond motif, full-width raised "
        "hipped porch with Ionic columns on pedestals, pedimented entry, "
        "balcony above porch roof, half-hex bays N/S, 1-story rear wing with "
        "enclosed west porch, stone foundation. Eave 6.4m ~ Overture ML "
        "6.34m; turret 11.65m by photo proportion. No generator, no photo "
        "textures.", texture="clapboard")
