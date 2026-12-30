#!/usr/bin/env python3
"""MANUAL bespoke: Reid--Kent House (94000907), Kalispell, 1890s Queen Anne.
Read Section 7 + Photos pp.1,3,5,7,9,11 (captions 2,4,6,8: NE/E/SE/SE).
Evidence: initially symmetrical T-plan with lower rear wing, asymmetrical
by 1903 porches/additions; roof gable+hip sections with several small
cross gables; decorative shingles in gable ends, triangular top of each
gable extended forward, cornice-line dentils above doors/windows and
across dormers; wood shiplap siding, wood-shingle roof, native blue-gray
argillite foundation; projecting square bay window on east with stained
glass transom (paired upper windows in east gable, photos pp.3,5); bay
window on south with cross-gable dormer above (photo p.7); enclosed porch
on east (enclosed after 1956, flat/tarpaper roof, wide window + door on
south face, photos pp.5,7); south porch removed; utility room west end
added by 1903 (lower west wing, north gable + lean-to, photo p.1);
central brick chimney. Rear shed (photos pp.9,11) not modeled.
FOOTPRINT: Overture/OSM rectangle 9.65x7.64 m (long axis ENE) is the main
block only, simplified: enclosed SE porch, east/south bays and west
lean-to project beyond it in the model (flagged). Heights: ML height
2.82 m / manifest total 4.37 m are far too low for the photographed
1.5-2 story house; eave 4.5 m, main peak 7.7 m by photo proportion
(upper windows sit in gables above eave line).
Local: u west(-) -> east(+), v south(-) -> north(+), footprint centre 0.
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
 {'gersId':'7f419e16-8d79-4a5b-8889-f6488575818f','version':2,
  'outline':[[-114.3249842,48.1941571],[-114.3249562,48.1940906],[-114.3248308,48.1941138],[-114.3248578,48.1941805],[-114.3249842,48.1941571]]},
]
footprints.use(FOOTPRINTS)

REF, GERS = "94000907", "7f419e16-8d79-4a5b-8889-f6488575818f"
EU = (0.964, 0.266)    # ENE, long axis
EV = (-0.266, 0.964)   # NNW

def T(u, v):
    return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]

def S(u0, v0, u1, v1):
    return T(u0, v0), T(u1, v1)

EAVE, PEAK = 4.5, 7.7
U0, U1, V0, V1 = -4.83, 4.83, -3.82, 3.82   # footprint main block
WING_U1 = -1.6                               # lower west wing east edge

def build():
    pts, _b = footprint(GERS)
    B = Builder([T(U0, V0), T(U1, V0), T(U1, V1), T(U0, V1)])
    g = B.g

    def wall(u0, v0, u1, v1, h=EAVE, h0=0.0, mat="wall", off=0.0):
        a, b = S(u0, v0, u1, v1)
        B.wall(a, b, h, mat, h0, off)
        return a, b

    def win(seg, t, w, h0, h1, mullions=0):
        a, b = seg
        B.rect(a, b, t, w, h0, h1, mat="accent", trim=True, mullions=mullions)

    def dentils(seg, h=4.28):
        a, b = seg
        n, L = B.outward(a, b)
        count = max(4, int(L / 0.42))
        for i in range(count):
            B.poly(a, b, (i + 0.5) / count, 0.18,
                   [(-.5, h), (.5, h), (.5, h + 0.2), (-.5, h + 0.2)],
                   "trim", 0.1)

    # ---- main block walls (east portion full height, west wing lower) ----
    east = wall(U1, V0, U1, V1)                    # east gable end
    south = wall(U0, V0, U1, V0)
    north = wall(U1, V1, U0, V1)
    west = wall(U0, V1, U0, V0, h=4.0)
    for seg in (east, south, north, west):
        B.strip(seg[0], seg[1], 0, 0.55, "accent", 0.05)   # argillite base
        dentils(seg)
        B.strip(seg[0], seg[1], 4.48, 4.62, "trim", 0.12)   # cornice

    # ---- main roof: ridge E-W over east block, hip toward west wing ----
    rv = 0.0
    B.roof_quad("roof", (T(WING_U1, V0 - 0.35), EAVE), (T(U1 + 0.35, V0 - 0.35), EAVE),
                (T(U1 + 0.35, rv), PEAK), (T(WING_U1 + 0.6, rv), PEAK))
    B.roof_quad("roof", (T(U1 + 0.35, V1 + 0.35), EAVE), (T(WING_U1, V1 + 0.35), EAVE),
                (T(WING_U1 + 0.6, rv), PEAK), (T(U1 + 0.35, rv), PEAK))
    # east gable triangle: decorative shingles (roof mat) upper, wall lower
    g.triangle("wall", P(T(U1, V0), EAVE), P(T(U1, V1), EAVE), P(T(U1, rv), PEAK))
    g.triangle("roof", P(T(U1 + 0.06, -1.25), 6.35), P(T(U1 + 0.06, 1.25), 6.35),
               P(T(U1 + 0.06, rv), PEAK - 0.05))
    # extended-forward triangular gable top (text)
    g.triangle("trim", P(T(U1 + 0.42, -0.85), 6.75), P(T(U1 + 0.42, 0.85), 6.75),
               P(T(U1 + 0.42, rv), PEAK + 0.12))

    # ---- lower west wing: ridge N-S, north gable (photo p.1 right) ----
    w_eave, w_peak, w_ru = 4.0, 6.7, -3.2
    B.roof_quad("roof", (T(U0 - 0.3, V0 - 0.3), w_eave), (T(U0 - 0.3, V1 + 0.3), w_eave),
                (T(w_ru, V1 + 0.3), w_peak), (T(w_ru, V0 - 0.3), w_peak))
    B.roof_quad("roof", (T(WING_U1 + 0.3, V1 + 0.3), w_eave),
                (T(WING_U1 + 0.3, V0 - 0.3), w_eave),
                (T(w_ru, V0 - 0.3), w_peak), (T(w_ru, V1 + 0.3), w_peak))
    g.triangle("wall", P(T(U0, V1), w_eave), P(T(WING_U1, V1), w_eave),
               P(T(w_ru, V1), w_peak))
    g.triangle("roof", P(T(-4.15, V1 + 0.06), 5.35), P(T(-2.25, V1 + 0.06), 5.35),
               P(T(w_ru, V1 + 0.06), w_peak - 0.05))
    g.triangle("wall", P(T(WING_U1, V0), w_eave), P(T(U0, V0), w_eave),
               P(T(w_ru, V0), w_peak))
    # west lean-to shed (photo p.1 far right, ladder against it)
    lt = wall(-6.1, 0.4, -6.1, 3.4, h=2.5)
    wall(-6.1, 3.4, U0, 3.4, h=2.5)
    wall(U0, 0.4, -6.1, 0.4, h=2.5)
    B.roof_quad("roof", (T(-6.25, 0.25), 2.5), (T(-6.25, 3.55), 2.5),
                (T(U0 + 0.1, 3.55), 3.25), (T(U0 + 0.1, 0.25), 3.25))
    win(lt, 0.5, 0.8, 1.1, 2.1)

    # ---- cross gables: south over bay (p.7), north (p.1 centre) ----
    def cross_gable(uc, side):
        # side -1 south (v=V0), +1 north (v=V1); dormer face at wall plane
        vf = V0 if side < 0 else V1
        vb = vf - side * 1.9
        hw, base, pk = 1.05, 4.5, 6.35
        seg = S(uc - hw, vf, uc + hw, vf) if side < 0 else S(uc + hw, vf, uc - hw, vf)
        B.wall(seg[0], seg[1], base, "wall", 3.4, 0.03)
        g.triangle("wall", P(T(uc - hw, vf), base), P(T(uc + hw, vf), base),
                   P(T(uc, vf), pk))
        g.triangle("roof", P(T(uc - 0.62, vf + side * 0.06), 5.55),
                   P(T(uc + 0.62, vf + side * 0.06), 5.55),
                   P(T(uc, vf + side * 0.06), pk - 0.04))
        B.roof_quad("roof", (T(uc - hw - 0.15, vf + side * 0.3), base),
                    (T(uc - hw - 0.15, vb), base + 0.75),
                    (T(uc, vb), pk + 0.15), (T(uc, vf + side * 0.3), pk))
        B.roof_quad("roof", (T(uc + hw + 0.15, vb), base + 0.75),
                    (T(uc + hw + 0.15, vf + side * 0.3), base),
                    (T(uc, vf + side * 0.3), pk), (T(uc, vb), pk + 0.15))
        win(seg, 0.5, 0.8, 4.7, 5.85)
        dentils(seg, h=4.3)
    cross_gable(0.7, -1)    # south, over south bay
    cross_gable(0.2, +1)    # north

    # ---- east projecting square bay + stained-glass transom (p.3) ----
    bay_v0, bay_v1, bay_u = 0.15, 2.45, U1 + 0.62
    bay_front = wall(bay_u, bay_v0, bay_u, bay_v1, h=3.15)
    wall(U1, bay_v1, bay_u, bay_v1, h=3.15)
    wall(bay_u, bay_v0, U1, bay_v0, h=3.15)
    B.roof_quad("roof", (T(U1 - 0.05, bay_v0 - 0.18), 3.45),
                (T(bay_u + 0.2, bay_v0 - 0.18), 3.28),
                (T(bay_u + 0.2, bay_v1 + 0.18), 3.28),
                (T(U1 - 0.05, bay_v1 + 0.18), 3.45))
    win(bay_front, 0.5, 1.55, 0.85, 2.75, mullions=2)
    # stained-glass transom band above bay window
    B.poly(bay_front[0], bay_front[1], 0.5, 1.55,
           [(-.5, 2.82), (.5, 2.82), (.5, 3.08), (-.5, 3.08)], "roof", 0.09)
    # paired upper windows in east gable
    for vv in (0.72, 1.88):
        t = (vv - V0) / (V1 - V0)
        win(east, t, 0.82, 4.75, 6.15)
    # east ground window south of bay (behind porch, partly visible)
    win(east, (-0.9 - V0) / (V1 - V0), 0.9, 1.1, 2.7)

    # ---- south bay window (p.7 centre) ----
    sb_u0, sb_u1, sb_v = -0.55, 1.95, V0 - 0.55
    sb_front = wall(sb_u0, sb_v, sb_u1, sb_v, h=3.1)
    wall(sb_u1, sb_v, sb_u1, V0, h=3.1)
    wall(sb_u0, V0, sb_u0, sb_v, h=3.1)
    B.roof_quad("roof", (T(sb_u0 - 0.18, sb_v - 0.2), 3.12),
                (T(sb_u1 + 0.18, sb_v - 0.2), 3.12),
                (T(sb_u1 + 0.18, V0 + 0.05), 3.5),
                (T(sb_u0 - 0.18, V0 + 0.05), 3.38))
    win(sb_front, 0.5, 1.8, 0.8, 2.7, mullions=2)

    # ---- enclosed east porch at SE corner (pp.5,7), flat roof ----
    p_u0, p_u1, p_v0, p_v1, p_h = 3.05, U1 + 0.85, V0 - 0.15, -0.55, 2.95
    porch_s = wall(p_u0, p_v0, p_u1, p_v0, h=p_h)
    porch_e = wall(p_u1, p_v0, p_u1, p_v1, h=p_h)
    wall(p_u1, p_v1, U1, p_v1, h=p_h)
    B.roof_quad("roof", (T(p_u0 - 0.15, p_v0 - 0.2), p_h + 0.12),
                (T(p_u1 + 0.2, p_v0 - 0.2), p_h + 0.12),
                (T(p_u1 + 0.2, p_v1 + 0.1), p_h + 0.3),
                (T(p_u0 - 0.15, p_v1 + 0.1), p_h + 0.3))
    win(porch_e, 0.5, 1.9, 1.05, 2.45, mullions=1)     # wide east window
    win(porch_s, 0.72, 1.55, 1.15, 2.35, mullions=1)   # wide south window
    a, b = porch_s
    B.door(a, b, 0.22, w=0.95, h0=0.25, h1=2.45, transom=False)
    B.steps(a, b, 0.22, w=1.5, top=0.25, n=2)

    # ---- remaining fenestration ----
    def at_u(u):
        return (u - U0) / (U1 - U0)
    # south wall: west wing window + door, window east of bay
    win(south, at_u(-3.4), 0.95, 1.1, 2.7)
    win(south, at_u(2.65), 0.9, 1.1, 2.7)
    a, b = south
    B.door(a, b, at_u(-2.15), w=0.95, h0=0.3, h1=2.5, transom=False)
    # north wall: west wing paired floors (p.1 right), main windows
    # north seg runs east->west
    def at_u_n(u):
        return (U1 - u) / (U1 - U0)
    win(north, at_u_n(-3.2), 0.85, 1.05, 2.6)
    win(north, at_u_n(-3.2), 0.8, 4.35, 5.7)      # in north gable
    win(north, at_u_n(2.6), 0.95, 1.1, 2.7)
    win(north, at_u_n(3.9), 0.9, 1.1, 2.7)
    win(north, at_u_n(-0.9), 0.95, 1.1, 2.7)
    # west end window
    win(west, 0.32, 0.9, 1.1, 2.6)

    # ---- central brick chimney (p.1) ----
    c = T(0.4, 0.55)
    yaw = math.atan2(-EU[1], EU[0])
    g.box("roof", [c[0], 7.55, -c[1]], [0.62, 1.7, 0.62], yaw=yaw)
    g.box("trim", [c[0], 8.36, -c[1]], [0.78, 0.14, 0.78], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Reid--Kent House", GERS, B,
                [0.94, 0.91, 0.84, 1], [0.50, 0.46, 0.41, 1],
                [0.30, 0.34, 0.40, 1], EAVE, 8.43,
                "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. "
                "Queen Anne shiplap, decorative-shingle gables with "
                "extended triangular tops, dentils, east square bay with "
                "stained transom, south bay, cross gables N+S, enclosed "
                "SE porch, lower west utility wing + lean-to, argillite "
                "base. Footprint is main-block rectangle only; porch/"
                "bays/lean-to project beyond (flagged). Eave 4.5m peak "
                "7.7m chimney 8.43m photo proportion; ML 2.82m rejected. "
                "No generator, no photo textures.",
                texture="clapboard")
