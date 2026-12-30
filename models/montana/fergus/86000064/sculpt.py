#!/usr/bin/env python3
"""MANUAL bespoke: Lewistown Merchantile Company (86000064), 1916, 220 E Main.
S7+Photos pp.1,3,5 viewed: massive 2-story dark common-bond brick wholesale
grocery, symmetrically designed street facade, slightly projecting corner
pilasters, shouldered low-slope triangular pediment centered on street
elevation, formal entry w/ flanking pilasters + small pediment in relief,
precast coping + diamond accents in parapet, string course/panel below
parapet, belt course above 1st-floor windows, 2-3-2 double-hung 1/1 second
floor framed by corbelled brick, large display windows w/ divided-lite
transoms, sidewalls subdivided into modular bays by pilasters w/ corbeled
parapet, concrete substructure. Photo: entry left, blank sign panel over
displays (lettering omitted), SW side awning over loading openings, chimney
near front of side roof.
Footprint 19.6x30.3m rotated rectangle fits front:depth ratio in photos;
facade = SE short edge (Main St frontage NW side of street; SW side + entry-at-S-corner geometry in p.1/p.3).
Height: Overture 5.26m rejected - 2 tall stories + parapet/pediment by photo
proportion: parapet 8.8m, pediment 9.7m. Local u NE along facade, v SE inward.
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
 {'gersId':'1e28058a-e01d-42c5-9ef9-fd024f911685','version':2,
  'outline':[[-109.422343,47.068435],[-109.422528,47.068312],[-109.422247,47.068116],[-109.422062,47.068239],[-109.422343,47.068435]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000064", "1e28058a-e01d-42c5-9ef9-fd024f911685"
EU = (0.719, 0.694); EV = (-0.702, 0.712); ORIGIN = (10.65, -10.8)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
PARAPET = 8.8
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    U0, U1, V1 = -9.8, 9.8, 30.3
    faces = {"front": S(U0,0,U1,0), "ne": S(U1,0,U1,V1),
             "rear": S(U1,V1,U0,V1), "sw": S(U0,V1,U0,0)}
    for name, seg in faces.items():
        h = PARAPET if name == "front" else 8.45
        B.wall(seg[0], seg[1], h, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.05)          # concrete substructure
        B.strip(seg[0], seg[1], h-0.28, h, "trim", 0.10)       # precast coping
    a, bb, c, d = T(U0,0), T(U1,0), T(U1,V1), T(U0,V1)
    g.quad("roof", P(a,8.3), P(bb,8.3), P(c,8.3), P(d,8.3), u=6, v=8, normal=[0,1,0])
    f = faces["front"]
    def at(u): return (u-U0)/(U1-U0)
    # shouldered triangular pediment, centered (photo p.3)
    B.poly(f[0], f[1], 0.5, 12.4,
           [(-.5,8.45),(-.38,8.45),(-.32,9.1),(0,9.85),(.32,9.1),(.38,8.45),(.5,8.45)],
           "wall", 0.22)
    B.poly(f[0], f[1], 0.5, 11.0,
           [(-.5,8.55),(-.36,8.55),(-.30,9.05),(0,9.7),(.30,9.05),(.36,8.55),(.5,8.55),
            (.5,8.38),(-.5,8.38)], "trim", 0.10)
    B.rect(f[0], f[1], 0.5, 5.6, 8.68, 9.12, mat="wall", trim=False, mullions=0)  # pediment panel
    # diamond precast accents in parapet frieze + string course/panel
    for i in range(11):
        u = -8.6 + i*1.72
        B.poly(f[0], f[1], at(u), 0.42, [(0,7.78),(.5,8.02),(0,8.26),(-.5,8.02)], "trim", 0.09)
    B.strip(f[0], f[1], 7.55, 7.72, "trim", 0.08)
    B.strip(f[0], f[1], 4.62, 4.88, "wall", 0.12)              # belt course
    B.strip(f[0], f[1], 4.88, 5.0, "trim", 0.08)
    # corner pilasters w/ capitals + skintled tops
    for u in (-9.25, 9.25):
        B.rect(f[0], f[1], at(u), 0.95, 0.5, 8.55, mat="wall", trim=False, mullions=0)
        B.rect(f[0], f[1], at(u), 1.25, 7.95, 8.35, mat="trim", trim=False, mullions=0)
        B.rect(f[0], f[1], at(u), 1.15, 0.5, 0.95, mat="trim", trim=False, mullions=0)
    # second floor 2-3-2
    for u in (-7.1, -5.9, -1.25, 0, 1.25, 5.9, 7.1):
        B.rect(f[0], f[1], at(u), 0.95, 5.45, 7.35, mullions=0)
        B.rect(f[0], f[1], at(u), 1.2, 7.35, 7.52, mat="wall", trim=False, mullions=0)  # corbel head
    # blank sign panel over displays (lettering omitted by rule)
    B.rect(f[0], f[1], at(2.2), 8.4, 4.02, 4.6, mat="trim", trim=False, mullions=0)
    # formal entry left: pilasters, pediment in relief, door + transom
    B.door(f[0], f[1], at(-6.5), w=1.5, h0=0.25, h1=3.1, double=True, transom=True)
    for u in (-7.55, -5.45):
        B.rect(f[0], f[1], at(u), 0.55, 0.5, 3.85, mat="wall", trim=False, mullions=0)
        B.rect(f[0], f[1], at(u), 0.75, 3.6, 3.85, mat="trim", trim=False, mullions=0)
    B.poly(f[0], f[1], at(-6.5), 2.9, [(-.5,3.85),(.5,3.85),(0,4.45)], "trim", 0.12)
    B.steps(f[0], f[1], at(-6.5), w=2.2, top=0.28, n=2)
    B.rect(f[0], f[1], at(-8.7), 0.85, 1.1, 3.0, mullions=0)   # small window far left
    # display windows w/ divided-lite transoms
    for u in (-2.6, 1.4, 5.4):
        B.rect(f[0], f[1], at(u), 3.3, 0.75, 3.05, mullions=2)
        B.rect(f[0], f[1], at(u), 3.3, 3.18, 3.85, mat="accent", trim=False, mullions=5)
    B.rect(f[0], f[1], at(8.6), 1.1, 0.9, 3.2, mullions=0)
    # SW side: pilaster bays, upper windows, awning over loading openings (p.1)
    sw = faces["sw"]  # rear -> front
    def atv(v): return 1 - v/V1
    for v in (5, 10, 15, 20, 25):
        B.rect(sw[0], sw[1], atv(v), 0.8, 0.5, 8.3, mat="wall", trim=False, mullions=0)
        B.rect(sw[0], sw[1], atv(v), 1.0, 7.9, 8.25, mat="trim", trim=False, mullions=0)
    for v in (3.2, 7.5, 12.5, 17.5, 22.5, 27.5):
        B.rect(sw[0], sw[1], atv(v), 1.0, 5.5, 7.3, mullions=0)
    for v in (6, 11, 21, 26):
        B.rect(sw[0], sw[1], atv(v), 2.2, 0.8, 3.4, mullions=1)
    B.door(sw[0], sw[1], atv(16), w=1.6, h0=0.2, h1=3.2, double=True, transom=False)
    # sloped awning along rear half of SW side on posts
    a1, a2 = T(U0, 13), T(U0, 23)
    n = [-EV[0]*0 - EU[0], -EU[1]]  # outward SW = -EU
    o1 = [a1[0] + n[0]*2.4, a1[1] + n[1]*2.4]; o2 = [a2[0] + n[0]*2.4, a2[1] + n[1]*2.4]
    g.quad("roof", P(o1,3.55), P(o2,3.55), P(a2,4.25), P(a1,4.25), u=8, v=1)
    for v in (13.5, 16.5, 19.5, 22.5):
        p = T(U0, v); B.column(p[0] + n[0]*2.3, p[1] + n[1]*2.3, 0, 3.55, r=0.07, mat="accent")
    # NE side (unseen, inferred regular bays) + rear loading
    ne = faces["ne"]
    for v in (5, 10, 15, 20, 25):
        B.rect(ne[0], ne[1], v/V1, 0.8, 0.5, 8.3, mat="wall", trim=False, mullions=0)
    for v in (3.2, 7.5, 12.5, 17.5, 22.5, 27.5):
        B.rect(ne[0], ne[1], v/V1, 1.0, 5.5, 7.3, mullions=0)
        B.rect(ne[0], ne[1], v/V1, 1.1, 1.0, 3.3, mullions=0)
    r = faces["rear"]
    for u in (-6.5, -2.2, 2.2, 6.5):
        B.rect(r[0], r[1], (U1-u)/(U1-U0), 1.05, 5.5, 7.3, mullions=0)
    B.door(r[0], r[1], 0.5, w=2.6, h0=0.15, h1=3.6, double=True, transom=False)
    for u in (-6, 6):
        B.rect(r[0], r[1], (U1-u)/(U1-U0), 2.2, 0.9, 3.3, mullions=1)
    # chimney near front of SW roof edge (photo p.1) + rear stack
    for u, v in [(-8.6, 4.5), (7.5, 26)]:
        c = T(u, v); yaw = math.atan2(-EU[1], EU[0])
        g.box("wall", [c[0], 9.0, -c[1]], [0.85, 1.9, 0.85], yaw=yaw)
        g.box("trim", [c[0], 9.95, -c[1]], [1.05, 0.18, 1.05], yaw=yaw)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Lewistown Merchantile Company", GERS, B,
      [0.34,0.23,0.19,1], [0.27,0.26,0.25,1], [0.16,0.20,0.24,1], PARAPET, 9.85,
      "Manual bespoke from S7+Photos pp.1,3,5 viewed. Dark brick 2-story wholesale block, SE street facade w/ shouldered pediment 9.7m, parapet 8.8m, diamond precast accents, corner pilasters, 2-3-2 upper windows, formal entry, display windows w/ divided transoms, SW pilaster bays + awning. Overture height 5.26m rejected by photo proportion (flagged). Blank sign panel, no lettering, no generator, no photo textures.",
      texture="brick")
