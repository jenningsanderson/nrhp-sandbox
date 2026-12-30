#!/usr/bin/env python3
"""MANUAL bespoke: Thierwechter House (94000918), 1901, Queen Anne,
305 Fourth Ave W, Kalispell. Read S7 + Photos pp.1,3,5,7,9,11
(captions: p.1 asf SW, p.3 asf W, p.7 asf NW, p.9 NE rear, p.11 garage).
Evidence: 1-1/2 story, cross-gabled plan, Palladian window + recessed
semi-circular arch in front gable end, decorative wood shinglework in
gable ends, corbeled central brick chimney, coursed argillite basement,
four-over-one windows north elevation, returned eaves, recessed porch on
northeast corner, lower rear wing, front porch glazed in (historic period).
Photo p.3 (W front): full-width enclosed porch, 5 windows north of door,
door + 2 windows south, low hipped porch roof, railed strip above porch,
huge semicircular arch recess in shingled front gable with Palladian
window (arched centre, square side lights, p.5 detail).
Photo p.1 (SW): south cross-gable with 2 tall upper windows, porch wraps
south side with 3 windows, metal roof, chimney behind front ridge.
Photo p.7 (NW): north elevation paired ground windows, cross-gable upper
pair, stone basement windows, enclosed porch north side, rear wing left.
Photo p.9 (NE): rear wing, open recessed NE porch with pedimented gable,
columns, steps; north cross-gable pair. P.11 noncontributing garage NOT
modelled. Footprint 12.6 (E-W depth) x 8.6m (W front) rectangle fits as
porch+main+rear wing envelope; cross-gable/porch subdivisions inside it
are interpretation (flagged minor). Heights Overture eave 4.64 / total
8.11m kept (steep 1.5-story roofs in photos).
Local: u eastward depth 0 (front) .. 12.6 (rear), v northward -4.3..4.3.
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
 {'gersId':'eab3177e-3e40-45b0-9b53-3f9294663a9c','version':2,
  'outline':[[-114.318125,48.194521],[-114.318143,48.194597],[-114.318311,48.19458],[-114.318292,48.194503],[-114.318125,48.194521]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "94000918", "eab3177e-3e40-45b0-9b53-3f9294663a9c"
EAVE, RIDGE = 4.64, 8.11

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # pts [SE, NE, NW, SW]; front edge SW->NW (v north), depth SW->SE (u east)
    SW, NW, SE = pts[3], pts[2], pts[0]
    def unit(a, c):
        dx, dy = c[0]-a[0], c[1]-a[1]; L = math.hypot(dx, dy); return (dx/L, dy/L), L
    EV, W = unit(SW, NW); EU, D = unit(SW, SE)
    def T(u, v): return [SW[0] + u*EU[0] + (v+W/2)*EV[0], SW[1] + u*EU[1] + (v+W/2)*EV[1]]
    def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
    V = W/2
    def roofquad(a, bb, c, d, mat="roof"):
        B.roof_quad(mat, (a[0], a[1]), (bb[0], bb[1]), (c[0], c[1]), (d[0], d[1]))
    def tri(a, bb, c, mat="wall"):
        g.triangle(mat, P(a[0], a[1]), P(bb[0], bb[1]), P(c[0], c[1]))
    def gable_roof(u0, u1, v0, v1, eave, ridge, axis):
        """axis 'u': ridge along u at v mid, gables at u ends. axis 'v': converse."""
        ov = 0.35
        if axis == 'u':
            vm = (v0+v1)/2
            roofquad((T(u0-ov,v0-ov),eave),(T(u1+ov,v0-ov),eave),(T(u1+ov,vm),ridge),(T(u0-ov,vm),ridge))
            roofquad((T(u1+ov,v1+ov),eave),(T(u0-ov,v1+ov),eave),(T(u0-ov,vm),ridge),(T(u1+ov,vm),ridge))
            for u in (u0, u1):
                tri((T(u,v0),eave),(T(u,v1),eave),(T(u,vm),ridge))
        else:
            um = (u0+u1)/2
            roofquad((T(u1+ov,v0-ov),eave),(T(u1+ov,v1+ov),eave),(T(um,v1+ov),ridge),(T(um,v0-ov),ridge))
            roofquad((T(u0-ov,v1+ov),eave),(T(u0-ov,v0-ov),eave),(T(um,v0-ov),ridge),(T(um,v1+ov),ridge))
            for v in (v0, v1):
                tri((T(u0,v),eave),(T(u1,v),eave),(T(um,v),ridge))
    # ---- massing: porch u0-2.3, main u2.3-9.9, rear wing u9.9-12.6 ----
    # stone basement plinth around main+porch
    for seg in [S(0,-V,0,V), S(0,V,9.9,V), S(9.9,-V,0,-V)]:
        B.strip(seg[0], seg[1], 0, 0.85, "trim", 0.06)
    # enclosed front porch walls (glazed-in, p.3)
    pf = S(0,-V,0,V); pn = S(0,V,2.3,V); ps = S(2.3,-V,0,-V)
    for seg in (pf, pn, ps):
        B.wall(seg[0], seg[1], 3.15, "wall")
        B.strip(seg[0], seg[1], 2.95, 3.15, "trim", 0.08)   # porch frieze
    # porch hip roof
    roofquad((T(-0.3,-V-0.3),3.15),(T(-0.3,V+0.3),3.15),(T(1.5,V-1.2),3.95),(T(1.5,-V+1.2),3.95))
    roofquad((T(2.55,V+0.3),3.15),(T(2.55,-V-0.3),3.15),(T(1.5,-V+1.2),3.95),(T(1.5,V-1.2),3.95))
    tri((T(-0.3,V+0.3),3.15),(T(2.55,V+0.3),3.15),(T(1.5,V-1.2),3.95),mat="roof")
    tri((T(2.55,-V-0.3),3.15),(T(-0.3,-V-0.3),3.15),(T(1.5,-V+1.2),3.95),mat="roof")
    # railed strip above porch roof against front gable (p.3/p.5)
    rail = S(2.28,-2.6,2.28,2.6)
    B.strip(rail[0], rail[1], 3.95, 4.45, "trim", 0.05)
    for i in range(16):
        B.rect(rail[0], rail[1], (i+0.5)/16, 0.07, 3.98, 4.42, mat="wall", trim=False, mullions=0)
    # main block walls
    mn = S(2.3,V,9.9,V); ms = S(9.9,-V,2.3,-V); mf = S(2.3,-V,2.3,V)
    for seg in (mn, ms):
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], EAVE-0.32, EAVE, "trim", 0.09)  # eave frieze
    B.wall(mf[0], mf[1], EAVE, "wall")
    # cross-gabled roofs: main ridge E-W + cross ridge N-S at u 4.4-8.4
    gable_roof(2.3, 9.9, -V, V, EAVE, RIDGE, 'u')
    gable_roof(4.4, 8.4, -V, V, EAVE, RIDGE-0.25, 'v')
    # shinglework strips on front + cross gable ends
    for seg, hmax in [(mf, RIDGE)]:
        for h in (5.3, 5.9, 6.5, 7.1):
            wfrac = max(0.15, 1-(h-EAVE)/(RIDGE-EAVE))
            a, bb = T(2.3,-V*wfrac), T(2.3,V*wfrac)
            B.strip(a, bb, h, h+0.07, "trim", 0.04)
    # huge recessed semicircular arch in front gable (p.3/p.5): trim ring +
    # shingled inner field + Palladian window
    def arch_outline(r, hbase):
        o = [(-0.5, hbase), (0.5, hbase)]
        for i in range(17):
            ang = math.pi*i/16
            o.append((0.5*math.cos(ang), hbase + r*math.sin(ang)))
        return o
    B.poly(mf[0], mf[1], 0.5, 6.3, arch_outline(3.15, 4.35), "trim", 0.06)
    B.poly(mf[0], mf[1], 0.5, 5.75, arch_outline(2.88, 4.35), "roof", 0.10)
    # Palladian: arched centre + square side lights
    B.arch(mf[0], mf[1], 0.5, 1.05, 5.0, 6.9)
    for t in (0.5-1.45/W, 0.5+1.45/W):
        B.rect(mf[0], mf[1], t, 0.95, 5.0, 6.1, mullions=0)
    # returned eaves at front gable corners
    for v in (-V, V):
        c = T(2.05, v); yaw = math.atan2(-EU[1], EU[0])
        g.box("trim", [c[0], EAVE-0.12, -c[1]], [0.85, 0.24, 0.5], yaw=yaw)
    # corbeled central brick chimney on main ridge
    c = T(8.9, 0); yaw = math.atan2(-EU[1], EU[0])
    g.box("accent", [c[0], 8.15, -c[1]], [0.85, 2.3, 0.85], yaw=yaw)
    g.box("accent", [c[0], 9.05, -c[1]], [1.05, 0.28, 1.05], yaw=yaw)
    g.box("trim", [c[0], 9.32, -c[1]], [0.95, 0.14, 0.95], yaw=yaw)
    # ---- fenestration ----
    def atv(v): return (v+V)/W
    # front porch: 5 windows north, door south + 2 windows (p.3)
    for v in (3.35, 2.35, 1.35, 0.35, -0.65):
        B.rect(pf[0], pf[1], atv(v), 0.82, 1.25, 2.85, mullions=1)
    B.door(pf[0], pf[1], atv(-1.95), w=1.05, h0=0.55, h1=2.75, transom=True)
    for v in (-3.05, -3.85):
        B.rect(pf[0], pf[1], atv(v), 0.68, 1.25, 2.85, mullions=0)
    B.steps(pf[0], pf[1], atv(-1.95), w=1.7, top=0.55, n=3)
    # porch side windows: south 3 (p.1), north 4 (p.7)
    for u in (0.55, 1.25, 1.95):
        B.rect(ps[0], ps[1], 1-u/2.3, 0.6, 1.25, 2.85, mullions=0)
    for u in (0.4, 0.95, 1.5, 2.05):
        B.rect(pn[0], pn[1], u/2.3, 0.45, 1.25, 2.85, mullions=0)
    # north elevation: paired ground windows + basement windows (p.7)
    for u in (3.6, 4.35, 8.9, 9.6):
        B.rect(mn[0], mn[1], (u-2.3)/7.6, 0.68, 1.35, 3.15, mullions=1)
    for u in (3.9, 6.4, 9.2):
        B.rect(mn[0], mn[1], (u-2.3)/7.6, 0.8, 0.18, 0.68, mullions=1)
    # south elevation ground windows
    for u in (3.7, 8.95):
        B.rect(ms[0], ms[1], 1-(u-2.3)/7.6, 0.85, 1.35, 3.15, mullions=1)
    # cross-gable upper pairs N + S (p.1/p.7/p.9), on gable wall planes
    for v, flip in [(V, False), (-V, True)]:
        seg = S(4.4, v, 8.4, v) if not flip else S(8.4, v, 4.4, v)
        for u in (5.7, 7.1):
            t = (u-4.4)/4.0 if not flip else 1-(u-4.4)/4.0
            B.rect(seg[0], seg[1], t, 0.85, 4.95, 6.85, mullions=1)
        # small vent near cross-gable peak
        B.disc(seg[0], seg[1], 0.5, 0.32, 7.35, mat="accent", ring=True)
    # ---- lower rear wing + recessed NE porch (p.9) ----
    rw_n = S(9.9, 1.9, 12.6, 1.9)      # wing north wall (porch recess north of it)
    rw_s = S(12.6, -V, 9.9, -V)
    rw_e = S(12.6, -V, 12.6, 1.9)
    for seg in (rw_n, rw_s, rw_e):
        B.wall(seg[0], seg[1], 3.6, "wall")
        B.strip(seg[0], seg[1], 0, 0.7, "trim", 0.05)
    gable_roof(9.9, 12.6, -V, 1.9, 3.6, 5.6, 'u')
    for u in (10.7, 11.9):
        B.rect(rw_s[0], rw_s[1], 1-(u-9.9)/2.7, 0.8, 1.3, 2.9, mullions=1)
    B.rect(rw_e[0], rw_e[1], 0.35, 0.85, 1.3, 2.9, mullions=1)
    B.door(rw_e[0], rw_e[1], 0.72, w=1.0, h0=0.35, h1=2.55, transom=False)
    B.door(rw_n[0], rw_n[1], 0.45, w=1.0, h0=0.45, h1=2.6, transom=True)
    B.rect(rw_n[0], rw_n[1], 0.82, 0.8, 1.3, 2.9, mullions=1)
    # NE porch: floor, columns, pedimented gable facing north, steps
    g.quad("trim", P(T(9.9,1.9),0.45), P(T(12.6,1.9),0.45), P(T(12.6,V),0.45),
           P(T(9.9,V),0.45), u=2, v=2, normal=[0,1,0])
    for u in (10.15, 11.25, 12.35):
        p = T(u, V-0.18); B.column(p[0], p[1], 0.45, 3.35, r=0.09)
    roofquad((T(9.75,V+0.25),3.35),(T(12.75,V+0.25),3.35),(T(11.25,V+0.25),4.35),(T(11.25,V+0.25),4.35))
    # porch shed/gable roof planes back to wing
    roofquad((T(9.75,V+0.25),3.35),(T(11.25,V+0.25),4.35),(T(11.25,1.75),4.5),(T(9.75,1.75),3.6))
    roofquad((T(11.25,V+0.25),4.35),(T(12.75,V+0.25),3.35),(T(12.75,1.75),3.6),(T(11.25,1.75),4.5))
    tri((T(9.9,V),3.35),(T(12.6,V),3.35),(T(11.25,V),4.3),mat="wall")  # pediment
    B.steps(S(10.6,V,11.9,V)[0], S(10.6,V,11.9,V)[1], 0.5, w=1.5, top=0.45, n=3)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Thierwechter House", GERS, B,
        [0.82,0.79,0.72,1], [0.42,0.44,0.46,1], [0.16,0.20,0.24,1], EAVE, 9.4,
        "Manual bespoke from S7+Photos pp.1,3,5,7,9,11 viewed. Queen Anne 1.5-story "
        "cross-gabled weatherboard, enclosed front porch (5 windows + door south), huge "
        "recessed semicircular arch + Palladian window in shingled front gable, cross-gable "
        "upper pairs N/S, corbeled brick chimney, argillite basement, lower rear wing with "
        "recessed NE porch. Eave 4.64m Overture, ridge 8.11m, chimney 9.4m. Footprint "
        "12.6x8.6m envelope fits; internal subdivision interpreted. No generator/textures.",
        texture="clapboard")
