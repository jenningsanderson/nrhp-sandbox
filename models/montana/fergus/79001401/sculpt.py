#!/usr/bin/env python3
"""MANUAL bespoke: Masonic Temple (79001401), 322 W Broadway, Lewistown, 1908.
Read S7 + Photo p.1 corner view (caption p.2: front faces SE). Evidence:
detached 3-story+basement, rectangular block occupying most of 90x50ft lot,
light-gray rock-faced sandstone, commercial 1st floor plate glass w/ metallic
grill frieze (later buff siding), freestanding Roman-arch entrance: 2 square
chamfered shafts, Corinthian capitals, smooth ashlar arch, bracketed keystone
w/ Masonic emblem, recessed splayed backdrop. Upper lodge floors: 2-story
colossal Ionic pilasters smooth ashlar uniting upper stories, 3rd-story arched
windows w/ keystones (west lodge-room stained-glass semicircles), attic frieze
inscribed 'Masonic Temple', ogee moulding, projecting cornice w/ modillions,
built-up medieval crenelated roof/parapet. Photo: SE front 5 bays (arched 3rd,
rect 2nd, pilasters grouping 2-1-2, '1908' tablet), storefronts + arch entry
centre-right, SW long side pilasters + arched/rect windows, storefronts near
corner, dentilled cornice, raised parapet centre.
Footprint: rotated rectangle 15.0m SE front x 27.8m deep NW (50x90ft lot).
Local u NE along front, v NW depth. Height: Overture 8.57m rejected for
3 stories+frieze/parapet; cornice 11.5m, parapet 12.7m by photo, flagged.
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
 {'gersId':'721f9c32-68b6-4547-89a5-58550d520f43','version':2,
  'outline':[[-109.4276934,47.0655456],[-109.4279538,47.0657257],[-109.4280909,47.0656288],[-109.4278346,47.0654509],[-109.4276934,47.0655456]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "79001401", "721f9c32-68b6-4547-89a5-58550d520f43"
EU = (0.717, 0.697); EV = (-0.697, 0.717); ORIGIN = (9.75, -9.9)  # front centre
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
YAW = math.atan2(-EU[1], EU[0])
CORNICE = 11.5
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    U0, U1, V1 = -7.5, 7.5, 27.8
    faces = {"front": S(U0, 0, U1, 0), "ne": S(U1, 0, U1, V1),
             "rear": S(U1, V1, U0, V1), "sw": S(U0, V1, U0, 0)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], CORNICE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.65, "trim", 0.07)       # stone base
        B.strip(seg[0], seg[1], 3.95, 4.3, "trim", 0.13)     # sill band above storefronts
        B.strip(seg[0], seg[1], 10.15, 10.85, "wall", 0.1)   # attic frieze
        B.strip(seg[0], seg[1], 10.85, 11.05, "trim", 0.2)   # ogee moulding
        B.strip(seg[0], seg[1], 11.05, CORNICE, "trim", 0.34)  # projecting cornice
        # modillions under cornice
        L = math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1])
        n = max(6, int(L / 0.62))
        for i in range(n):
            B.rect(seg[0], seg[1], (i + 0.5) / n, 0.22, 10.78, 11.08,
                   mat="trim", trim=False, mullions=0)
        # crenelated parapet: continuous low wall + merlon blocks
        B.strip(seg[0], seg[1], CORNICE, 12.15, "wall", 0.02)
        for i in range(n):
            if i % 2 == 0:
                B.rect(seg[0], seg[1], (i + 0.5) / n, 0.55, 12.15, 12.5,
                       mat="wall", trim=False, mullions=0)
    a, bb, c, d = T(U0, 0), T(U1, 0), T(U1, V1), T(U0, V1)
    g.quad("roof", P(a, 11.9), P(bb, 11.9), P(c, 11.9), P(d, 11.9), u=5, v=9, normal=[0, 1, 0])
    def obox(u, v, w, dep, h0, h1, mat="wall"):
        cc = T(u, v); g.box(mat, [cc[0], (h0 + h1) / 2, -cc[1]], [w, h1 - h0, dep], yaw=YAW)
    obox(0, 0.35, 7.5, 0.8, CORNICE, 12.7, "wall")           # raised parapet centre front
    obox(0, 0.35, 7.7, 0.95, 12.7, 12.84, "trim")
    f = faces["front"]
    def at(u): return (u - U0) / (U1 - U0)
    # colossal Ionic pilasters uniting upper stories (front: grouping 2-1-2)
    for u in (-7.05, -1.55, 1.55, 7.05):
        B.poly(f[0], f[1], at(u), 0.85, [(-.5, 4.3), (.5, 4.3), (.5, 10.15), (-.5, 10.15)], "trim", 0.22)
        B.rect(f[0], f[1], at(u), 1.05, 9.8, 10.15, mat="trim", trim=False, mullions=0)  # Ionic capital
        B.disc(f[0], f[1], at(u - 0.32), 0.26, 9.97, "trim", 0.16, seg=8)  # volutes
        B.disc(f[0], f[1], at(u + 0.32), 0.26, 9.97, "trim", 0.16, seg=8)
        B.rect(f[0], f[1], at(u), 1.0, 4.3, 4.65, mat="trim", trim=False, mullions=0)
    bays = (-5.6, -3.1, 0.0, 3.1, 5.6)
    for u in bays:
        B.arch(f[0], f[1], at(u), 1.35, 7.55, 9.95, keystone=True)   # 3rd arched
        B.rect(f[0], f[1], at(u), 1.35, 4.85, 7.05, mullions=1)      # 2nd rectangular
    B.rect(f[0], f[1], at(0), 1.0, 7.08, 7.48, mat="trim", trim=False, mullions=0)  # 1908 tablet
    B.strip(f[0], f[1], 10.3, 10.7, "trim", 0.13)  # 'MASONIC TEMPLE' frieze band
    # ground storefronts + grill/siding frieze band
    B.strip(f[0], f[1], 3.25, 3.95, "trim", 0.1)
    for u in (-5.2, -2.4, 4.9):
        B.rect(f[0], f[1], at(u), 2.5, 0.55, 3.2, mullions=1)
    B.door(f[0], f[1], at(-0.6), w=1.1, h0=0.15, h1=2.8, transom=True)
    # freestanding Roman-arch entrance centre-right: shafts, capitals, arch, keystone
    eu = 1.9
    for du in (-1.05, 1.05):
        cc = T(eu + du, -0.85)
        B.column(cc[0], cc[1], 0, 2.55, r=0.3, mat="wall", square=True)
        obox(eu + du, -0.85, 0.95, 0.95, 2.55, 2.95, "trim")  # Corinthian capital approx
        obox(eu + du, -0.85, 0.85, 0.85, 0, 0.4, "trim")
    aseg = S(eu - 1.55, -0.85, eu + 1.55, -0.85)
    B.arch(aseg[0], aseg[1], 0.5, 3.1, 2.55, 4.7, mat="wall", keystone=True)
    B.disc(aseg[0], aseg[1], 0.5, 0.42, 4.62, "accent", 0.14, seg=4)  # Masonic emblem keystone
    B.door(f[0], f[1], at(eu), w=1.7, h0=0.15, h1=2.95, double=True, transom=True)  # recessed entry
    B.steps(f[0], f[1], at(eu), w=2.6, top=0.24, n=2)
    # SW long side (photo left): pilasters, arched 3rd, rect 2nd, storefronts near front
    sw = faces["sw"]  # u=U0, v V1->0
    def swt(v): return 1 - v / V1
    for v in (1.2, 8.5, 15.8, 23.1, 27.2):
        B.rect(sw[0], sw[1], swt(v), 0.8, 4.3, 10.15, mat="wall", trim=False, mullions=0)
        B.rect(sw[0], sw[1], swt(v), 1.0, 9.8, 10.15, mat="trim", trim=False, mullions=0)
    for v in (3.2, 5.9, 10.4, 13.1, 17.7, 20.4, 25.0):
        B.arch(sw[0], sw[1], swt(v), 1.25, 7.55, 9.95, keystone=True)
        B.rect(sw[0], sw[1], swt(v), 1.25, 4.85, 7.05, mullions=1)
    for v in (2.6, 5.6):
        B.rect(sw[0], sw[1], swt(v), 2.3, 0.55, 3.2, mullions=1)
    B.strip(sw[0], sw[1], 3.25, 3.95, "trim", 0.1)
    for v in (10.5, 15.5, 20.5, 25.0):
        B.rect(sw[0], sw[1], swt(v), 1.1, 1.0, 2.9, mullions=0)
    B.door(sw[0], sw[1], swt(8.2), w=1.15, h0=0.15, h1=2.8, transom=False)
    # NE long side: same lodge rhythm, plainer ground (inferred)
    ne = faces["ne"]
    for v in (1.2, 8.5, 15.8, 23.1, 27.2):
        B.rect(ne[0], ne[1], v / V1, 0.8, 4.3, 10.15, mat="wall", trim=False, mullions=0)
        B.rect(ne[0], ne[1], v / V1, 1.0, 9.8, 10.15, mat="trim", trim=False, mullions=0)
    for v in (3.2, 5.9, 10.4, 13.1, 17.7, 20.4, 25.0):
        B.arch(ne[0], ne[1], v / V1, 1.25, 7.55, 9.95, keystone=True)
        B.rect(ne[0], ne[1], v / V1, 1.25, 4.85, 7.05, mullions=1)
        B.rect(ne[0], ne[1], v / V1, 1.1, 1.0, 2.9, mullions=0)
    # rear NW: plain stone, regular windows, door
    r = faces["rear"]
    for u in (-5.4, -2.7, 0, 2.7, 5.4):
        t = (U1 - u) / (U1 - U0)
        B.arch(r[0], r[1], t, 1.2, 7.55, 9.9, keystone=True)
        B.rect(r[0], r[1], t, 1.2, 4.85, 7.0, mullions=1)
        B.rect(r[0], r[1], t, 1.1, 1.0, 2.9, mullions=0)
    B.door(r[0], r[1], 0.5, w=1.2, h0=0.15, h1=2.8, transom=False)
    obox(-5.5, 24.5, 0.9, 0.9, 11.9, 13.6, "wall")  # chimney
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Masonic Temple", GERS, B,
        [0.73, 0.70, 0.64, 1], [0.34, 0.33, 0.32, 1], [0.16, 0.20, 0.24, 1],
        CORNICE, 12.84,
        "Manual bespoke from S7+Photo p.1 viewed (front SE). Light-gray rock-faced sandstone, "
        "colossal Ionic pilasters, 5-bay SE front arched 3rd/rect 2nd, frieze + modillion cornice, "
        "crenelated parapet raised centre, storefronts, freestanding Roman-arch entrance w/ emblem "
        "keystone, pilastered SW/NE sides. Cornice 11.5m/parapet 12.84m by photo proportion; "
        "Overture 8.57m rejected, flagged. Rotated 15x27.8m footprint (50x90ft lot) used as-is. "
        "No generator, no photo textures.",
        texture="stone")
