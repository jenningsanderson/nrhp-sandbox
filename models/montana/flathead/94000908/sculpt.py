#!/usr/bin/env python3
"""MANUAL bespoke: Rogers House (94000908), Kalispell, Queen Anne/Gothic Revival.
Read S7 + Photos pp.1,3,5,7,9. Evidence: east (front) + west lancet windows
extending into steeply pitched gables, two-story hexagonal turret NE corner,
two round windows, decorative shinglework gable ends, bay window, scrollwork/
spindles, full-width front porch Tuscan supports, north porch added 1910-27,
small rear porch enclosed (1-story hip-roof rear wing in photos), wood
weatherboard, asphalt roof, concrete foundation. Photo p.1 SE view: front
porch + lattice south end, turret right, south cross-gable paired windows.
p.3 NE: turret 2-story windows both floors, north elevation + north porch door.
p.9 north: turret left, cross-gable lancet, north porch, rear wing right.
p.5/7 west rear: hip-roof 1-story wing, west gable small window, stovepipe.
Footprint Overture 14.9x8.6m simple rectangle (turret/porches/rear wing not
articulated): allocated main block + east porch + west rear wing inside it.
Overture total 8.48m kept as ridge; ML eave 3.63 rejected for 2 stories,
eave 5.6m by photo proportion. Local u=west->east (front +u), v=south->north.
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
 {'gersId':'9543ea5c-191f-463b-97d6-671e6d2d1e29','version':2,
  'outline':[[-114.30856,48.205133],[-114.308758,48.205113],[-114.30874,48.205036],[-114.308542,48.205056],[-114.30856,48.205133]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000908", "9543ea5c-191f-463b-97d6-671e6d2d1e29"
EAVE, TOTAL = 5.6, 8.48

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def norm(p, q):
        dx, dy = q[0]-p[0], q[1]-p[1]; L = math.hypot(dx, dy); return (dx/L, dy/L)
    EU = norm(pts[2], pts[3]); EV = norm(pts[3], pts[0])
    def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
    def F(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    YAW = math.atan2(-EU[1], EU[0])
    def box(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=YAW)
    def walls(u0, v0, u1, v1, h, h0=0.0, mat="wall"):
        for s in [F(u0,v0,u1,v0), F(u1,v0,u1,v1), F(u1,v1,u0,v1), F(u0,v1,u0,v0)]:
            B.wall(s[0], s[1], h, mat, h0)
        return {"S":F(u0,v0,u1,v0), "E":F(u1,v0,u1,v1), "N":F(u1,v1,u0,v1), "W":F(u0,v1,u0,v0)}
    def gable_u(u0, u1, v0, v1, eave, top, over=0.32, gmat="roof"):
        vm = (v0+v1)/2
        B.roof_quad("roof", (T(u0-over,v0-over),eave), (T(u1+over,v0-over),eave), (T(u1+over,vm),top), (T(u0-over,vm),top))
        B.roof_quad("roof", (T(u1+over,v1+over),eave), (T(u0-over,v1+over),eave), (T(u0-over,vm),top), (T(u1+over,vm),top))
        for u in (u0, u1):
            g.triangle(gmat, P(T(u,v0),eave), P(T(u,v1),eave), P(T(u,vm),top))
    def gable_v(u0, u1, v0, v1, eave, top, over=0.3, gmat="roof"):
        um = (u0+u1)/2
        B.roof_quad("roof", (T(u1+over,v0-over),eave), (T(u1+over,v1+over),eave), (T(um,v1+over),top), (T(um,v0-over),top))
        B.roof_quad("roof", (T(u0-over,v1+over),eave), (T(u0-over,v0-over),eave), (T(um,v0-over),top), (T(um,v1+over),top))
        for v in (v0, v1):
            g.triangle(gmat, P(T(u0,v),eave), P(T(u1,v),eave), P(T(um,v),top))
    def hip(u0, u1, v0, v1, eave, top, inset=1.6, over=0.25):
        u0-=over; u1+=over; v0-=over; v1+=over; vm=(v0+v1)/2
        B.roof_quad("roof",(T(u0,v0),eave),(T(u1,v0),eave),(T(u1-inset,vm),top),(T(u0+inset,vm),top))
        B.roof_quad("roof",(T(u1,v1),eave),(T(u0,v1),eave),(T(u0+inset,vm),top),(T(u1-inset,vm),top))
        g.triangle("roof",P(T(u1,v0),eave),P(T(u1,v1),eave),P(T(u1-inset,vm),top))
        g.triangle("roof",P(T(u0,v1),eave),P(T(u0,v0),eave),P(T(u0+inset,vm),top))

    # main 2-story block + west 1-story rear wing (enclosed rear porch)
    main = walls(-3.4, -3.55, 5.1, 3.55, EAVE)
    rear = walls(-7.35, -3.0, -3.4, 2.6, 3.15)
    hip(-7.35, -3.4, -3.0, 2.6, 3.15, 4.35, inset=1.5)
    # foundation band + belt course (photo: trim band between floors)
    for f in (main, rear):
        for s in f.values(): B.strip(s[0], s[1], 0, 0.45, "trim", 0.05)
    for s in main.values(): B.strip(s[0], s[1], 3.05, 3.22, "trim", 0.06)
    # main roof: ridge E-W, east/west gables (shinglework = roof mat), cross gable N-S
    gable_u(-3.4, 5.1, -3.55, 3.55, EAVE, TOTAL)
    gable_v(-2.6, 2.0, -3.55, 3.55, EAVE, 8.15)
    # hexagonal turret, NE corner (u=5.1,v=3.55 corner; centre inset)
    cu, cv, R = 4.5, 2.85, 1.72
    hexpts = [T(cu+R*math.cos(math.radians(60*i+30)), cv+R*math.sin(math.radians(60*i+30))) for i in range(6)]
    for i in range(6):
        a, bb = hexpts[i], hexpts[(i+1)%6]
        B.wall(a, bb, 6.15, "wall", 0)
        B.strip(a, bb, 3.05, 3.22, "trim", 0.06)
        B.strip(a, bb, 5.95, 6.15, "trim", 0.09)
        # windows on east/north-facing facets both floors (photos p.1/p.3)
        midu = cu + R*0.87*math.cos(math.radians(60*i+60)); midv = cv + R*0.87*math.sin(math.radians(60*i+60))
        if midu > cu-0.2 or midv > cv+0.6:
            B.rect(a, bb, 0.5, 0.85, 0.85, 2.65, mullions=1)
            B.rect(a, bb, 0.5, 0.85, 3.65, 5.55, mullions=1)
    apex = T(cu, cv)
    for i in range(6):
        a, bb = hexpts[i], hexpts[(i+1)%6]
        # faceted conical cap with eave flare
        ae = [apex[0]+(a[0]-apex[0])*1.14, apex[1]+(a[1]-apex[1])*1.14]
        be = [apex[0]+(bb[0]-apex[0])*1.14, apex[1]+(bb[1]-apex[1])*1.14]
        g.triangle("roof", P(ae,6.15), P(be,6.15), P(apex,8.12))
    box(cu, cv, 0.18, 0.18, 8.05, 8.4, "trim")  # finial
    # east front: lancet into gable, round window, door + window under porch
    E = main["E"]
    B.gothic(E[0], E[1], 0.36, 1.12, 3.7, 7.5)          # tall lancet (south of turret)
    B.disc(E[0], E[1], 0.62, 0.62, 6.6, "accent", 0.08, ring=True)
    B.door(E[0], E[1], 0.30, w=1.05, h0=0.45, h1=2.75, transom=True)
    B.rect(E[0], E[1], 0.58, 1.15, 0.95, 2.65, mullions=1)
    # full-width front porch (east), Tuscan columns, lattice south end, low hip roof
    pu = 7.05
    box(6.05, 0, 2.1, 7.3, 0.0, 0.45, "trim")            # porch deck
    for v in (-3.35, -1.15, 1.05, 3.3):
        c = T(pu, v); B.column(c[0], c[1], 0.45, 3.15, r=0.14)
    hip(4.95, 7.35, -3.8, 3.8, 3.28, 4.18, inset=0.9, over=0.18)
    lat = F(pu, -3.55, 5.1, -3.55)                        # lattice screen, south end
    B.wall(lat[0], lat[1], 3.15, "trim", 0.45)
    for i in range(5):
        B.rect(lat[0], lat[1], (i+0.5)/5, 0.10, 0.6, 3.0, mat="accent", trim=False, mullions=0)
    B.steps(F(pu,-1.4,pu,1.4)[0], F(pu,-1.4,pu,1.4)[1], 0.5, w=1.8, top=0.45, n=3)
    # south elevation: cross-gable paired windows, bay window, ground windows
    S = main["S"]
    for t in (0.30, 0.44): B.rect(S[0], S[1], t, 0.8, 3.75, 5.85, mullions=0)
    B.disc(S[0], S[1], 0.37, 0.5, 6.95, "accent", 0.08, ring=True)
    for t in (0.18, 0.82): B.rect(S[0], S[1], t, 0.95, 3.7, 5.4, mullions=0)
    for t in (0.18, 0.82): B.rect(S[0], S[1], t, 0.95, 1.0, 2.7, mullions=0)
    # bay window south, angled facets
    bu = -0.3
    bay = [T(bu-1.05,-3.55), T(bu-0.65,-4.25), T(bu+0.65,-4.25), T(bu+1.05,-3.55)]
    for i in range(3):
        B.wall(bay[i], bay[i+1], 2.95, "wall", 0.45)
        B.rect(bay[i], bay[i+1], 0.5, 0.8, 0.95, 2.7, mullions=0)
    B.roof_quad("roof",(bay[0],3.05),(bay[3],3.05),(T(bu+0.8,-3.4),3.55),(T(bu-0.8,-3.4),3.55))
    # north elevation: cross-gable lancet, windows, north porch with door
    N = main["N"]  # runs east->west
    B.gothic(N[0], N[1], 0.62, 0.85, 3.8, 7.2)
    for t in (0.22, 0.85): B.rect(N[0], N[1], t, 0.95, 3.7, 5.4, mullions=0)
    B.rect(N[0], N[1], 0.85, 0.95, 1.0, 2.7, mullions=0)
    # north porch: shed roof on posts, door + multi-pane windows (p.9)
    B.door(N[0], N[1], 0.52, w=1.0, h0=0.35, h1=2.55, transom=False)
    for t in (0.36, 0.68): B.rect(N[0], N[1], t, 1.25, 1.05, 2.5, mullions=2)
    B.roof_quad("roof",(T(-1.9,4.75),2.85),(T(2.3,4.75),2.85),(T(2.3,3.5),3.35),(T(-1.9,3.5),3.35))
    for u in (-1.75, 0.2, 2.15):
        c = T(u, 4.6); B.column(c[0], c[1], 0.0, 2.85, r=0.09, square=True)
    box(0.2, 4.05, 4.3, 1.25, 0.0, 0.32, "trim")
    # west gable + rear wing openings (p.5/7)
    W = main["W"]
    B.rect(W[0], W[1], 0.5, 0.85, 4.3, 5.9, mullions=0)
    B.disc(W[0], W[1], 0.5, 0.45, 6.9, "accent", 0.08, ring=True)
    RW = rear["W"]; B.door(RW[0], RW[1], 0.42, w=0.95, h0=0.25, h1=2.35, transom=False)
    B.rect(rear["S"][0], rear["S"][1], 0.5, 0.8, 1.1, 2.55, mullions=0)
    B.rect(rear["N"][0], rear["N"][1], 0.5, 0.85, 1.05, 2.4, mullions=1)
    # stovepipe near west ridge (photos)
    c = T(-3.0, 0.4); g.cylinder("accent", [c[0], 7.6, -c[1]], 0.09, 1.15, segments=8)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Rogers House", GERS, B,
        [0.62,0.66,0.60,1], [0.32,0.30,0.28,1], [0.15,0.22,0.24,1], EAVE, TOTAL,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9 viewed. Queen Anne/Gothic: hexagonal turret NE, lancets into east/north gables, shinglework gables, full-width east porch Tuscan columns+lattice, north porch, south bay, hip-roof rear wing. Overture total 8.48m kept, eave 5.6m (ML 3.63 rejected). Footprint rectangle simplified; allocation flagged. No generator, no photo textures.",
        texture="clapboard")
