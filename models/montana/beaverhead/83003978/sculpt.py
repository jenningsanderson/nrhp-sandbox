#!/usr/bin/env python3
"""MANUAL bespoke: Hotel Metlen (83003978), Dillon. Read S7 + Photos
pp.1(SE facade)/3(SE+NE), captions p.2/4. Cache-first, no NPS fetch.
Second Empire: 2 stories + story under concave mansard, 5-bay street
facade symmetrical about central square tower projecting 1.5 stories
above cresting, sandstone/brick (painted white later, photo), rusticated
ashlar foundation, sandstone watertable, basement paired windows, centre
+ right semicircular-arch entries w/ 3-lite fan, left arch window, inner
bays paired tall windows w/ continuous lintel/lug sill, rope string
courses, 2nd-floor centre pair flanked by doors w/ iron balconies, end
large windows, segmental dripstone arches, bracketed cornice, 4 gabled
mansard dormers front, tinplate tower w/ paired window+broken pediment,
tower mansard w/ dormer each side, flagpole, HOTEL/METLEN roof signs +
entry canopies (later, panels only, no lettering), NE/Bannack side
irregular openings + corbelled string course, mansard dormers, chimney.
FOOTPRINT MISMATCH: Overture/OSM rectangle 18.2x10.1m (SE edge 10.1m)
cannot hold 5-bay front + long NE side in photos; sculpted at evidence
scale ~18m front x 30m depth, centred on centroid, front axis from
footprint SE edge (49.5deg). Heights photo-ratio (no Overture height):
cornice 8.6, mansard crest 11.2, tower cap 14.2, flagpole 16.6."""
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
 {'gersId':'ac1a2700-0c70-4d14-895a-52cfe14fa4d7','version':1,
  'outline':[[-112.6387478,45.217893],[-112.6389255,45.2179991],[-112.6390093,45.2179295],[-112.6388316,45.2178234],[-112.6387478,45.217893]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "83003978", "ac1a2700-0c70-4d14-895a-52cfe14fa4d7"
ANG = math.radians(49.5)  # u along SE front (NE), v to NW (depth)
def T(u, v): return [u*math.cos(ANG)-v*math.sin(ANG), u*math.sin(ANG)+v*math.cos(ANG)]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def centre(u, v): B.c = tuple(T(u, v))
    def walls(u0, u1, v0, v1, h, mat="wall", h0=0.0):
        centre((u0+u1)/2, (v0+v1)/2)
        for a, bb in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(a, bb, h, mat, h0, 0)
    def box(mat, u, v, hc, su, sh, sv):
        p = T(u, v); g.box(mat, [p[0], hc, -p[1]], [su, sh, sv], yaw=-ANG)
    def mansard(u0, u1, v0, v1, eave, top, inset, mat="roof"):
        # two-stage concave-ish frustum (gentle concave curve, S7)
        stages = [(eave, -0.25), ((eave+top)/2, inset*0.62), (top, inset)]
        for (h0, i0), (h1, i1) in zip(stages, stages[1:]):
            a = [(u0+i0, v0+i0), (u1-i0, v0+i0), (u1-i0, v1-i0), (u0+i0, v1-i0)]
            c = [(u0+i1, v0+i1), (u1-i1, v0+i1), (u1-i1, v1-i1), (u0+i1, v1-i1)]
            for k in range(4):
                B.roof_quad(mat, (T(*a[k]), h0), (T(*a[(k+1) % 4]), h0),
                            (T(*c[(k+1) % 4]), h1), (T(*c[k]), h1))
        box(mat, (u0+u1)/2, (v0+v1)/2, top-0.05, (u1-u0)-2*inset, 0.12, (v1-v0)-2*inset)
    def dormer(face, at, base=8.75):
        # face: 'S' front v=-15, 'E' u=9, 'W' u=-9 ; gabled dormer in mansard
        if face == 'S':
            box("wall", at, -14.55, base+0.85, 1.15, 1.7, 1.1)
            centre(0, 0); a, bb = S(at-0.58, -15.12, at+0.58, -15.12)
            B.rect(a, bb, 0.5, 0.72, base+0.25, base+1.45, mullions=1)
            B.roof_quad("roof", (T(at-0.75, -15.25), base+1.7), (T(at, -15.25), base+2.25),
                        (T(at, -13.9), base+2.25), (T(at-0.75, -13.9), base+1.7))
            B.roof_quad("roof", (T(at, -15.25), base+2.25), (T(at+0.75, -15.25), base+1.7),
                        (T(at+0.75, -13.9), base+1.7), (T(at, -13.9), base+2.25))
            g.triangle("wall", P(T(at-0.75, -15.25), base+1.7), P(T(at+0.75, -15.25), base+1.7),
                       P(T(at, -15.25), base+2.25))
        elif face == 'E':
            box("wall", 8.55, at, base+0.8, 1.1, 1.6, 1.1)
            centre(0, 0); a, bb = S(9.12, at-0.55, 9.12, at+0.55)
            B.rect(a, bb, 0.5, 0.68, base+0.25, base+1.35, mullions=1)
            B.roof_quad("roof", (T(9.25, at-0.72), base+1.6), (T(9.25, at), base+2.1),
                        (T(7.9, at), base+2.1), (T(7.9, at-0.72), base+1.6))
            B.roof_quad("roof", (T(9.25, at), base+2.1), (T(9.25, at+0.72), base+1.6),
                        (T(7.9, at+0.72), base+1.6), (T(7.9, at), base+2.1))
        else:
            box("wall", -8.55, at, base+0.8, 1.1, 1.6, 1.1)
            centre(0, 0); a, bb = S(-9.12, at+0.55, -9.12, at-0.55)
            B.rect(a, bb, 0.5, 0.68, base+0.25, base+1.35, mullions=1)
            B.roof_quad("roof", (T(-9.25, at+0.72), base+1.6), (T(-9.25, at), base+2.1),
                        (T(-7.9, at), base+2.1), (T(-7.9, at+0.72), base+1.6))
            B.roof_quad("roof", (T(-9.25, at), base+2.1), (T(-9.25, at-0.72), base+1.6),
                        (T(-7.9, at-0.72), base+1.6), (T(-7.9, at), base+2.1))

    U0, U1, V0, V1 = -9.0, 9.0, -15.0, 15.0
    CORN, CREST = 8.6, 11.2
    walls(U0, U1, V0, V1, CORN, "wall")
    # rusticated ashlar foundation + sandstone watertable
    centre(0, 0)
    for a, bb in [S(U0, V0, U1, V0), S(U1, V0, U1, V1), S(U1, V1, U0, V1), S(U0, V1, U0, V0)]:
        B.strip(a, bb, 0, 1.0, "roof", 0.09)
        B.strip(a, bb, 1.0, 1.18, "trim", 0.14)
        B.strip(a, bb, 4.55, 4.72, "trim", 0.10)   # rope string between floors
        B.strip(a, bb, 8.02, 8.18, "trim", 0.10)   # rope string under cornice
        B.strip(a, bb, 8.18, CORN, "trim", 0.24)   # bracketed cornice band
    mansard(U0, U1, V0, V1, CORN, CREST, 2.3)
    # ---- SE front (v=V0): 5 bays ----
    centre(0, 0); a, bb = S(U0, V0, U1, V0)
    bays = [-7.2, -3.6, 0.0, 3.6, 7.2]
    for u in bays:  # basement paired windows under each 1st-floor window
        for du in (-0.55, 0.55):
            B.rect(a, bb, (u+du-U0)/18, 0.62, 0.22, 0.92, mullions=0)
    # ground: left arch window, inner paired tall, centre+right arch entries
    B.arch(a, bb, (bays[0]-U0)/18, 2.1, 1.25, 4.35)
    for u in (bays[1], bays[3]):
        for du in (-0.62, 0.62):
            B.rect(a, bb, (u+du-U0)/18, 0.95, 1.55, 4.25, mullions=1)
        B.poly(a, bb, (u-U0)/18, 2.7, [(-.5, 4.28), (.5, 4.28), (.5, 4.52), (-.5, 4.52)], "trim", 0.10)
        B.poly(a, bb, (u-U0)/18, 2.7, [(-.5, 1.38), (.5, 1.38), (.5, 1.55), (-.5, 1.55)], "trim", 0.10)
    for u in (bays[4],):  # right arch entry (centre entry is on tower face below)
        B.arch(a, bb, (u-U0)/18, 2.1, 2.55, 4.35)
        B.door(a, bb, (u-U0)/18, w=1.85, h0=0.55, h1=2.55, double=True, transom=False)
        B.steps(a, bb, (u-U0)/18, w=2.3, top=0.55, n=3)
        box("accent", u, V0-0.85, 3.05, 2.9, 0.14, 1.7)  # flat canopy (later)
        B.poly(a, bb, (u-U0)/18, 2.2, [(-.5, 3.18), (.5, 3.18), (.5, 3.52), (-.5, 3.52)], "accent", 0.95)
    B.strip(a, bb, 4.38, 4.55, "trim", 0.12)  # string at arch spring point
    # second floor: end large, doors+balconies, centre pair (tower bay below)
    for u in (bays[0], bays[4]):
        B.arch(a, bb, (u-U0)/18, 1.25, 5.05, 7.65)
    for u in (bays[1], bays[3]):
        # door is inner of the pair in photo; window outer
        du_door = 0.62 if u < 0 else -0.62
        B.door(a, bb, (u+du_door-U0)/18, w=0.95, h0=4.85, h1=7.55, transom=True)
        B.arch(a, bb, (u-du_door-U0)/18, 0.95, 5.05, 7.65)
        # iron balcony: slab + railing bars
        box("accent", u+du_door, V0-0.5, 4.82, 1.7, 0.12, 1.0)
        for k in range(7):
            box("accent", u+du_door-0.75+k*0.25, V0-0.98, 5.35, 0.045, 0.95, 0.045)
        box("accent", u+du_door, V0-0.98, 5.85, 1.7, 0.06, 0.06)
    for u in (-6.4, -3.9, 3.9, 6.4):
        dormer('S', u)
    # HOTEL / METLEN roof sign panels (no lettering fabricated)
    for u in (-4.9, 4.9):
        box("accent", u, -14.05, 11.45, 6.2, 1.05, 0.18)
        for k in range(5):
            box("trim", u-2.4+k*1.2, -14.18, 11.45, 0.68, 0.72, 0.06)
    # ---- central tower: pavilion front, tinplate, mansard cap ----
    walls(-2.35, 2.35, -15.45, -10.6, 12.05, "wall", h0=0.0)
    centre(0, -13); a, bb = S(-2.35, -15.45, 2.35, -15.45)
    # centre bay openings live on the proud tower/pavilion face (p.1)
    B.arch(a, bb, 0.5, 2.1, 2.55, 4.35)
    B.door(a, bb, 0.5, w=1.85, h0=0.55, h1=2.55, double=True, transom=False)
    B.steps(a, bb, 0.5, w=2.3, top=0.55, n=3)
    box("accent", 0, -16.3, 3.05, 2.9, 0.14, 1.7)
    for du in (-0.62, 0.62):
        B.arch(a, bb, (du+2.35)/4.7, 0.95, 5.05, 7.65)
        B.rect(a, bb, (du+2.35)/4.7, 0.62, 0.22, 0.92, mullions=0)
    B.strip(a, bb, 1.0, 1.18, "trim", 0.14)
    B.strip(a, bb, 4.38, 4.55, "trim", 0.12)
    B.strip(a, bb, 8.18, 8.6, "trim", 0.20)
    B.strip(a, bb, 11.82, 12.05, "trim", 0.22)
    for du in (-0.62, 0.62):  # tower paired windows + broken pediment
        B.rect(a, bb, (du+2.35)/4.7, 0.92, 9.15, 11.25, mullions=1)
    g.triangle("trim", P(T(-1.35, -15.62), 11.32), P(T(0, -15.62), 11.72), P(T(-0.18, -15.62), 11.32))
    g.triangle("trim", P(T(0.18, -15.62), 11.32), P(T(0, -15.62), 11.72), P(T(1.35, -15.62), 11.32))
    mansard(-2.35, 2.35, -15.45, -10.6, 12.05, 14.2, 1.25)
    # tower dormers each side (front detailed, sides/rear simple)
    box("wall", 0, -15.05, 12.85, 1.15, 1.55, 1.0)
    centre(0, -13); a, bb = S(-0.58, -15.58, 0.58, -15.58)
    B.rect(a, bb, 0.5, 0.7, 12.35, 13.45, mullions=1)
    g.triangle("wall", P(T(-0.72, -15.62), 13.62), P(T(0.72, -15.62), 13.62), P(T(0, -15.62), 14.12))
    for sx in (-1, 1):
        box("wall", sx*2.05, -13.0, 12.8, 0.95, 1.45, 1.05)
        centre(0, -13); a, bb = S(sx*2.55, -13.52, sx*2.55, -12.48)
        B.rect(a, bb, 0.5, 0.62, 12.3, 13.3, mullions=1)
    p = T(0, -13.0); g.cylinder("accent", [p[0], 14.15, -p[1]], 0.035, 2.45, segments=6)
    box("accent", 0.42, -13.0, 16.28, 0.85, 0.48, 0.04)  # flag (photo)
    # ---- NE side (u=U1, Bannack): irregular openings, dormers, chimney ----
    centre(0, 0); a, bb = S(U1, V0, U1, V1)
    for v in (-11.5, -7.5, -3.5, 0.5, 4.5, 8.5, 12.0):
        B.arch(a, bb, (v-V0)/30, 1.05, 5.05, 7.6)
    for v in (-11.0, -7.0, -3.0):
        B.rect(a, bb, (v-V0)/30, 1.1, 1.55, 4.2, mullions=1)
    B.arch(a, bb, (2.0-V0)/30, 2.0, 1.3, 4.3)
    B.arch(a, bb, (6.2-V0)/30, 1.9, 0.6, 4.3)   # side arch entry (p.3)
    B.arch(a, bb, (10.2-V0)/30, 2.0, 1.3, 4.3)
    for v in (-10, -5, 0, 5, 10):
        dormer('E', v)
    box("wall", 5.8, -2.0, 11.9, 0.85, 2.2, 0.85)  # chimney through mansard (p.3)
    box("trim", 5.8, -2.0, 13.02, 1.02, 0.16, 1.02)
    # ---- SW side + NW rear: plainer grids (inference labeled) ----
    centre(0, 0); a, bb = S(U0, V1, U0, V0)
    for v in (-11, -6, -1, 4, 9, 13):
        B.arch(a, bb, (V1-v)/30, 1.0, 5.05, 7.6)
        B.rect(a, bb, (V1-v)/30, 1.05, 1.55, 4.2, mullions=1)
    for v in (-8, -2, 4, 10):
        dormer('W', v)
    centre(0, 0); a, bb = S(U1, V1, U0, V1)
    for u in (-6.5, -3.2, 0, 3.2, 6.5):
        B.arch(a, bb, (U1-u)/18, 1.05, 5.05, 7.6)
        B.rect(a, bb, (U1-u)/18, 1.1, 1.55, 4.2, mullions=1)
        B.rect(a, bb, (U1-u)/18, 0.8, 0.25, 0.92, mullions=0)
    box("wall", -4.5, 9.0, 11.8, 0.8, 2.0, 0.8)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Hotel Metlen", GERS, B,
        [0.93, 0.90, 0.84, 1], [0.30, 0.29, 0.28, 1], [0.14, 0.15, 0.17, 1],
        8.6, 16.6,
        "Manual bespoke S7+Photos pp.1,3: Second Empire 5-bay front, central tower+mansard cap+flagpole, 4 front dormers, balconies, arch entries, roof sign panels (no lettering). FOOTPRINT MISMATCH 18.2x10.1m vs evidence ~18x30m, centred; cornice8.6/mansard11.2/tower14.2 photo-ratio. No generator/photo textures.",
        texture="brick")
