#!/usr/bin/env python3
"""MANUAL bespoke: Stevensville Grade School--United Methodist Church (91000764).
1885 school, 1906 north wing, 1928 Classical Revival church remodel.
Read Section 7 + Photos pp.1,3,5 (captions 2,4,6) viewed.
Evidence: two-story cross-shaped building, west (front) elevation altered
1928: two-story fully-pedimented portico projected from original gable,
tall Tuscan columns freestanding+engaged, full entablature, pediment with
central circular window, octagonal cupola/bell tower at ridgeline on square
base surrounded by balustrade, weathervane atop finial, central entrance
paired panelled doors + large rectangular stained-glass transom, concrete
stairs supporting columns, front ells enclosed two full stories. West:
paired double-hung above entrance, singles flanking above/below, tall first
floor windows. South: paired centred each floor flanked by singles. North
wing: 4-over-4 in original tall openings, paired windows centred in north
gable, fire door + wood stairs. East: windows beside gable end + rear
additions, one-story rear addition (hip roof, photo p.3), chimney. Walls
wood shingle (dark in photos), white trim, low-pitched roof, paired brackets.
FOOTPRINT FLAG (MAJOR): Overture polygon 46x35m merges the church (west,
local v 0..21.7) with a large later hall to the east (v 21.7..42.8). Only
the church is modeled, rooted on the detailed west-cluster outline
(portico v0..1.58 u-4.66..4.67, ells, north wing u10.2..20.9 v6.2..14.1,
south wing, rear addition to v21.66); east hall left empty, flagged.
Heights: eave6.9 (two tall stories + portico columns, photo), pediment9.6,
cupola dome13.3, weathervane14.1; manifest ML eave5.66/total13.0 noted.
Local: u north along west front, v east (depth); origin at portico centre
plan (-23.4,-1.3) in footprint-centroid coords.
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
 {'gersId':'3bcc381b-ee91-4fba-bb78-b82fd64ab1d3','version':2,
  'outline':[[-114.0899453,46.5100996],[-114.090047,46.5101132],[-114.0900688,46.5100356],[-114.0901279,46.5100435],[-114.0901416,46.509995],[-114.0901621,46.5099977],[-114.0901855,46.5099149],[-114.0901653,46.5099122],[-114.090171,46.5098919],[-114.0901053,46.5098831],[-114.0901086,46.5098715],[-114.0900276,46.5098606],[-114.090024,46.5098733],[-114.0899852,46.5098681],[-114.0899789,46.5098906],[-114.0899463,46.5098862],[-114.0899413,46.509904],[-114.0899019,46.5098987],[-114.0899206,46.5098323],[-114.0896952,46.5098021],[-114.089677,46.5098666],[-114.0896313,46.5098605],[-114.0895835,46.5100298],[-114.0896299,46.510036],[-114.0896192,46.510074],[-114.0899405,46.5101169],[-114.0899453,46.5100996]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "91000764", "3bcc381b-ee91-4fba-bb78-b82fd64ab1d3"
EU = (0.193, 0.981); EV = (0.981, -0.193); ORIGIN = (-23.4, -1.3)
def T(u, v): return [ORIGIN[0] + u*EU[0] + v*EV[0], ORIGIN[1] + u*EU[1] + v*EV[1]]
def seg(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 6.9, 9.6

def build():
    pts, b = footprint(GERS)
    main = Builder(pts); G = main.g
    def blk(u0, u1, v0, v1):
        B = Builder([T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)]); B.g = G
        faces = {"v0": seg(u0, v0, u1, v0), "v1": seg(u1, v1, u0, v1),
                 "u0": seg(u0, v1, u0, v0), "u1": seg(u1, v0, u1, v1)}
        return B, faces
    def box(u0, u1, v0, v1, h0, h1, mat="wall"):
        B, f = blk(u0, u1, v0, v1)
        for s in f.values(): B.wall(s[0], s[1], h1, mat, h0, 0)
        a, bb, c, d = T(u0, v0), T(u1, v0), T(u1, v1), T(u0, v1)
        G.quad(mat, P(a, h1), P(bb, h1), P(c, h1), P(d, h1), u=2, v=2, normal=[0, 1, 0])
        return B, f
    def walls(B, f, h, skip=()):
        for name, s in f.items():
            if name in skip: continue
            B.wall(s[0], s[1], h, "wall", 0, 0)
            B.strip(s[0], s[1], 0, 0.5, "trim", 0.06)            # concrete foundation
            B.strip(s[0], s[1], h-0.42, h, "trim", 0.13)         # cornice/brackets band
    def gable_v(u0, u1, v0, v1, eave, ridge, umid=None):
        # ridge along v (E-W), slopes to u0/u1, gable triangles at v ends
        um = umid if umid is not None else (u0 + u1) / 2
        G.quad("roof", P(T(u0, v0), eave), P(T(u0, v1), eave), P(T(um, v1), ridge), P(T(um, v0), ridge), u=5, v=3)
        G.quad("roof", P(T(u1, v1), eave), P(T(u1, v0), eave), P(T(um, v0), ridge), P(T(um, v1), ridge), u=5, v=3)
        for v in (v0, v1):
            G.triangle("wall", P(T(u0, v), eave), P(T(u1, v), eave), P(T(um, v), ridge))
    def gable_u(u0, u1, v0, v1, eave, ridge):
        vm = (v0 + v1) / 2
        G.quad("roof", P(T(u0, v0), eave), P(T(u1, v0), eave), P(T(u1, vm), ridge), P(T(u0, vm), ridge), u=5, v=3)
        G.quad("roof", P(T(u1, v1), eave), P(T(u0, v1), eave), P(T(u0, vm), ridge), P(T(u1, vm), ridge), u=5, v=3)
        for u in (u0, u1):
            G.triangle("wall", P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, vm), ridge))
    def hip(u0, u1, v0, v1, eave, top, inset):
        # ridge along longer axis
        if (u1-u0) >= (v1-v0):
            vm = (v0+v1)/2
            G.quad("roof", P(T(u0, v0), eave), P(T(u1, v0), eave), P(T(u1-inset, vm), top), P(T(u0+inset, vm), top), u=4, v=2)
            G.quad("roof", P(T(u1, v1), eave), P(T(u0, v1), eave), P(T(u0+inset, vm), top), P(T(u1-inset, vm), top), u=4, v=2)
            G.triangle("roof", P(T(u1, v0), eave), P(T(u1, v1), eave), P(T(u1-inset, vm), top))
            G.triangle("roof", P(T(u0, v1), eave), P(T(u0, v0), eave), P(T(u0+inset, vm), top))
        else:
            um = (u0+u1)/2
            G.quad("roof", P(T(u0, v1), eave), P(T(u0, v0), eave), P(T(um, v0+inset), top), P(T(um, v1-inset), top), u=4, v=2)
            G.quad("roof", P(T(u1, v0), eave), P(T(u1, v1), eave), P(T(um, v1-inset), top), P(T(um, v0+inset), top), u=4, v=2)
            G.triangle("roof", P(T(u0, v0), eave), P(T(u1, v0), eave), P(T(um, v0+inset), top))
            G.triangle("roof", P(T(u1, v1), eave), P(T(u0, v1), eave), P(T(um, v1-inset), top))
    # --- central block u -7..7, v 1.6..13.5, gable ridge E-W at u=0
    Bc, fc = blk(-7, 7, 1.6, 13.5); walls(Bc, fc, EAVE)
    gable_v(-7.45, 7.45, 1.35, 13.8, EAVE, RIDGE, umid=0)
    # --- north front ell u 7..10.2, v 1.6..6.2 (enclosed, two stories)
    Bn1, fn1 = blk(7, 10.2, 1.6, 6.2); walls(Bn1, fn1, EAVE-0.25, skip=("u0",))
    hip(6.8, 10.55, 1.35, 6.55, EAVE-0.25, 8.55, 1.6)
    # --- south front ell u -6.94..-4.65 is inside central width; south wing
    #     u -8.2..-4.2, v 6.7..16.1, gable ridge E-W at u=-6.2
    Bs, fs = blk(-8.2, -4.2, 6.7, 16.1); walls(Bs, fs, EAVE-0.25, skip=("u1",))
    gable_v(-8.55, -3.85, 6.45, 16.4, EAVE-0.25, 8.95, umid=-6.2)
    # --- north wing (1906) u 10.2..20.9, v 6.2..14.1, gable ridge N-S
    Bn, fn = blk(10.2, 20.9, 6.2, 14.1); walls(Bn, fn, EAVE-0.25, skip=("u0",))
    gable_u(9.95, 21.25, 5.85, 14.45, EAVE-0.25, 9.15)
    # --- one-story rear addition u -6.8..-2.2, v 13.5..18.6 + tail to v21.66
    Br, fr = blk(-6.8, -2.2, 13.5, 18.6); walls(Br, fr, 3.25, skip=("v0",))
    hip(-7.05, -1.95, 13.3, 18.9, 3.25, 4.55, 1.8)
    box(-4.24, -2.22, 18.6, 21.66, 0, 3.0, "wall")
    hip(-4.45, -2.0, 18.5, 21.85, 3.0, 3.9, 0.9)
    # --- portico: 4 Tuscan columns at v=0.35, entablature, pediment
    for u in (-4.2, -1.4, 1.4, 4.2):
        p = T(u, 0.35); Bc.column(p[0], p[1], 0.55, 6.55, r=0.30)
        box(u-0.42, u+0.42, -0.05, 0.75, 0, 0.55, "trim")  # column pedestals/stairs base
    box(-4.85, 4.85, 0.0, 1.75, 6.55, 7.35, "trim")        # full entablature
    # pediment: front triangle + sloping roof planes to central gable
    G.triangle("wall", P(T(-4.85, 0.05), 7.35), P(T(4.85, 0.05), 7.35), P(T(0, 0.05), RIDGE))
    G.quad("roof", P(T(-4.85, 0.0), 7.35), P(T(0, 0.0), RIDGE), P(T(0, 1.8), RIDGE), P(T(-4.85, 1.8), 7.35), u=3, v=1)
    G.quad("roof", P(T(0, 0.0), RIDGE), P(T(4.85, 0.0), 7.35), P(T(4.85, 1.8), 7.35), P(T(0, 1.8), RIDGE), u=3, v=1)
    # pediment trim raking cornice (thin boxes approximated by strips on front seg)
    pf = seg(-4.85, 0.0, 4.85, 0.0)
    Bc.disc(pf[0], pf[1], 0.5, 1.05, 8.35, "accent", ring=True)  # circular window
    # central entrance: paired doors + stained-glass transom, concrete stairs
    w = fc["v0"]  # u -7..7 at v1.6
    def at(u): return (u + 7) / 14
    Bc.door(w[0], w[1], at(0), w=1.9, h0=0.55, h1=3.15, double=True, transom=False)
    Bc.rect(w[0], w[1], at(0), 1.9, 3.3, 4.25, mullions=2)      # stained-glass transom
    Bc.steps(w[0], w[1], at(0), w=3.4, top=0.55, n=3)
    # west fenestration (text): paired above entrance, singles flanking
    for u in (-0.85, 0.85):
        Bc.rect(w[0], w[1], at(u), 1.0, 4.85, 6.35, mullions=0)
    for u in (-3.4, 3.4):
        Bc.rect(w[0], w[1], at(u), 1.05, 4.7, 6.35, mullions=0)
        Bc.rect(w[0], w[1], at(u), 1.05, 1.35, 3.55, mullions=0)  # tall first floor
    # ell windows west: south ell u=-5.8 (on central face), north ell face
    Bc.rect(w[0], w[1], at(-5.8), 1.05, 4.7, 6.35, mullions=0)
    Bc.rect(w[0], w[1], at(-5.8), 1.05, 1.35, 3.55, mullions=0)
    ne = fn1["v0"]
    Bn1.rect(ne[0], ne[1], 0.5, 1.05, 4.6, 6.2, mullions=0)
    Bn1.rect(ne[0], ne[1], 0.5, 1.05, 1.35, 3.55, mullions=0)
    # north wing west face (v6.2): tall 4-over-4 windows
    nw = fn["v0"]
    for i, u in enumerate((12.6, 15.5, 18.4)):
        Bn.rect(nw[0], nw[1], (u-10.2)/10.7, 1.1, 4.45, 6.25, mullions=1)
        Bn.rect(nw[0], nw[1], (u-10.2)/10.7, 1.1, 1.3, 3.6, mullions=1)
    # north gable face (u20.9): paired in gable, two 2nd-story, fire door
    ng = fn["u1"]  # v6.2..14.1
    for t in (0.42, 0.58):
        Bn.rect(ng[0], ng[1], t, 0.95, 7.15, 8.35, mullions=0)
    for t in (0.28, 0.62):
        Bn.rect(ng[0], ng[1], t, 1.05, 4.45, 6.25, mullions=1)
        Bn.rect(ng[0], ng[1], t, 1.05, 1.3, 3.6, mullions=1)
    Bn.door(ng[0], ng[1], 0.86, w=1.0, h0=0.9, h1=3.1, double=False, transom=False)
    Bn.steps(ng[0], ng[1], 0.86, w=1.6, top=0.9, n=4)  # wood stairs (approx)
    # north wing east face (v14.1): paired upper + singles (photo p.3)
    ef = fn["v1"]  # u20.9 -> u10.2
    for u in (12.6, 15.5, 18.4):
        Bn.rect(ef[0], ef[1], (20.9-u)/10.7, 1.1, 4.45, 6.25, mullions=1)
        Bn.rect(ef[0], ef[1], (20.9-u)/10.7, 1.1, 1.3, 3.6, mullions=1)
    # south elevation (u=-8.2 face): paired centred + singles, each floor
    sf = fs["u0"]  # v16.1 -> v6.7
    for t, ww in [(0.18, 1.0), (0.44, 1.0), (0.56, 1.0), (0.82, 1.0)]:
        Bs.rect(sf[0], sf[1], t, ww, 4.6, 6.2, mullions=0)
        Bs.rect(sf[0], sf[1], t, ww, 1.35, 3.55, mullions=0)
    # east rear: central gable window, windows beside gable, dormer shed (p.3)
    er = fc["v1"]  # u7..-7 at v13.5
    Bc.rect(er[0], er[1], 0.5, 1.0, 7.3, 8.5, mullions=0)
    for u in (4.6, -4.6):
        Bc.rect(er[0], er[1], (7-u)/14, 1.05, 4.6, 6.25, mullions=0)
    # shed dormer on east roof slope of south wing (photo p.3, 2 small windows)
    box(-7.6, -4.8, 15.2, 16.35, 5.6, 7.15, "wall")
    G.quad("roof", P(T(-7.85, 16.55), 7.15), P(T(-4.55, 16.55), 7.15),
           P(T(-4.55, 15.0), 7.75), P(T(-7.85, 15.0), 7.75), u=2, v=1)
    # rear addition east face door + windows (p.3)
    ra = fr["v1"]
    Br.door(ra[0], ra[1], 0.62, w=1.05, h0=0.25, h1=2.45, double=False, transom=False)
    Br.rect(ra[0], ra[1], 0.25, 1.5, 1.15, 2.55, mullions=1)
    # chimney on central roof east side (p.3)
    box(1.75, 2.35, 11.75, 12.35, RIDGE-1.6, RIDGE+1.0, "accent")
    box(1.65, 2.45, 11.65, 12.45, RIDGE+1.0, RIDGE+1.16, "trim")
    # --- octagonal cupola/bell tower at ridgeline (u0, v7) on square base
    cu, cv = 0.0, 7.0
    box(cu-1.7, cu+1.7, cv-1.7, cv+1.7, RIDGE-0.7, RIDGE+0.55, "wall")   # square base
    # balustrade around base: rails + balusters
    for (a, bb) in [seg(cu-1.95, cv-1.95, cu+1.95, cv-1.95), seg(cu+1.95, cv-1.95, cu+1.95, cv+1.95),
                    seg(cu+1.95, cv+1.95, cu-1.95, cv+1.95), seg(cu-1.95, cv+1.95, cu-1.95, cv-1.95)]:
        Bc.strip(a, bb, RIDGE+0.95, RIDGE+1.08, "trim", 0.0)
        for i in range(9):
            Bc.rect(a, bb, (i+0.5)/9, 0.09, RIDGE+0.55, RIDGE+0.95,
                    mat="trim", trim=False, mullions=0)
    p = T(cu, cv)
    # octagonal open stage: dark core + white columns at corners
    G.cylinder("accent", [p[0], RIDGE+0.55, -p[1]], 1.18, 1.85, segments=8)
    for i in range(8):
        ang = math.pi/8 + i*math.pi/4
        q = T(cu + 1.32*math.cos(ang), cv + 1.32*math.sin(ang))
        Bc.column(q[0], q[1], RIDGE+0.55, RIDGE+2.4, r=0.11)
    G.cylinder("trim", [p[0], RIDGE+2.4, -p[1]], 1.62, 0.32, segments=8)   # entablature
    G.cylinder("roof", [p[0], RIDGE+2.72, -p[1]], 1.58, 0.70, segments=16, radius_top=1.05)  # dome
    G.cylinder("roof", [p[0], RIDGE+3.42, -p[1]], 1.05, 0.60, segments=16, radius_top=0.35)
    G.cylinder("roof", [p[0], RIDGE+4.02, -p[1]], 0.35, 0.30, segments=16, radius_top=0.07)
    box(cu-0.04, cu+0.04, cv-0.04, cv+0.04, RIDGE+4.05, RIDGE+4.95, "accent")  # finial
    box(cu-0.42, cu+0.42, cv-0.03, cv+0.03, RIDGE+4.72, RIDGE+4.84, "accent")  # weathervane
    return main

if __name__ == "__main__":
    B = build()
    write_model(REF, "Stevensville Grade School--United Methodist Church", GERS, B,
        [0.64, 0.59, 0.53, 1], [0.30, 0.29, 0.28, 1], [0.18, 0.22, 0.26, 1],
        EAVE, 14.55,
        "Manual bespoke from S7+Photos pp.1,3,5 viewed. Church only: "
        "two-story shingle Classical Revival, west two-story pedimented "
        "portico on 4 Tuscan columns, circular pediment window, octagonal "
        "cupola with balustrade/dome/weathervane at ridgeline, enclosed "
        "ells, 1906 north wing, south wing, 1-story rear addition. "
        "Footprint merges church with large east hall (not modeled), "
        "major mismatch flagged. Eave6.9/pediment9.6/weathervane14.55 "
        "photo proportion. No generator, no photo textures.",
        texture="clapboard")
