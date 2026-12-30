#!/usr/bin/env python3
"""MANUAL bespoke: St. Mark's Episcopal Church, Anaconda (78001682).
Read S7 + Photos p.1 (caption p.2, view looking southeast).
Evidence: buff rough-faced sandstone Romanesque Revival, Latin Cross plan,
square entrance bell tower on NW corner, altar in squared apsidal east end,
buttressed thick walls, tall narrow semicircular-head stained glass between
buttresses (4 south nave, 2 south transept, oriel north transept, 3 east
apse windows central taller, large 3-panel west gable window with small
circular windows above), steep wood-shingle gabled nave/transept roofs,
steep pyramidal shingled tower roof flanked by small squared corner turrets
with stone-slab pyramidal roofs, 2 semicircular belfry openings per tower
face, copper crosses on west gable + tower, paired vertical-plank entry
doors in semicircular arch with strap hinges, red-brick 1-story flat-roof
addition east of south transept, concrete apron/steps.
Footprint: ML polygon 23.8x16.8m rotated -9deg; in local u(E)/v(N) frame
u -12.6..10.0, v -8.2..6.1. West block narrower (nave+tower), east block
full width (transepts/apse/addition) - decomposition follows that.
Heights: Overture eave 5.49 kept; Overture total 10.74 rejected for tower:
photo tower (2 belfry openings, buttresses, pyramidal roof+cross) is ~3x
nave eave; tower top 16.8, cross 17.6 by photo proportion. Flagged.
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
 {'gersId':'bade76bc-bd94-47bf-8f1f-502bc3a14338','version':4,
  'outline':[[-112.954254,46.125112],[-112.954064,46.12509],[-112.954073,46.125049],[-112.953977,46.125038],[-112.953946,46.125166],[-112.954046,46.125177],[-112.954048,46.125168],[-112.954236,46.12519],[-112.954254,46.125112]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "78001682", "bade76bc-bd94-47bf-8f1f-502bc3a14338"
A = math.radians(-9)
EU = (math.cos(A), math.sin(A)); EV = (-math.sin(A), math.cos(A))
def T(u, v): return [u*EU[0]+v*EV[0], u*EU[1]+v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    def center(u0, u1, v0, v1): B.c = tuple(T((u0+u1)/2, (v0+v1)/2))
    def block(u0, u1, v0, v1, eave, ridge=None, axis="u", mat="wall", roof="roof"):
        center(u0, u1, v0, v1)
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], eave, mat, 0, 0)
            B.strip(seg[0], seg[1], 0, 0.45, "trim", 0.05)       # concrete apron/base
            B.strip(seg[0], seg[1], eave-0.28, eave, "trim", 0.07)  # eaves course
        if ridge is None:  # flat roof slab
            a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
            g.quad(roof, P(a, eave-0.05), P(bb, eave-0.05), P(c, eave-0.05), P(d, eave-0.05), u=3, v=3, normal=[0, 1, 0])
            return
        ov = 0.32
        if axis == "u":  # ridge along u, gables E/W
            vm = (v0+v1)/2
            B.roof_quad(roof, (T(u0-ov, v0-ov), eave), (T(u1+ov, v0-ov), eave), (T(u1+ov, vm), ridge), (T(u0-ov, vm), ridge))
            B.roof_quad(roof, (T(u1+ov, v1+ov), eave), (T(u0-ov, v1+ov), eave), (T(u0-ov, vm), ridge), (T(u1+ov, vm), ridge))
            for u in (u0, u1):
                g.triangle(mat, P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), ridge))
        else:  # ridge along v, gables N/S
            um = (u0+u1)/2
            B.roof_quad(roof, (T(u1+ov, v0-ov), eave), (T(u1+ov, v1+ov), eave), (T(um, v1+ov), ridge), (T(um, v0-ov), ridge))
            B.roof_quad(roof, (T(u0-ov, v1+ov), eave), (T(u0-ov, v0-ov), eave), (T(um, v0-ov), ridge), (T(um, v1+ov), ridge))
            for v in (v0, v1):
                g.triangle(mat, P(T(u0, v), eave), P(T(u1, v), eave), P(T(um, v), ridge))
    def pyramid(u0, u1, v0, v1, h0, h1, mat="roof"):
        apex = T((u0+u1)/2, (v0+v1)/2)
        corners = [T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)]
        for i in range(4):
            g.triangle(mat, P(corners[i], h0), P(corners[(i+1) % 4], h0), P(apex, h1))
    def cross(u, v, h, s=1.0):
        c = T(u, v); yaw = math.atan2(-EU[1], EU[0])
        g.box("accent", [c[0], h+0.45*s, -c[1]], [0.09*s, 0.95*s, 0.09*s], yaw=yaw)
        g.box("accent", [c[0], h+0.62*s, -c[1]], [0.55*s, 0.09*s, 0.09*s], yaw=yaw)
    def buttress(u, v, du, dv, h=4.6):
        # stepped buttress: two stacked local boxes via wall quads
        for (w, hh) in [(0.62, h), (0.45, h*0.62)]:
            u0, u1 = (u, u+du*w) if du else (u-w/2, u+w/2)
            v0, v1 = (v, v+dv*w) if dv else (v-w/2, v+w/2)
            center(u0, u1, v0, v1)
            for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
                B.wall(seg[0], seg[1], hh, "wall", 0, 0)
            a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
            g.quad("wall", P(a, hh), P(bb, hh), P(c, hh), P(d, hh), u=1, v=1, normal=[0, 1, 0])

    EAVE, RIDGE = 5.5, 9.6
    # nave (west block), transept block, apse
    block(-9.2, 4.2, -3.6, 3.6, EAVE, RIDGE, "u")
    block(4.2, 8.2, -7.2, 6.0, 5.2, 8.9, "v")          # transepts, lower than nave
    block(8.2, 10.0, -3.4, 3.4, 5.0, 8.2, "u")          # squared apse
    block(8.2, 10.0, -7.2, -3.4, 3.4, None, mat="wall") # red-brick flat addition SE
    # bell tower NW corner
    TU0, TU1, TV0, TV1, TEAVE = -12.6, -8.4, 1.4, 5.9, 12.6
    block(TU0, TU1, TV0, TV1, TEAVE, None)
    # tower cornice + pyramidal roof + corner turrets
    center(TU0, TU1, TV0, TV1)
    for seg in [S(TU0, TV0, TU1, TV0), S(TU1, TV0, TU1, TV1), S(TU1, TV1, TU0, TV1), S(TU0, TV1, TU0, TV0)]:
        B.strip(seg[0], seg[1], TEAVE-0.35, TEAVE, "trim", 0.16)
    pyramid(TU0-0.25, TU1+0.25, TV0-0.25, TV1+0.25, TEAVE, 16.8)
    for (cu, cv) in [(TU0+0.35, TV0+0.35), (TU1-0.35, TV0+0.35), (TU1-0.35, TV1-0.35), (TU0+0.35, TV1-0.35)]:
        block(cu-0.34, cu+0.34, cv-0.34, cv+0.34, TEAVE+0.75, None)
        pyramid(cu-0.46, cu+0.46, cv-0.46, cv+0.46, TEAVE+0.75, TEAVE+1.75, mat="wall")
    cross((TU0+TU1)/2, (TV0+TV1)/2, 16.8, 1.15)
    cross(-9.2, 0, RIDGE, 1.0)  # west gable cross
    # belfry openings: 2 semicircular per face (photo west face clear)
    center(TU0, TU1, TV0, TV1)
    for seg in [S(TU0, TV0, TU0, TV1), S(TU0, TV1, TU1, TV1), S(TU1, TV1, TU1, TV0), S(TU1, TV0, TU0, TV0)]:
        for t in (0.32, 0.68):
            B.arch(seg[0], seg[1], t, 0.95, 9.3, 11.9, mat="accent")
    # entry: paired plank doors in semicircular arch, west face of tower
    seg = S(TU0, TV0, TU0, TV1)
    B.arch(seg[0], seg[1], 0.5, 1.9, 0.35, 3.6, mat="accent")
    B.rect(seg[0], seg[1], 0.5, 0.08, 0.35, 3.2, mat="trim", trim=False, mullions=0)
    B.steps(seg[0], seg[1], 0.5, w=2.6, top=0.35, n=2)
    # tower buttresses (photo: sloped caps flanking entry + corners)
    buttress(TU0, TV0+0.5, -1, 0, 5.2); buttress(TU0, TV1-0.5, -1, 0, 5.2)
    buttress(TU0+0.5, TV1, 0, 1, 5.2); buttress(TU1-0.5, TV1, 0, 1, 5.2)
    # west gable large window: 3 panels + small circles above (S7)
    center(-9.2, 4.2, -3.6, 3.6)
    seg = S(-9.2, 3.6, -9.2, -3.6)
    B.arch(seg[0], seg[1], 0.5, 2.5, 1.6, 5.6, mat="accent")
    for t in (0.38, 0.5, 0.62):
        B.rect(seg[0], seg[1], t, 0.09, 1.6, 5.0, mat="trim", trim=False, mullions=0)
    for t in (0.4, 0.5, 0.6):
        B.disc(seg[0], seg[1], t, 0.42, 6.15, mat="accent", ring=True)
    # south nave: 4 tall semicircular windows between buttresses
    seg = S(-9.2, -3.6, 4.2, -3.6)
    for i, u in enumerate([-6.8, -3.6, -0.4, 2.8]):
        B.arch(seg[0], seg[1], (u+9.2)/13.4, 1.05, 1.5, 4.9, mat="accent")
    for u in [-8.6, -5.2, -2.0, 1.2, 3.9]:
        buttress(u, -3.6, 0, -1, 4.4)
    # north nave: 3 windows (inferred, S7 mentions north wall windows) + buttresses
    seg = S(4.2, 3.6, -9.2, 3.6)
    for u in [-5.5, -1.8, 1.9]:
        B.arch(seg[0], seg[1], (4.2-u)/13.4, 1.05, 1.5, 4.9, mat="accent")
    for u in [-7.4, -3.6, 0.0, 3.6]:
        buttress(u, 3.6, 0, 1, 4.4)
    # south transept: window south + west; north transept oriel north, none west
    center(4.2, 8.2, -7.2, 6.0)
    seg = S(4.2, -7.2, 8.2, -7.2); B.arch(seg[0], seg[1], 0.5, 1.2, 1.5, 4.8, mat="accent")
    seg = S(4.2, -3.6, 4.2, -7.2); B.arch(seg[0], seg[1], 0.5, 1.05, 1.5, 4.6, mat="accent")
    seg = S(8.2, 6.0, 4.2, 6.0)
    B.arch(seg[0], seg[1], 0.5, 1.7, 1.4, 4.9, mat="accent")  # oriel
    B.rect(seg[0], seg[1], 0.5, 1.9, 1.15, 1.4, mat="trim", trim=False, mullions=0)
    buttress(4.2, -7.2, 0, -1, 4.2); buttress(8.2, -7.2, 0, -1, 4.2)
    buttress(4.2, 6.0, 0, 1, 4.2); buttress(8.2, 6.0, 0, 1, 4.2)
    # apse east: 3 circular-head windows, central taller; side windows
    center(8.2, 10.0, -3.4, 3.4)
    seg = S(10.0, -3.4, 10.0, 3.4)
    B.arch(seg[0], seg[1], 0.5, 1.0, 1.6, 5.4, mat="accent")
    for t in (0.2, 0.8):
        B.arch(seg[0], seg[1], t, 0.85, 1.6, 4.6, mat="accent")
    seg = S(8.2, 3.4, 10.0, 3.4); B.arch(seg[0], seg[1], 0.5, 0.9, 1.6, 4.4, mat="accent")
    # brick addition door/window (inferred rear access, S7)
    center(8.2, 10.0, -7.2, -3.4)
    seg = S(10.0, -7.2, 10.0, -3.4)
    B.door(seg[0], seg[1], 0.5, w=1.0, h0=0.15, h1=2.3, transom=False)
    seg = S(8.2, -7.2, 10.0, -7.2); B.rect(seg[0], seg[1], 0.5, 1.0, 1.2, 2.6, mullions=1)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "St. Mark's Episcopal Church", GERS, B,
        [0.76, 0.66, 0.50, 1], [0.42, 0.38, 0.34, 1], [0.30, 0.36, 0.42, 1], 5.5, 17.9,
        "Manual bespoke from S7+Photos p.1 viewed. Buff rough-faced sandstone, Latin Cross, NW square bell tower with pyramidal shingle roof, corner turrets, paired belfry arches, copper crosses, buttresses, semicircular stained glass, west 3-panel window, brick flat addition SE. Eave 5.5m Overture-rooted; tower cross 17.9m by photo proportion (Overture total 10.74m rejected as ML under-read of tower, flagged). No generator, no photo textures.",
        texture="stone")
