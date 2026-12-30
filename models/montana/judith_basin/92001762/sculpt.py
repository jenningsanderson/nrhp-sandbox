#!/usr/bin/env python3
"""MANUAL bespoke: Wood Lawn Farm (92001762), Goodell residence 1889-90,
Queen Anne/Colonial Revival, Hobson. Read S7 pp.3-5 (pp.1-2 absent from
cached OCR text - gap flagged) + S8 architectural significance; viewed
Photos pp.1,3,5 (captions 2,4,6: house looking southwest / northwest /
east side). Evidence: 2-story wood-frame, cross gables with window centred
in gable, round-headed attic windows east+north, full attic in gable space,
chimneys angled to merge at ridges (3 brick stacks in photos), off-centre
main door, balustrade veranda wrapping east+south-east on turned posts
(hipped veranda roof), enclosed north porch, enclosed south porch (west
end, big windows in photo p.3), south-side rectangular bay (2nd-floor bay
room; original mansard/transardic bay roof replaced by open gable, turret
removed 1940s - NOT modeled), 1-over-1 sash, white clapboard.
FOOTPRINT FLAG: low-confidence provisional ML rectangle ~13.0x6.7m is the
main block only, simplified; veranda/porches/bay project beyond it.
Farm complex: barn/cattle shed/shop/hog+ice+chicken houses/garage are
contributing outbuildings, not modeled (matched building = residence).
Heights: manifest area-default eave 5.0/total 6.68 rejected - 2 full
stories + full attic gable in photos give eave 6.1, ridge 9.0.
Local: u east along south footprint edge, v north. Main block u -6.5..6.5,
v -3.35..3.35 (footprint). Cross gable ridge N-S at u=2.6.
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
 {'gersId':'71eac908-188b-40c2-b514-adacbe52f1a0','version':4,
  'outline':[[-109.9763185,46.9896882],[-109.9763092,46.9896275],[-109.9761394,46.9896396],[-109.9761487,46.9897003],[-109.9763185,46.9896882]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "92001762", "71eac908-188b-40c2-b514-adacbe52f1a0"
# south edge (-6.1,-4.0)->(6.8,-2.7): u axis; v = north normal
EU = (0.994, 0.100); EV = (-0.100, 0.994); ORIGIN = (0.35, -0.65)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 6.1, 9.0
U0, U1, V0, V1 = -6.5, 6.5, -3.35, 3.35

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"south": S(U0, V0, U1, V0), "east": S(U1, V0, U1, V1),
             "north": S(U1, V1, U0, V1), "west": S(U0, V1, U0, V0)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.05)          # foundation
        B.strip(seg[0], seg[1], EAVE-0.28, EAVE, "trim", 0.09)  # eave cornice
    # main roof: ridge E-W at v=0; cross roof ridge N-S at u=2.6 (gable N+S)
    ov = 0.35
    B.roof_quad("roof", (T(U0-ov, V0-ov), EAVE), (T(U1+ov, V0-ov), EAVE),
                (T(U1+ov, 0), RIDGE), (T(U0-ov, 0), RIDGE))
    B.roof_quad("roof", (T(U1+ov, V1+ov), EAVE), (T(U0-ov, V1+ov), EAVE),
                (T(U0-ov, 0), RIDGE), (T(U1+ov, 0), RIDGE))
    for u in (U0, U1):  # E/W gable triangles (clapboard)
        g.triangle("wall", P(T(u, V0), EAVE), P(T(u, V1), EAVE), P(T(u, 0), RIDGE))
    # cross gable: width u 0.4..4.8, ridge u=2.6, slightly lower
    CR = 8.7
    B.roof_quad("roof", (T(4.8+ov, V1+ov), EAVE), (T(4.8+ov, V0-ov), EAVE),
                (T(2.6, V0-ov), CR), (T(2.6, V1+ov), CR))
    B.roof_quad("roof", (T(0.4-ov, V0-ov), EAVE), (T(0.4-ov, V1+ov), EAVE),
                (T(2.6, V1+ov), CR), (T(2.6, V0-ov), CR))
    for v in (V0, V1):  # N/S cross-gable triangles
        g.triangle("wall", P(T(0.4, v), EAVE), P(T(4.8, v), EAVE), P(T(2.6, v), CR))
    # 3 brick chimneys merging at ridges (photos: W ridge, centre, N cross)
    yaw = math.atan2(-EU[1], EU[0])
    for u, v, h in [(-4.6, 0, RIDGE+0.55), (0.6, 0, RIDGE+0.55), (2.6, 2.2, CR+0.5)]:
        c = T(u, v)
        g.box("roof", [c[0], h-0.8, -c[1]], [0.75, 1.9, 0.75], yaw=yaw)
        g.box("trim", [c[0], h+0.12, -c[1]], [0.95, 0.16, 0.95], yaw=yaw)
    def at(u): return (u-U0)/(U1-U0)          # along south/north faces
    def atv(v): return (v-V0)/(V1-V0)         # along east/west faces
    s, e, n, w = faces["south"], faces["east"], faces["north"], faces["west"]
    # east gable: round-head attic window centred, 2 windows 2nd floor (p.5)
    B.arch(e[0], e[1], atv(0), 0.62, 7.0, 8.35)
    for v in (-1.5, 1.5):
        B.rect(e[0], e[1], atv(v), 0.95, 3.9, 5.7, mullions=0)
    # north cross gable round-head attic + window below (p.1 right gable)
    B.arch(n[0], n[1], 1-at(2.6), 0.62, 6.9, 8.1)
    B.rect(n[0], n[1], 1-at(2.6), 0.95, 3.9, 5.7, mullions=0)
    for u in (-4.8, -2.2, 5.4):              # north 2nd floor
        B.rect(n[0], n[1], 1-at(u), 0.95, 3.9, 5.7, mullions=0)
    for u in (-4.8, -1.0):                   # north 1st (west of enclosed porch)
        B.rect(n[0], n[1], 1-at(u), 0.95, 1.15, 3.0, mullions=0)
    # south 2nd floor + bay room projection (u 1.2..4.0, open-gable bay roof)
    for u in (-5.2, -3.0, -0.6, 5.5):
        B.rect(s[0], s[1], at(u), 0.95, 3.9, 5.7, mullions=0)
    bay = [S(1.2, V0-0.85, 4.0, V0-0.85), S(4.0, V0-0.85, 4.0, V0), S(1.2, V0, 1.2, V0-0.85)]
    B.wall(bay[0][0], bay[0][1], 5.95, "wall", 0.45, 0)
    B.wall(bay[1][0], bay[1][1], 5.95, "wall", 0.45, 0)
    B.wall(bay[2][0], bay[2][1], 5.95, "wall", 0.45, 0)
    for t in (0.28, 0.72):
        B.rect(bay[0][0], bay[0][1], t, 0.9, 3.9, 5.65, mullions=0)
        B.rect(bay[0][0], bay[0][1], t, 0.9, 1.15, 2.95, mullions=0)
    # bay open gable roof (replacement for mansard, per S8)
    B.roof_quad("roof", (T(4.25, V0-1.05), 5.95), (T(2.6, V0-1.05), 7.0),
                (T(2.6, V0+0.4), 7.0), (T(4.25, V0+0.4), 5.95))
    B.roof_quad("roof", (T(2.6, V0-1.05), 7.0), (T(0.95, V0-1.05), 5.95),
                (T(0.95, V0+0.4), 5.95), (T(2.6, V0+0.4), 7.0))
    g.triangle("wall", P(T(1.2, V0-0.85), 5.95), P(T(4.0, V0-0.85), 5.95),
               P(T(2.6, V0-0.85), 7.0))
    # west gable attic + windows
    B.arch(w[0], w[1], 1-atv(0), 0.6, 7.0, 8.3)
    for v in (-1.6, 1.6):
        B.rect(w[0], w[1], 1-atv(v), 0.95, 3.9, 5.7, mullions=0)
        B.rect(w[0], w[1], 1-atv(v), 0.95, 1.15, 3.0, mullions=0)
    # --- veranda wrapping east + south-east: hipped roof, turned posts,
    # balustrade (photos pp.3,5). Deck 0.45, roof eave 3.35.
    # south porch roof (trapezoid hip ends)
    B.roof_quad("roof", (T(-1.1, V0-2.05), 3.32), (T(6.9, V0-2.05), 3.32),
                (T(6.5, V0+0.1), 3.78), (T(-0.7, V0+0.1), 3.78))
    B.roof_quad("roof", (T(8.55, V0-2.05), 3.32), (T(8.55, 2.1), 3.32),
                (T(6.4, 1.8), 3.78), (T(6.4, V0+0.1), 3.78))
    # corner hip triangle joining the two runs
    g.triangle("roof", P(T(6.9, V0-2.05), 3.32), P(T(8.55, V0-2.05), 3.32),
               P(T(6.5, V0+0.1), 3.78))
    B.strip(*S(-1.1, V0-2.05, 6.9, V0-2.05), 3.05, 3.34, "trim", 0.0)
    B.strip(*S(8.55, V0-2.05, 8.55, 2.1), 3.05, 3.34, "trim", 0.0)
    # deck + balustrade + turned posts (south run, then east run)
    def porch_edge(a, b, nposts):
        B.wall(a, b, 0.45, "trim", 0, 0)                       # deck skirt
        B.strip(a, b, 1.18, 1.30, "trim", 0.03)                # top rail
        B.strip(a, b, 0.52, 0.62, "trim", 0.03)                # bottom rail
        nn, L = B.outward(a, b)
        for i in range(int(L/0.45)):                           # balusters
            B.rect(a, b, (i+0.5)/(L/0.45), 0.045, 0.62, 1.18, mat="trim",
                   trim=False, mullions=0)
        for i in range(nposts):
            t = i/(nposts-1) if nposts > 1 else 0.5
            x = a[0]+(b[0]-a[0])*t; y = a[1]+(b[1]-a[1])*t
            B.column(x, y, 0.45, 3.08, r=0.075)
            g.box("trim", [x, 2.92, -y], [0.34, 0.16, 0.34])   # post capital
    porch_edge(T(-0.9, V0-1.9), T(8.4, V0-1.9), 6)
    porch_edge(T(8.4, V0-1.9), T(8.4, 1.95), 4)
    # main door off-centre on south wall under veranda + windows
    B.door(s[0], s[1], at(-0.1), w=1.05, h0=0.45, h1=2.75, transom=True)
    B.rect(s[0], s[1], at(5.5), 0.95, 1.15, 2.95, mullions=0)
    B.rect(e[0], e[1], atv(0.4), 0.95, 1.15, 2.95, mullions=0)
    B.door(e[0], e[1], atv(-1.8), w=1.0, h0=0.45, h1=2.7, transom=False)
    # --- enclosed north porch (p.1 right): 1-story, shed/gable roof, u 1..6.3
    np_ = [S(6.3, V1+2.1, 1.0, V1+2.1), S(1.0, V1+2.1, 1.0, V1), S(6.3, V1, 6.3, V1+2.1)]
    for seg in np_:
        B.wall(seg[0], seg[1], 2.75, "wall", 0, 0)
    B.roof_quad("roof", (T(6.55, V1+2.35), 2.8), (T(0.75, V1+2.35), 2.8),
                (T(0.75, V1-0.1), 3.55), (T(6.55, V1-0.1), 3.55))
    for t in (0.25, 0.55, 0.85):
        B.rect(np_[0][0], np_[0][1], t, 1.15, 1.0, 2.35, mullions=1)
    B.door(np_[2][0], np_[2][1], 0.5, w=0.95, h0=0.1, h1=2.3, transom=False)
    # --- enclosed south porch, west end (p.3 left): u -6.5..-1.6
    sp = [S(-6.5, V0-2.0, -1.6, V0-2.0), S(-6.5, V0, -6.5, V0-2.0)]
    for seg in sp:
        B.wall(seg[0], seg[1], 2.8, "wall", 0, 0)
    B.roof_quad("roof", (T(-6.75, V0-2.25), 2.85), (T(-1.35, V0-2.25), 2.85),
                (T(-1.35, V0-0.05), 3.6), (T(-6.75, V0-0.05), 3.6))
    for t in (0.22, 0.52, 0.82):
        B.rect(sp[0][0], sp[0][1], t, 1.3, 0.95, 2.4, mullions=1)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Wood Lawn Farm", GERS, B,
        [0.93, 0.91, 0.86, 1], [0.30, 0.28, 0.27, 1], [0.16, 0.20, 0.24, 1],
        EAVE, RIDGE,
        "Manual bespoke from S7 pp.3-5+S8 and Photos pp.1,3,5 viewed. "
        "2-story white clapboard cross-gabled Queen Anne/Colonial Revival, "
        "round-head attic windows E+N, 3 brick ridge chimneys, balustrade "
        "veranda E+S, enclosed N and S porches, south bay with open gable "
        "(turret removed 1940s, not modeled). Eave 6.1/ridge 9.0 by photo "
        "proportion overriding area-default 5.0/6.68. ML footprint is main "
        "block only (low-confidence provisional); porches/bay project beyond. "
        "Contributing outbuildings not modeled. No generator/photo textures.",
        texture="clapboard")
