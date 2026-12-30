#!/usr/bin/env python3
"""MANUAL bespoke: Scott--Forhan House (94000913), 1891-97 + 1923-27 second story.
Read S7 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8,10,12).
Evidence: Prairie Four-Square, wood frame, BRICK VENEER first floor, CLAPBOARD
second floor (pp.1,3,5,11 two-tone unmistakable), metal HIPPED roof wide eaves
with dark frieze band, small HIPPED DORMER front (east) elevation (p.3),
projecting entry remains (full-width porch gone) with flat/hipped entry roof
on square piers + curved concrete steps (p.3), 1-over-1 wood double-hung
windows, two brick chimneys (front ridge + rear, pp.5,11), modern rear deck
(pp.9,11), French doors rear. Front faces EAST to 4th Ave W (caption p.4).
Garage at rear lot (p.7, front-gabled shiplap, sliding doors) is the second
contributing resource - NOT modeled (matched building only).
FOOTPRINT: Overture polygon 17.5x8.1m; main block 14.3x8.1m with entry
projection east + deck west filling the envelope - rectangle is a simplification
of those projections, not a merged garage. Overture ML height 4.83 is below a
2-story eave; eave 6.1, hip ridge 8.2, total 8.6 chimney (manifest total 8.58
kept). Local u WNW->ESE (front u+), v SSW->NNE (north v+).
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
 {'gersId':'09b8a9a6-b50a-4a6d-a00f-064710c55b28','version':2,
  'outline':[[-114.318658,48.194184],[-114.318891,48.19416],[-114.318875,48.194088],[-114.318641,48.194111],[-114.318658,48.194184]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000913", "09b8a9a6-b50a-4a6d-a00f-064710c55b28"
EU = (0.989, 0.149)    # ESE toward front
EV = (-0.149, 0.989)   # NNE
YAW = math.atan2(-EU[1], EU[0])
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 6.1, 8.2
U0, U1, W = -7.0, 7.3, 4.05

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def lbox(mat, u0, u1, v0, v1, h0, h1):
        c = T((u0+u1)/2, (v0+v1)/2)
        g.box(mat, [c[0], (h0+h1)/2, -c[1]], [u1-u0, h1-h0, v1-v0], yaw=YAW)
    faces = {"front": S(U1, -W, U1, W), "rear": S(U0, W, U0, -W),
             "north": S(U1, W, U0, W), "south": S(U0, -W, U1, -W)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], 3.1, "wall", 0, 0)          # brick veneer 1st
        B.wall(seg[0], seg[1], EAVE, "trim", 3.1, 0)        # clapboard 2nd (cream)
        B.strip(seg[0], seg[1], 3.02, 3.22, "accent", 0.06)  # belt course
        B.strip(seg[0], seg[1], 5.72, EAVE, "accent", 0.07)  # dark frieze under eave
        # clapboard shadow lines on upper floor
        h = 3.45
        while h < 5.65:
            B.strip(seg[0], seg[1], h, h+0.035, "accent", 0.025)
            h += 0.56
    # hipped metal roof, wide overhang, ridge along u
    o = 0.5
    for sgn in (1, -1):
        B.roof_quad("roof", (T(U0-o, sgn*(W+o)), EAVE), (T(U1+o, sgn*(W+o)), EAVE),
                    (T(4.6, 0), RIDGE), (T(-4.3, 0), RIDGE))
    g.triangle("roof", P(T(U1+o, -W-o), EAVE), P(T(U1+o, W+o), EAVE), P(T(4.6, 0), RIDGE))
    g.triangle("roof", P(T(U0-o, W+o), EAVE), P(T(U0-o, -W-o), EAVE), P(T(-4.3, 0), RIDGE))
    # small hipped dormer, front (east) hip slope, centred (p.3)
    df = S(6.9, -1.2, 6.9, 1.2)
    B.wall(df[0], df[1], 7.7, "trim", 6.3, 0)
    for seg in [S(6.9, 1.2, 5.7, 1.2), S(5.7, -1.2, 6.9, -1.2)]:
        B.wall(seg[0], seg[1], 7.7, "trim", 6.3, 0)
    B.rect(df[0], df[1], 0.5, 1.65, 6.65, 7.5, mullions=1)
    B.roof_quad("roof", (T(7.2, -1.5), 7.7), (T(7.2, 1.5), 7.7),
                (T(6.15, 0), 8.3), (T(5.6, 0), 8.3))
    for sgn in (1, -1):
        g.triangle("roof", P(T(5.6, sgn*1.5), 7.7), P(T(7.2, sgn*1.5), 7.7), P(T(5.9, 0), 8.3))
    # projecting entry east: piers, hip/flat roof, door, steps (p.3)
    for v in (-1.05, 1.05):
        lbox("trim", 7.9, 8.25, v-0.17, v+0.17, 0.35, 3.15)
    lbox("accent", 7.25, 8.45, -1.45, 1.45, 3.15, 3.38)   # entry roof slab/frieze
    B.roof_quad("roof", (T(8.5, -1.5), 3.38), (T(8.5, 1.5), 3.38),
                (T(7.7, 0), 3.95), (T(7.15, 0), 3.95))
    for sgn in (1, -1):
        g.triangle("roof", P(T(7.15, sgn*1.5), 3.38), P(T(8.5, sgn*1.5), 3.38), P(T(7.45, 0), 3.95))
    lbox("trim", 7.3, 8.35, -1.3, 1.3, 0, 0.35)           # entry platform
    f = faces["front"]
    B.door(f[0], f[1], 0.5, w=1.05, h0=0.35, h1=2.6, transom=False)
    B.steps(f[0], f[1], 0.5, w=1.6, top=0.35, n=2)
    for t in (0.16, 0.84):  # ground front windows flanking entry
        B.rect(f[0], f[1], t, 0.95, 1.05, 2.75, mullions=0)
    for t in (0.16, 0.5, 0.84):  # upper front (centre smaller, p.3)
        B.rect(f[0], f[1], t, 0.95 if t != 0.5 else 1.2,
               4.0 if t != 0.5 else 4.55, 5.65 if t != 0.5 else 5.6, mullions=0)
    # north side (p.5): upper 4, ground 3 small
    n = faces["north"]
    for u in (5.2, 2.2, -0.8, -4.6):
        B.rect(n[0], n[1], (U1-u)/(U1-U0), 0.9, 4.0, 5.65, mullions=0)
    for u in (3.6, 0.2, -3.4):
        B.rect(n[0], n[1], (U1-u)/(U1-U0), 0.75, 1.25, 2.6, mullions=0)
    # south side (p.1): upper 3, ground 2
    s = faces["south"]
    for u in (4.6, 0.6, -3.8):
        B.rect(s[0], s[1], (u-U0)/(U1-U0), 0.9, 4.0, 5.65, mullions=0)
    for u in (2.8, -2.2):
        B.rect(s[0], s[1], (u-U0)/(U1-U0), 0.85, 1.1, 2.7, mullions=0)
    # rear west (p.11): upper 3, ground tall + 2 small, French door to deck
    r = faces["rear"]
    for t in (0.2, 0.5, 0.8):
        B.rect(r[0], r[1], t, 0.9, 4.0, 5.65, mullions=0)
    B.rect(r[0], r[1], 0.18, 0.8, 1.0, 2.75, mullions=0)
    for t in (0.68, 0.86):
        B.rect(r[0], r[1], t, 0.65, 1.45, 2.55, mullions=0)
    B.door(r[0], r[1], 0.45, w=1.3, h0=0.45, h1=2.6, double=True, transom=False)
    # rear deck west: platform + railing (pp.9,11)
    lbox("accent", -8.6, U0, -2.6, 2.6, 0.28, 0.45)
    for seg in [S(-8.6, 2.6, -8.6, -2.6), S(-8.6, 2.6, U0, 2.6), S(U0, -2.6, -8.6, -2.6)]:
        B.strip(seg[0], seg[1], 1.32, 1.42, "trim", 0.03)
        nn, L = B.outward(seg[0], seg[1])
        for i in range(int(L/0.85)+1):
            B.poly(seg[0], seg[1], i/max(1, int(L/0.85)), 0.07,
                   [(-.5, 0.45), (.5, 0.45), (.5, 1.35), (-.5, 1.35)], "trim", 0.03)
    # two brick chimneys: front ridge + rear north slope (pp.5,11)
    for u, v, h0 in [(4.7, 0, 7.4), (-3.6, 1.4, 7.0)]:
        lbox("wall", u-0.34, u+0.34, v-0.34, v+0.34, h0, 8.6)
        lbox("accent", u-0.43, u+0.43, v-0.43, v+0.43, 8.42, 8.6)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Scott--Forhan House", GERS, B,
        [0.42, 0.26, 0.20, 1], [0.38, 0.40, 0.38, 1], [0.16, 0.17, 0.18, 1],
        EAVE, 8.6,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. Brick-veneer 1st floor (brick texture), clapboard 2nd (cream + shadow lines), dark frieze, metal hipped roof ridge 8.2 eave 6.1 (ML 4.83 rejected, total 8.6 chimney), hipped front dormer, projecting entry piers/hip roof/steps, rear deck, 2 brick chimneys. Footprint 17.5x8.1 envelope = main 14.3 + entry east + deck west; contributing garage not modeled. No generator, no photo textures.",
        texture="brick")
