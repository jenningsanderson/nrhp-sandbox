#!/usr/bin/env python3
"""MANUAL bespoke: Lodge Grass Merchandise Company Store (87001275), 1920.
S7+Photos pp.1,3 viewed: rectangular brick (stretcher course) commercial
structure, flat roof + parapet walls; south facade recessed doorway in
center w/ large single-pane windows either side; wood-frame tin-covered
awning across south entry on slender posts; above porch roof two long narrow
multipane skylight windows w/ central signboard between (lettering omitted);
east elevation two arched windows + one display window, boarded; northern
rear cinder-block addition w/ shed roof. Photo p.3: tall false-front parapet
panel above skylights, awning posts, deep shade storefront. P.1: blank east
side w/ tall boarded opening near front corner + two small windows, low rear
shed at far end.
Footprint 10.35m (S facade) x 8.6m rotated rectangle fits front width:height
in p.3; rear cinder addition is NOT in footprint - modeled as evidence form
projecting north, flagged. Height 6.3m parapet ~ Overture 6.63m retained.
Local u ENE along south facade, v NNW inward.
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
 {'gersId':'fdb5700f-8646-40e1-817b-fe4f3d5601fb','version':4,
  'outline':[[-107.3654619,45.315412],[-107.3655872,45.3153853],[-107.3655551,45.315311],[-107.3654299,45.3153378],[-107.3654619,45.315412]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "87001275", "fdb5700f-8646-40e1-817b-fe4f3d5601fb"
EU = (0.949, 0.290); EV = (-0.302, 0.953); ORIGIN = (1.3, -4.1)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
PARAPET = 6.3
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    U0, U1, V1 = -5.17, 5.17, 8.6
    faces = {"front": S(U0,0,U1,0), "east": S(U1,0,U1,V1),
             "rear": S(U1,V1,U0,V1), "west": S(U0,V1,U0,0)}
    for name, seg in faces.items():
        h = PARAPET if name == "front" else 5.95
        B.wall(seg[0], seg[1], h, "wall", 0, 0)
        B.strip(seg[0], seg[1], h-0.22, h, "trim", 0.07)       # parapet coping
    a, bb, c, d = T(U0,0), T(U1,0), T(U1,V1), T(U0,V1)
    g.quad("roof", P(a,5.8), P(bb,5.8), P(c,5.8), P(d,5.8), u=5, v=4, normal=[0,1,0])
    f = faces["front"]
    def at(u): return (u-U0)/(U1-U0)
    # recessed central entry: dark recess bay, paired door set in, cheek piers
    B.rect(f[0], f[1], 0.5, 2.5, 0.1, 3.25, mat="accent", trim=False, mullions=0)
    B.door(f[0], f[1], 0.5, w=1.5, h0=0.12, h1=2.85, double=True, transom=True)
    for u in (-1.45, 1.45):
        B.rect(f[0], f[1], at(u), 0.5, 0, 3.35, mat="wall", trim=False, mullions=0)
    # large single-pane display windows either side, mesh-covered lower sash
    for u in (-3.35, 3.35):
        B.rect(f[0], f[1], at(u), 3.1, 0.65, 3.05, mullions=1)
        for hh in (1.05, 1.45, 1.85):
            B.rect(f[0], f[1], at(u), 3.1, hh, hh+0.05, mat="trim", trim=False, mullions=0)
        B.rect(f[0], f[1], at(u), 3.3, 0.35, 0.65, mat="wall", trim=False, mullions=0)
    # tin awning full width on slender posts, sloping down outward (south)
    n = [EU[1], -EU[0]]  # outward south
    a1, a2 = T(U0-0.15, 0), T(U1+0.15, 0)
    o1 = [a1[0]+n[0]*2.35, a1[1]+n[1]*2.35]; o2 = [a2[0]+n[0]*2.35, a2[1]+n[1]*2.35]
    g.quad("roof", P(o1,3.28), P(o2,3.28), P(a2,3.78), P(a1,3.78), u=10, v=2)
    for u in (-5.0, -2.5, 0, 2.5, 5.0):
        p = T(u, 0); B.column(p[0]+n[0]*2.25, p[1]+n[1]*2.25, 0, 3.3, r=0.055, mat="accent")
    # above awning: two long multipane skylight windows + blank signboard
    for u in (-2.85, 2.85):
        B.rect(f[0], f[1], at(u), 3.4, 4.05, 4.72, mullions=5)
    B.rect(f[0], f[1], 0.5, 2.5, 4.35, 5.15, mat="trim", trim=False, mullions=0)
    B.rect(f[0], f[1], 0.5, 2.7, 5.15, 5.28, mat="wall", trim=False, mullions=0)
    # false-front parapet panel (recessed panel field in photo p.3)
    B.rect(f[0], f[1], 0.5, 9.2, 5.35, 6.02, mat="wall", trim=False, mullions=0)
    B.strip(f[0], f[1], 5.28, 5.4, "trim", 0.06)
    # east elevation: tall boarded display near front + two arched windows
    e = faces["east"]
    B.rect(e[0], e[1], 1.1/V1, 1.25, 0.25, 3.3, mat="trim", trim=True, mullions=0)
    for hh in (1.1, 1.9, 2.7):
        B.rect(e[0], e[1], 1.1/V1, 1.25, hh, hh+0.06, mat="accent", trim=False, mullions=0)
    for v in (4.2, 6.6):
        B.arch(e[0], e[1], v/V1, 0.95, 1.7, 3.55)
        B.rect(e[0], e[1], v/V1, 0.8, 1.75, 3.25, mat="accent", trim=False, mullions=0)  # boarding
    # west side plain, one small window; rear door + window
    w = faces["west"]
    B.rect(w[0], w[1], 1-4.5/V1, 0.85, 2.0, 3.3, mullions=0)
    r = faces["rear"]
    B.door(r[0], r[1], (U1-(-3.2))/(U1-U0), w=1.1, h0=0.15, h1=2.7, transom=False)
    B.rect(r[0], r[1], (U1-0.5)/(U1-U0), 1.0, 1.8, 3.3, mullions=0)
    # rear cinder-block shed addition (evidence form, outside footprint)
    # local rect u 1.2..5.0, v 8.6..11.3, walls trim-gray, shed roof sloping north
    corners = [T(1.2,8.6), T(5.0,8.6), T(5.0,11.3), T(1.2,11.3)]
    for i in range(4):
        B.wall(corners[i], corners[(i+1)%4], 3.1, "trim", 0, 0)
    g.quad("roof", P(T(1.0,8.5),3.55), P(T(5.2,8.5),3.55),
           P(T(5.2,11.5),2.95), P(T(1.0,11.5),2.95), u=4, v=2)
    seg = S(5.0,8.6,5.0,11.3)
    B.rect(seg[0], seg[1], 0.5, 0.85, 1.5, 2.6, mullions=0)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Lodge Grass Merchandise Company Store", GERS, B,
      [0.46,0.29,0.22,1], [0.34,0.33,0.31,1], [0.17,0.20,0.24,1], PARAPET, PARAPET,
      "Manual bespoke from S7+Photos pp.1,3 viewed. Brick flat-roof store, south recessed central door, large displays, full-width tin awning on posts, two multipane skylight windows + blank signboard above, false-front parapet 6.3m (~Overture 6.63m), boarded east arched windows, rear cinder shed addition modeled outside footprint (flagged). No lettering, no generator, no photo textures.",
      texture="brick")
