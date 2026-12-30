#!/usr/bin/env python3
"""MANUAL bespoke: House at 301 Eighth Avenue South (86000066), Lewistown.
Read inventory Physical Description + Photos p.1 (SW front, 1983-84),
caption p.2. Cache-first, no NPS fetch.
1913, mixed period revival: detached 2-story, steep intersecting gable
roof in Greek-cross plan, full-width shed-roof enclosed porch under SW
gable, 2 brick corbelled chimneys on ridge either side of gable
intersection, narrow fascia on truss-shaped barge brackets, sculpted
rafter tails, bead-board sheathing, flared eaves, composition shingle
(wood shingle porch), narrow bevel siding, half-timber pattern panels
under gables, frieze/corner boards/watertable trim, rectangular bay on
NW wall, wood double-hung 1/1+6/1 flat casing, leaded/stained glass in
selected windows, concrete foundation embossed joints. Photo: upper
paired windows centre + single right, porch window bands flanking centre
door, half-timber panels, brackets at rake.
FOOTPRINT MISMATCH: Overture/OSM hexagon ~25.7x29.1m merged lot/block,
not the house; sculpted at evidence scale ~10.6m wide x 11m deep centred
on centroid, front axis from footprint long edge (-45deg, porch SW).
Heights: eave 5.3 (Overture ML 4.74 low), ridge 9.4 photo-ratio steep."""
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
 {'gersId':'54a095f8-2922-4bb5-82a2-3acbff6d790b','version':2,
  'outline':[[-109.428205,47.061613],[-109.428158,47.061645],[-109.428252,47.061709],[-109.428427,47.061592],[-109.428217,47.061446],[-109.428088,47.061532],[-109.428205,47.061613]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "86000066", "54a095f8-2922-4bb5-82a2-3acbff6d790b"
ANG = math.radians(-45)  # u along SW front (SE), v to NE (depth)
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
    def gable_roof(u0, u1, v0, v1, eave, ridge, axis):
        # axis 'v': ridge along v, gables at v0/v1 ; 'u': ridge along u
        ov = 0.55
        if axis == 'v':
            um = (u0+u1)/2
            # flared eave: shallow lower strip then steep main slope
            for sgn in (-1, 1):
                ue = um + sgn*((u1-u0)/2+ov)
                uf = um + sgn*((u1-u0)/2-0.35)
                B.roof_quad("roof", (T(ue, v0-ov), eave-0.18), (T(ue, v1+ov), eave-0.18),
                            (T(uf, v1+ov), eave+0.42), (T(uf, v0-ov), eave+0.42)) if sgn < 0 else \
                B.roof_quad("roof", (T(ue, v1+ov), eave-0.18), (T(ue, v0-ov), eave-0.18),
                            (T(uf, v0-ov), eave+0.42), (T(uf, v1+ov), eave+0.42))
                if sgn < 0:
                    B.roof_quad("roof", (T(uf, v0-ov), eave+0.42), (T(uf, v1+ov), eave+0.42),
                                (T(um, v1+ov), ridge), (T(um, v0-ov), ridge))
                else:
                    B.roof_quad("roof", (T(uf, v1+ov), eave+0.42), (T(uf, v0-ov), eave+0.42),
                                (T(um, v0-ov), ridge), (T(um, v1+ov), ridge))
            for v in (v0, v1):
                g.triangle("wall", P(T(u0, v), eave), P(T(u1, v), eave), P(T(um, v), ridge-0.12))
        else:
            vm = (v0+v1)/2
            B.roof_quad("roof", (T(u0-ov, v0-ov), eave), (T(u1+ov, v0-ov), eave),
                        (T(u1+ov, vm), ridge), (T(u0-ov, vm), ridge))
            B.roof_quad("roof", (T(u1+ov, v1+ov), eave), (T(u0-ov, v1+ov), eave),
                        (T(u0-ov, vm), ridge), (T(u1+ov, vm), ridge))
            for u in (u0, u1):
                g.triangle("wall", P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), ridge-0.12))
    def brackets(face_v, u0, u1, eave, ridge):
        # truss-shaped barge brackets along front rake (photo: 3 per slope)
        centre(0, 0); a, bb = S(u0, face_v, u1, face_v)
        for sgn in (-1, 1):
            for k in range(3):
                u = sgn*(1.1+k*1.55); h = ridge-0.55-k*1.18
                B.poly(a, bb, (u-u0)/(u1-u0), 0.16,
                       [(-.5, h-0.85), (.5, h-0.85), (.5, h), (-.5, h)], "trim", 0.44)
                B.poly(a, bb, (u-u0)/(u1-u0), 0.85,
                       [(-.5, h-0.85), (.5, h-0.85), (.5, h-0.68), (-.5, h-0.68)], "trim", 0.44)
    def half_timber(a, bb, t, w, h0, h1):
        B.poly(a, bb, t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "trim", 0.045)
        B.poly(a, bb, t, w-0.18, [(-.5, h0+0.09), (.5, h0+0.09), (.5, h1-0.09), (-.5, h1-0.09)], "wall", 0.065)

    U0, U1, V0, V1 = -5.3, 5.3, -5.5, 5.5
    EAVE, RIDGE = 5.0, 9.2
    walls(U0, U1, V0, V1, EAVE, "wall")
    centre(0, 0)
    for a, bb in [S(U0, V0, U1, V0), S(U1, V0, U1, V1), S(U1, V1, U0, V1), S(U0, V1, U0, V0)]:
        B.strip(a, bb, 0, 0.72, "roof", 0.08)       # concrete foundation
        B.strip(a, bb, 0.72, 0.92, "trim", 0.13)    # watertable wide trim
        B.strip(a, bb, EAVE-0.34, EAVE-0.06, "trim", 0.11)  # frieze board
    for u, v in [(U0, V0), (U1, V0), (U1, V1), (U0, V1)]:  # corner boards
        box("trim", u, v, EAVE/2, 0.24, EAVE, 0.24)
    # intersecting gables: main SW-NE (ridge v), cross NW-SE (ridge u)
    gable_roof(U0, U1, V0, V1, EAVE, RIDGE, 'v')
    gable_roof(U0, U1, -0.8, 2.6, EAVE, 8.15, 'u')
    # chimneys on main ridge either side of intersection (v=0.9)
    for v in (-2.6, 3.9):
        box("roof", 0, v, 9.35, 0.78, 2.5, 0.78)
        box("trim", 0, v, 10.42, 0.98, 0.34, 0.98)  # corbelled cap
        box("accent", 0, v, 10.66, 0.55, 0.16, 0.55)
    # ---- SW front gable (v=V0): paired centre + single right, panels ----
    centre(0, 0); a, bb = S(U0, V0, U1, V0)
    for du in (-0.58, 0.58):
        B.rect(a, bb, (du-U0)/10.6, 0.88, 5.55, 7.15, mullions=1)
    B.rect(a, bb, (3.15-U0)/10.6, 0.88, 5.55, 6.85, mullions=1)
    B.rect(a, bb, (-3.15-U0)/10.6, 0.88, 5.55, 6.85, mullions=1)  # behind tree in photo, inferred pair
    for u in (-4.15, -1.95, 1.95, 4.15):
        half_timber(a, bb, (u-U0)/10.6, 1.05, 5.45, 6.95)
    half_timber(a, bb, 0.5, 1.5, 7.55, 8.45)
    brackets(V0-0.45, U0, U1, EAVE, RIDGE)
    # ---- enclosed full-width porch, shed roof (wood shingle) ----
    walls(U0+0.15, U1-0.15, -7.75, V0, 2.85, "wall")
    centre(0, -6.6)
    for aa, bbb in [S(U0+0.15, -7.75, U1-0.15, -7.75)]:
        B.strip(aa, bbb, 0, 0.62, "roof", 0.08)
    B.roof_quad("roof", (T(U0-0.25, -8.15), 2.92), (T(U1+0.25, -8.15), 2.92),
                (T(U1+0.25, V0+0.25), 4.05), (T(U0-0.25, V0+0.25), 4.05))
    centre(0, -6.6); a, bb = S(U0+0.15, -7.75, U1-0.15, -7.75)
    B.door(a, bb, 0.5, w=1.05, h0=0.62, h1=2.72, transom=False)
    B.steps(a, bb, 0.5, w=1.7, top=0.62, n=3)
    for u in (-3.85, -2.65, -1.45, 1.45, 2.65, 3.85):  # porch window bands
        B.rect(a, bb, (u-U0-0.15)/10.3, 1.02, 1.15, 2.62, mullions=1)
    for sgn in (-1, 1):  # porch side windows
        centre(0, -6.6); a, bb = S(sgn*(5.15), -7.75, sgn*5.15, V0) if sgn > 0 else S(-5.15, V0, -5.15, -7.75)
        B.rect(a, bb, 0.5, 1.15, 1.15, 2.62, mullions=1)
    # ---- NW rectangular bay (u=U0 side) ----
    walls(-6.15, U0, -1.4, 1.6, 4.55, "wall")
    box("roof", -5.72, 0.1, 4.72, 1.15, 0.34, 3.35)
    centre(-5.7, 0.1); a, bb = S(-6.15, 1.6, -6.15, -1.4)
    for v in (-0.75, 0.85):
        B.rect(a, bb, (1.6-v)/3.0, 0.95, 1.35, 3.15, mullions=1)
        B.rect(a, bb, (1.6-v)/3.0, 0.8, 3.55, 4.35, mullions=1)
    # ---- side + rear windows, cross-gable panels/brackets ----
    for sgn, (aa, bbb) in [(1, S(U1, V0, U1, V1)), (-1, S(U0, V1, U0, V0))]:
        centre(0, 0); a, bb = aa, bbb
        for v in (-3.6, 0.9, 4.1):
            t = (v-V0)/11 if sgn > 0 else (V1-v)/11
            if not (sgn < 0 and abs(v-0.9) < 0.1):  # bay occupies NW centre
                B.rect(a, bb, t, 0.95, 1.35, 3.05, mullions=1)
            B.rect(a, bb, t, 0.9, 3.65, 5.0, mullions=1)
        # cross gable window + half-timber
        t = (0.9-V0)/11 if sgn > 0 else (V1-0.9)/11
        B.rect(a, bb, t, 0.85, 5.75, 7.05, mullions=1)
        half_timber(a, bb, t-0.14*sgn, 1.0, 5.6, 6.9)
        half_timber(a, bb, t+0.14*sgn, 1.0, 5.6, 6.9)
    centre(0, 0); a, bb = S(U1, V1, U0, V1)  # NE rear gable
    for u in (-3.1, 0, 3.1):
        B.rect(a, bb, (U1-u)/10.6, 0.95, 1.35, 3.05, mullions=1)
        B.rect(a, bb, (U1-u)/10.6, 0.9, 3.65, 5.0, mullions=1)
    for du in (-0.58, 0.58):
        B.rect(a, bb, (U1-du)/10.6, 0.85, 5.55, 7.0, mullions=1)
    B.door(a, bb, (U1-4.4)/10.6, w=0.95, h0=0.55, h1=2.65, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "House at 301 Eighth Avenue, South", GERS, B,
        [0.92, 0.89, 0.82, 1], [0.32, 0.30, 0.28, 1], [0.16, 0.20, 0.24, 1],
        5.0, 10.74,
        "Manual bespoke inventory+Photo p.1: steep Greek-cross intersecting gables, flared eaves, truss barge brackets, half-timber panels, enclosed full-width shed porch SW, NW bay, 2 corbelled chimneys. FOOTPRINT MISMATCH hexagon 25.7x29.1m merged; evidence scale 10.6x11m centred, eave5.0/ridge9.2 photo-ratio. No generator/photo textures.",
        texture="clapboard")
