#!/usr/bin/env python3
"""MANUAL bespoke: Roose--Eckelberry House (94000909), Kalispell, Craftsman.
Read S7 + Photos pp.1,3,5,7,9,11,13. S7 sparse: excellent Craftsman,
8-over-1 double-hung, narrow clapboard+shingle replaced asbestos shingles,
coursed native rock basement, rear molded-concrete-block garage (separate,
not in house footprint - not modeled). Photos carry form: 1.5-story, front
(west) gable with huge gabled dormer of 4 tall windows + knee brackets,
full-width engaged front porch square piers + stone steps/cheek walls,
wide bracketed eaves/exposed rafter tails, large gabled dormers both roof
slopes (4 windows), long side elevations with grouped/band windows, corner
bay window, rear deck porch, brick chimney. p.3 front, p.1 front+side,
p.5 opposite side, p.7 rear corner bay+deck, p.13 rear.
Footprint Overture 21.0x10.1m rectangle: long for a bungalow, taken as house
envelope incl. engaged porch + rear portion; garages excluded. Overture
8.32m kept as ridge; ML eave 5.69 reinterpreted - main eave 3.9m (1 story
+ dormered upper) by photo proportion. Local u=west(front)->east, v=S->N.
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
 {'gersId':'f4a69179-0577-4b9e-8b34-ae08ac968894','version':2,
  'outline':[[-114.318115,48.196115],[-114.317838,48.196152],[-114.317865,48.196242],[-114.318143,48.196205],[-114.318115,48.196115]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000909", "f4a69179-0577-4b9e-8b34-ae08ac968894"
EAVE, TOTAL = 3.9, 8.32

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def norm(p, q):
        dx, dy = q[0]-p[0], q[1]-p[1]; L = math.hypot(dx, dy); return (dx/L, dy/L)
    EU = norm(pts[0], pts[1]); EV = norm(pts[0], pts[3])
    def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
    def F(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    YAW = math.atan2(-EU[1], EU[0])
    def box(u, v, w, d, h0, h1, mat="wall"):
        c = T(u, v); g.box(mat, [c[0], (h0+h1)/2, -c[1]], [w, h1-h0, d], yaw=YAW)
    def walls(u0, v0, u1, v1, h, h0=0.0, mat="wall"):
        for s in [F(u0,v0,u1,v0), F(u1,v0,u1,v1), F(u1,v1,u0,v1), F(u0,v1,u0,v0)]:
            B.wall(s[0], s[1], h, mat, h0)
        return {"S":F(u0,v0,u1,v0), "E":F(u1,v0,u1,v1), "N":F(u1,v1,u0,v1), "W":F(u0,v1,u0,v0)}
    def gable_u(u0, u1, v0, v1, eave, top, over=0.55, gmat="wall"):
        vm = (v0+v1)/2
        B.roof_quad("roof", (T(u0-over,v0-over),eave), (T(u1+over,v0-over),eave), (T(u1+over,vm),top), (T(u0-over,vm),top))
        B.roof_quad("roof", (T(u1+over,v1+over),eave), (T(u0-over,v1+over),eave), (T(u0-over,vm),top), (T(u1+over,vm),top))
        for u in (u0, u1):
            g.triangle(gmat, P(T(u,v0),eave), P(T(u,v1),eave), P(T(u,vm),top))
    def dormer(uc, side, w=4.6):
        """Large gabled dormer on S(-1)/N(+1) slope: face at v=side*4.55."""
        vf = side*4.55; vb = side*1.2
        f = walls(uc-w/2, min(vf,vb), uc+w/2, max(vf,vb), 6.55, h0=3.55)
        # dormer gable roof, ridge along v
        um = uc
        B.roof_quad("roof",(T(uc+w/2+0.35,vf+side*0.4),6.55),(T(uc+w/2+0.35,vb),6.9),(T(um,vb),7.75),(T(um,vf+side*0.4),7.45))
        B.roof_quad("roof",(T(uc-w/2-0.35,vb),6.9),(T(uc-w/2-0.35,vf+side*0.4),6.55),(T(um,vf+side*0.4),7.45),(T(um,vb),7.75))
        g.triangle("wall", P(T(uc-w/2,vf),6.55), P(T(uc+w/2,vf),6.55), P(T(um,vf),7.45))
        face = f["S"] if side < 0 else f["N"]
        for i in range(4):
            B.rect(face[0], face[1], (i+0.5)/4, 0.78, 4.35, 6.35, mullions=0)
        # knee brackets under dormer eave corners
        for du in (-w/2+0.25, w/2-0.25):
            box(uc+du, vf+side*0.18, 0.16, 0.5, 5.95, 6.5, "trim")
    # main long 1.5-story block; front porch engaged at west end
    main = walls(-8.3, -4.85, 10.35, 4.85, EAVE)
    for s in main.values():
        B.strip(s[0], s[1], 0, 0.85, "trim", 0.06)       # coursed rock basement
        B.strip(s[0], s[1], 3.55, 3.9, "wall", 0.10)     # frieze under wide eave
    gable_u(-8.3, 10.35, -4.85, 4.85, EAVE, TOTAL, over=0.65)
    # exposed rafter tails under both long eaves + gable eaves
    for side in (-1, 1):
        for i in range(26):
            box(-8.0+i*0.72, side*5.28, 0.13, 0.75, 3.68, 3.86, "trim")
    for i in range(11):
        box(-8.85, -4.4+i*0.88, 0.75, 0.13, 3.68, 3.86, "trim")
        box(10.9, -4.4+i*0.88, 0.75, 0.13, 3.68, 3.86, "trim")
    # huge front dormer/gable over porch: 4 tall windows, brackets (p.3)
    fd = walls(-10.15, -3.1, -7.6, 3.1, 6.7, h0=3.5)
    B.roof_quad("roof",(T(-10.6,-3.55),6.7),(T(-7.4,-3.55),7.15),(T(-7.4,0),8.32),(T(-10.6,0),7.95))
    B.roof_quad("roof",(T(-7.4,3.55),7.15),(T(-10.6,3.55),6.7),(T(-10.6,0),7.95),(T(-7.4,0),8.32))
    g.triangle("wall", P(T(-10.15,-3.1),6.7), P(T(-10.15,3.1),6.7), P(T(-10.15,0),7.95))
    Wf = fd["W"]  # north->south
    for i in range(4):
        B.rect(Wf[0], Wf[1], (i+0.5)/4, 0.92, 4.6, 6.45, mullions=1)
    for v in (-2.85, 2.85):
        box(-10.35, v, 0.55, 0.18, 5.9, 6.65, "trim")    # knee brackets
        box(-10.35, v, 0.55, 0.18, 6.55, 6.72, "trim")
    # side dormers both slopes (p.5 N, p.1/p.7 S), offset along length
    dormer(-1.5, 1); dormer(3.2, -1)
    # engaged front porch west: square piers, solid rail, stone steps
    box(-9.35, 0, 2.2, 9.7, 0.0, 0.85, "trim")           # porch deck/base
    for v in (-4.55, -1.55, 1.55, 4.55):
        box(-10.25, v, 0.52, 0.52, 0.85, 3.55, "wall")
        box(-10.25, v, 0.66, 0.66, 3.35, 3.58, "trim")
    for v0, v1 in [(-4.55,-1.55), (1.55,4.55)]:          # solid porch rails
        s = F(-10.25, v0, -10.25, v1); B.wall(s[0], s[1], 1.75, "wall", 0.85)
        B.strip(s[0], s[1], 1.68, 1.82, "trim", 0.07)
    # porch roof: continuation slope from dormer base to front eave
    B.roof_quad("roof",(T(-10.75,-5.35),3.72),(T(-10.75,5.35),3.72),(T(-8.1,5.35),4.35),(T(-8.1,-5.35),4.35))
    W = main["W"]
    B.door(W[0], W[1], 0.50, w=1.15, h0=0.85, h1=3.15, transom=True)
    B.rect(W[0], W[1], 0.21, 1.7, 1.25, 3.05, mullions=2)   # bay/grouped window behind porch
    B.rect(W[0], W[1], 0.79, 1.25, 1.25, 3.05, mullions=1)
    st = F(-10.45, -1.1, -10.45, 1.1)
    B.steps(st[0], st[1], 0.5, w=2.1, top=0.85, n=5)
    for v in (-1.35, 1.35): box(-10.85, v, 1.5, 0.45, 0.0, 1.05, "trim")  # stone cheek walls
    # south side: grouped windows, door, small rear windows (p.1)
    S = main["S"]
    for t, w, m in [(0.16,2.2,3),(0.38,1.5,2),(0.58,1.1,1),(0.76,1.5,2),(0.92,0.9,0)]:
        B.rect(S[0], S[1], t, w, 1.25, 3.05, mullions=m)
    B.door(S[0], S[1], 0.48, w=1.0, h0=0.85, h1=3.0, transom=False)
    # north side: band windows + large window (p.5)
    N = main["N"]  # east->west
    for t, w, m in [(0.14,1.9,3),(0.34,1.1,1),(0.52,2.4,3),(0.74,1.5,2),(0.90,1.9,3)]:
        B.rect(N[0], N[1], t, w, 1.25, 3.05, mullions=m)
    # rear (east) gable end: upper grouped windows, ground windows, deck porch S
    E = main["E"]
    for t in (0.36, 0.5, 0.64): B.rect(E[0], E[1], t, 0.8, 4.5, 6.4, mullions=0)
    for t in (0.28, 0.72): B.rect(E[0], E[1], t, 1.15, 1.25, 3.05, mullions=1)
    B.door(E[0], E[1], 0.5, w=1.0, h0=0.85, h1=3.0, transom=False)
    # corner bay window SE (p.7): angled facets at south-east
    bay = [T(8.1,-4.85), T(8.55,-5.6), T(10.0,-5.6), T(10.35,-4.85)]
    for i in range(3):
        B.wall(bay[i], bay[i+1], 3.35, "wall", 0.85)
        B.rect(bay[i], bay[i+1], 0.5, 0.85, 1.25, 3.1, mullions=0)
    B.roof_quad("roof",(bay[0],3.42),(bay[3],3.42),(T(10.2,-4.7),3.85),(T(8.25,-4.7),3.85))
    # rear deck porch along east/south-east with rail + steps (p.7/p.13)
    box(10.75, -2.6, 0.9, 4.6, 0.0, 0.8, "trim")
    for v in (-4.7, -2.6, -0.5): box(11.12, v, 0.14, 0.14, 0.8, 1.85, "trim")
    s = F(11.12, -4.8, 11.12, -0.4); B.strip(s[0], s[1], 1.72, 1.86, "trim", 0.03)
    B.strip(s[0], s[1], 1.25, 1.36, "trim", 0.03)
    # brick chimney through ridge (photos)
    box(1.2, 0.55, 0.85, 0.85, 6.8, 8.85, "accent")
    box(1.2, 0.55, 1.05, 1.05, 8.72, 8.9, "trim")
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Roose--Eckelberry House", GERS, B,
        [0.82,0.78,0.68,1], [0.38,0.36,0.34,1], [0.20,0.18,0.16,1], EAVE, TOTAL,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9,11,13 viewed. Craftsman 1.5-story: huge front dormer 4 windows+brackets, engaged porch square piers+stone steps, wide eaves rafter tails, large side dormers, grouped windows, corner bay, rear deck, rock basement. Ridge 8.32m Overture kept, eave 3.9m reinterpreted. 21m footprint envelope flagged; rear garages separate not modeled. No generator, no photo textures.",
        texture="clapboard")
