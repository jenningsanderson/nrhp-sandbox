#!/usr/bin/env python3
"""MANUAL bespoke: Sauser--Mercord Building (94000911), Kalispell Main St.
Read S7 + Photos pp.1,3,5,7. Evidence: two-story brick, actually two
buildings 1901 (south) + 1925 (north) sharing wall, same projecting cornice
with dentils, corbeled brickwork under cornice, slightly arched windows
concrete sills, 1-over-1 double-hung, first floors remodeled, south bldg
originally centered parapet + two pairs windows + rough-dressed stone
pilasters each side of front, painted signs, rear 1-story addition 1950s/60s,
rubber membrane roof. Photos: dark brick front 8 upper arched windows 4+4,
dentil cornice, parapet piers, two storefronts sign bands plate glass,
painted side wall (p.1/p.5), long side arched windows + rear addition (p.7).
Footprint Overture 41.8x15.3m: east short edge 15.3m = front width fits
photo; 41.8m depth likely merged/rear lots - allocated 29m main + 11m
1-story rear addition inside it, flagged. Overture height 5.68m rejected
for 2 tall commercial stories; parapet 8.6m by facade proportion.
Local u=west(rear)->east(front), v=south->north.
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
 {'gersId':'dd7cf471-aee4-4a99-8f8c-65083a775450','version':2,
  'outline':[[-114.31316,48.1948305],[-114.3126126,48.1949205],[-114.3126623,48.1950547],[-114.313196,48.194967],[-114.3132097,48.1949647],[-114.31316,48.1948305]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000911", "dd7cf471-aee4-4a99-8f8c-65083a775450"
EAVE, TOTAL = 8.6, 8.95  # parapet / parapet piers

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def norm(p, q):
        dx, dy = q[0]-p[0], q[1]-p[1]; L = math.hypot(dx, dy); return (dx/L, dy/L)
    EU = norm(pts[0], pts[1]); EV = norm(pts[1], pts[2])
    def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
    def F(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    YAW = math.atan2(-EU[1], EU[0])
    def box(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=YAW)
    def walls(u0, v0, u1, v1, h, h0=0.0, mat="wall"):
        for s in [F(u0,v0,u1,v0), F(u1,v0,u1,v1), F(u1,v1,u0,v1), F(u0,v1,u0,v0)]:
            B.wall(s[0], s[1], h, mat, h0)
        return {"S":F(u0,v0,u1,v0), "E":F(u1,v0,u1,v1), "N":F(u1,v1,u0,v1), "W":F(u0,v1,u0,v0)}
    UF, V = 20.85, 7.62          # front plane / half width (15.3m)
    main = walls(UF-29.0, -V, UF, V, EAVE)
    # flat roof slab behind parapet
    a,bb,c,d = T(UF-29,-V), T(UF,-V), T(UF,V), T(UF-29,V)
    g.quad("roof", P(a,8.35), P(bb,8.35), P(c,8.35), P(d,8.35), u=8, v=4, normal=[0,1,0])
    # rear 1-story addition (1950s/60s), paneled, awning + windows (p.7)
    rear = walls(UF-40.5, -V+0.7, UF-29.0, V-0.7, 4.3)
    a,bb,c,d = T(UF-40.5,-V+0.7), T(UF-29,-V+0.7), T(UF-29,V-0.7), T(UF-40.5,V-0.7)
    g.quad("roof", P(a,4.32), P(bb,4.32), P(c,4.32), P(d,4.32), u=4, v=4, normal=[0,1,0])
    for s in rear.values(): B.strip(s[0], s[1], 4.05, 4.3, "trim", 0.08)
    for t in (0.25, 0.5, 0.75):
        B.rect(rear["S"][0], rear["S"][1], t, 1.5, 1.1, 3.2, mullions=1)
        B.rect(rear["N"][0], rear["N"][1], 1-t, 1.5, 1.1, 3.2, mullions=1)
    B.door(rear["W"][0], rear["W"][1], 0.5, w=1.1, h0=0.1, h1=2.6, transom=False)
    B.rect(rear["W"][0], rear["W"][1], 0.22, 1.4, 1.2, 3.1, mullions=1)
    # cornice: corbeled steps + dentil row + parapet cap, front + sides return
    for name in ("E", "S", "N"):
        s = main[name]
        B.strip(s[0], s[1], 7.55, 7.85, "wall", 0.16)
        B.strip(s[0], s[1], 7.85, 8.18, "trim", 0.30)
        B.strip(s[0], s[1], 8.42, EAVE, "trim", 0.20)
    E = main["E"]
    for i in range(36):
        B.rect(E[0], E[1], (i+0.5)/36, 0.20, 8.18, 8.42, mat="trim", trim=False, mullions=0)
    for name in ("S", "N"):
        s = main[name]
        for i in range(40):
            B.rect(s[0], s[1], (i+0.5)/40, 0.20, 8.18, 8.42, mat="trim", trim=False, mullions=0)
    # parapet piers with caps: corners + centre division (photos)
    for v in (-V+0.35, 0.0, V-0.35):
        box(UF-0.1, v, 0.75, 0.85, EAVE-0.1, TOTAL-0.12, "wall")
        box(UF-0.1, v, 0.95, 1.05, TOTAL-0.12, TOTAL, "trim")
    # stone pilasters at front corners + centre party-wall division strip
    for t in (0.025, 0.5, 0.975):
        B.rect(E[0], E[1], t, 0.42, 0.0, 7.55, mat="trim", trim=False, mullions=0)
    # upper front: 8 slightly arched windows 4+4, concrete sills
    for i, v in enumerate([-6.05,-4.35,-2.65,-0.95, 0.95,2.65,4.35,6.05]):
        t = (v+V)/(2*V)
        B.arch(E[0], E[1], t, 1.02, 4.85, 7.25)
    # belt / sign band between floors (blank panels, no lettering)
    B.strip(E[0], E[1], 3.85, 4.55, "wall", 0.14)
    for vc in (-3.85, 3.85):
        sg = F(UF, vc-2.8, UF, vc+2.8); B.strip(sg[0], sg[1], 3.95, 4.45, "trim", 0.19)
    B.strip(E[0], E[1], 4.55, 4.72, "wall", 0.10)
    # ground storefronts: two shops, plate glass, recessed doors, bulkheads
    for vc in (-3.85, 3.85):
        t = (vc+V)/(2*V)
        B.rect(E[0], E[1], t-0.115, 2.6, 0.75, 3.75, mullions=2)
        B.rect(E[0], E[1], t+0.115, 2.6, 0.75, 3.75, mullions=2)
        B.door(E[0], E[1], t, w=1.15, h0=0.08, h1=3.15, transom=True)
        B.strip(F(UF, vc-3.3, UF, vc+3.3)[0], F(UF, vc-3.3, UF, vc+3.3)[1], 0.0, 0.72, "trim", 0.09)
    # long side elevations: arched upper windows, plainer ground (p.5/p.7)
    S = main["S"]  # rear->front
    for i in range(7):
        B.arch(S[0], S[1], 0.14+i*0.125, 1.0, 4.85, 7.15)
    for t in (0.3, 0.55, 0.8):
        B.rect(S[0], S[1], t, 1.2, 1.2, 3.3, mullions=1)
    # painted side wall panel (light, ghost-sign wall p.1/p.5) on north side
    N = main["N"]  # front->rear
    B.wall(N[0], N[1], 7.55, "trim", 3.9, off=0.045)
    for i in range(6):
        B.arch(N[0], N[1], 0.16+i*0.14, 1.0, 4.85, 7.15)
    for t in (0.35, 0.65):
        B.rect(N[0], N[1], t, 1.2, 1.2, 3.3, mullions=1)
    B.door(N[0], N[1], 0.88, w=1.05, h0=0.1, h1=2.9, transom=False)
    # chimneys / roof caps visible in photos
    for u, v in [(UF-3.5,-4.5),(UF-3.5,4.5),(UF-16,5.5)]:
        box(u, v, 0.8, 0.8, 8.3, 9.25, "wall"); box(u, v, 1.0, 1.0, 9.12, 9.28, "trim")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Sauser--Mercord Building", GERS, B,
        [0.42,0.24,0.20,1], [0.30,0.30,0.30,1], [0.14,0.17,0.20,1], EAVE, TOTAL,
        "Manual bespoke from S7+Photos pp.1,3,5,7 viewed. Two brick buildings 1901+1925, dentiled projecting cornice, corbeled brickwork, parapet piers, 8 arched upper windows 4+4 concrete sills, stone pilasters, two storefronts sign band, painted side wall, rear 1-story addition. Parapet 8.6m by proportion (Overture 5.68 rejected). Front width 15.3m fits footprint east edge; 41.8m depth allocation flagged. No generator, no photo textures.",
        texture="brick")
