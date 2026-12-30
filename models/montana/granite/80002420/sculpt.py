#!/usr/bin/env python3
"""MANUAL bespoke: Granite County Jail (80002420), Philipsburg, 1896.
Read S7 + Photos pp.1,3,5 (captions pp.2,4,6).
Evidence: red brick, east portion two stories, west one-storied, hip roof
wood shingles + small decorative gable on higher portion; two south
entries; left entry medieval square tower ~45ft above entry portico,
small projecting square turrets w/ pyramidal roofs at four corners, tower
roof pyramidal flattened at peak; large brick semicircular arch over
entrance, stone panel carved 'Jail' above; other entrance one-story porch,
arched opening + arches either side, low triangular pediment roof;
granite foundation, built back into hillside; double-hung windows, lower
flat-arched heads, 2nd horizontal heads; one semicircular window in tower,
others bricked in. Photo p.1: tower W w/ steep pyramid + turrets, JAIL
1896 panel, sunburst decorative gable on front hip slope, centre porch,
paired windows main block, chimney E. p.3 rear/E: steep hip, chimneys,
1-story W wing barred windows, small rear porch. p.5 tower arch/panel.
FOOTPRINT FLAG (MAJOR): GERS building is named 'Granite County Courthouse'
in Overture - the courthouse across the street (manifest confidence low,
provisional); polygon 28x30m notched is not the jail. Model sculpted from
evidence at footprint centroid, axes aligned to footprint grid (-15deg),
~20x11m; join must be re-done. Heights: tower 13.7m (45ft text), main
eave 7.3m, hip top 10.6m by photo proportion; Overture 9.98/17.67m is
courthouse, rejected.
Local: u east along front, v north (depth). Front v=0 (south).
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
 {'gersId':'99cd4f11-ad61-42a2-b936-38fc0054de86','version':2,
  'outline':[[-113.2932829,46.3335745],[-113.2935233,46.3336181],[-113.2936103,46.3333899],[-113.2933718,46.3333466],[-113.2933536,46.3333944],[-113.293294,46.3333835],[-113.2932409,46.333523],[-113.2932985,46.3335334],[-113.2932829,46.3335745]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "80002420", "99cd4f11-ad61-42a2-b936-38fc0054de86"
ANG = math.radians(-15); EU = (math.cos(ANG), math.sin(ANG)); EV = (-math.sin(ANG), math.cos(ANG))
def T(u, v): return [u*EU[0] + v*EV[0], u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
TOWER_TOP = 13.7

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    # massing: main 2-story east block u[-1,10] v[0,10.5]; west 1-story u[-10,-1] v[0.8,10.5];
    # tower u[-8.2,-4.6] v[-0.6,3.0] projecting at front; porch u[0.5,4.5] v[-1.6,0]
    def block(u0, u1, v0, v1, h, mat="wall"):
        for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
            B.wall(seg[0], seg[1], h, mat, 0, 0)
            B.strip(seg[0], seg[1], 0, 0.65, "trim", 0.07)       # granite foundation
            B.strip(seg[0], seg[1], h-0.42, h-0.18, "wall", 0.13) # corbel eave band
    block(-1, 10, 0, 10.5, 7.3)          # main east 2-story
    block(-12, -1, 0.8, 10.5, 4.1)       # west 1-story
    # hip roofs via transformed quads/triangles (ridge along u)
    def hip(u0, u1, v0, v1, eave, top, inset, over=0.45):
        u0 -= over; u1 += over; v0 -= over; v1 += over
        rv = (v0+v1)/2; ru0, ru1 = u0+inset, u1-inset
        B.roof_quad("roof", (T(u0, v0), eave), (T(u1, v0), eave), (T(ru1, rv), top), (T(ru0, rv), top))
        B.roof_quad("roof", (T(u1, v1), eave), (T(u0, v1), eave), (T(ru0, rv), top), (T(ru1, rv), top))
        g.triangle("roof", P(T(u1, v0), eave), P(T(u1, v1), eave), P(T(ru1, rv), top))
        g.triangle("roof", P(T(u0, v1), eave), P(T(u0, v0), eave), P(T(ru0, rv), top))
    hip(-1, 10, 0, 10.5, 7.3, 10.6, 4.6)
    hip(-12, -1, 0.8, 10.5, 4.1, 6.4, 4.2)
    # decorative sunburst gable on front hip slope (p.1): triangular dormer face + cheeks
    gu, gv, gh0, gh1 = 4.5, 0.9, 7.55, 10.15
    g.triangle("trim", P(T(gu-2.3, gv), gh0), P(T(gu+2.3, gv), gh0), P(T(gu, gv+0.4), gh1))
    g.triangle("wall", P(T(gu-1.5, gv-0.06), gh0+0.25), P(T(gu+1.5, gv-0.06), gh0+0.25), P(T(gu, gv+0.34), gh1-0.55))
    for sgn in (-1, 1):
        B.roof_quad("roof", (T(gu+sgn*2.3, gv), gh0), (T(gu, gv+0.4), gh1),
                    (T(gu, gv+3.4), gh1-0.7), (T(gu+sgn*2.3, gv+3.2), gh0+1.3))
    # tower: square shaft, turrets, steep pyramid flattened peak
    tu0, tu1, tv0, tv1 = -8.2, -4.6, -0.6, 3.0
    for seg in [S(tu0, tv0, tu1, tv0), S(tu1, tv0, tu1, tv1), S(tu1, tv1, tu0, tv1), S(tu0, tv1, tu0, tv0)]:
        B.wall(seg[0], seg[1], 10.6, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.65, "trim", 0.08)
        B.strip(seg[0], seg[1], 10.15, 10.6, "wall", 0.16)       # corbel cap band
        B.strip(seg[0], seg[1], 4.55, 4.8, "wall", 0.12)         # dentil band under JAIL panel
    # pyramidal tower roof (flattened peak: small flat cap)
    cx, cy = (tu0+tu1)/2, (tv0+tv1)/2
    corners = [(tu0-0.15, tv0-0.15), (tu1+0.15, tv0-0.15), (tu1+0.15, tv1+0.15), (tu0-0.15, tv1+0.15)]
    cap = [(cx-0.45, cy-0.45), (cx+0.45, cy-0.45), (cx+0.45, cy+0.45), (cx-0.45, cy+0.45)]
    for i in range(4):
        a, bb = corners[i], corners[(i+1) % 4]; c, d = cap[(i+1) % 4], cap[i]
        B.roof_quad("roof", (T(*a), 10.6), (T(*bb), 10.6), (T(*c), TOWER_TOP), (T(*d), TOWER_TOP))
    g.quad("roof", P(T(*cap[0]), TOWER_TOP), P(T(*cap[1]), TOWER_TOP),
           P(T(*cap[2]), TOWER_TOP), P(T(*cap[3]), TOWER_TOP), u=1, v=1, normal=[0, 1, 0])
    # four corner turrets: small square shafts + pyramidal caps
    for (uu, vv) in [(tu0, tv0), (tu1, tv0), (tu1, tv1), (tu0, tv1)]:
        for seg in [S(uu-0.42, vv-0.42, uu+0.42, vv-0.42), S(uu+0.42, vv-0.42, uu+0.42, vv+0.42),
                    S(uu+0.42, vv+0.42, uu-0.42, vv+0.42), S(uu-0.42, vv+0.42, uu-0.42, vv-0.42)]:
            B.wall(seg[0], seg[1], 11.35, "wall", 9.9, 0)
        apex = T(uu, vv)
        tc = [(uu-0.52, vv-0.52), (uu+0.52, vv-0.52), (uu+0.52, vv+0.52), (uu-0.52, vv+0.52)]
        for i in range(4):
            g.triangle("trim", P(T(*tc[i]), 11.35), P(T(*tc[(i+1) % 4]), 11.35), P(apex, 12.25))
    # tower front: big semicircular arch entrance, JAIL stone panel, arched window, steps
    tf = S(tu0, tv0, tu1, tv0)
    B.arch(tf[0], tf[1], 0.5, 2.0, 0.55, 4.35, mat="accent")
    B.rect(tf[0], tf[1], 0.5, 2.7, 5.0, 5.95, mat="trim", trim=False, mullions=0)  # JAIL 1896 panel
    B.arch(tf[0], tf[1], 0.5, 1.05, 6.6, 9.3)
    B.steps(tf[0], tf[1], 0.5, w=2.4, top=0.55, n=3)
    # tower sides: bricked-in arched windows (trim infill)
    for seg in [S(tu1, tv0, tu1, tv1), S(tu0, tv1, tu0, tv0)]:
        B.arch(seg[0], seg[1], 0.5, 0.95, 6.6, 9.1, mat="wall")
        B.arch(seg[0], seg[1], 0.5, 0.95, 1.2, 3.6)
    # centre porch: arched front + side arches, triangular pediment
    pu0, pu1, pv0 = 0.5, 4.5, -1.7
    for seg in [S(pu0, pv0, pu1, pv0), S(pu1, pv0, pu1, 0), S(pu0, 0, pu0, pv0)]:
        B.wall(seg[0], seg[1], 4.35, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.55, "trim", 0.07)
    pf = S(pu0, pv0, pu1, pv0)
    B.arch(pf[0], pf[1], 0.5, 1.9, 0.5, 3.95, mat="accent")
    B.steps(pf[0], pf[1], 0.5, w=2.6, top=0.5, n=3)
    for seg in [S(pu1, pv0, pu1, 0), S(pu0, 0, pu0, pv0)]:
        B.arch(seg[0], seg[1], 0.5, 0.85, 1.0, 3.5, mat="accent")
    # pediment: gable roof over porch, triangle face front
    g.triangle("trim", P(T(pu0-0.25, pv0-0.15), 4.35), P(T(pu1+0.25, pv0-0.15), 4.35),
               P(T((pu0+pu1)/2, pv0-0.15), 5.45))
    B.roof_quad("roof", (T(pu0-0.25, pv0-0.15), 4.35), (T((pu0+pu1)/2, pv0-0.15), 5.45),
                (T((pu0+pu1)/2, 0.3), 5.45), (T(pu0-0.25, 0.3), 4.35))
    B.roof_quad("roof", (T((pu0+pu1)/2, pv0-0.15), 5.45), (T(pu1+0.25, pv0-0.15), 4.35),
                (T(pu1+0.25, 0.3), 4.35), (T((pu0+pu1)/2, 0.3), 5.45))
    # main front (south, east block): paired flat-arch ground, paired upper + small arch
    mf = S(-1, 0, 10, 0)
    def at(u): return (u+1)/11
    B.arch(mf[0], mf[1], at(7.6), 2.5, 0.95, 3.75)                 # large paired ground
    B.arch(mf[0], mf[1], at(-0.2), 1.7, 0.95, 3.55)                # paired W of porch (behind porch partly)
    B.rect(mf[0], mf[1], at(7.6), 1.9, 4.75, 6.9, mullions=1)     # paired upper
    B.arch(mf[0], mf[1], at(1.2), 0.85, 5.0, 6.7)                  # small arched upper
    B.rect(mf[0], mf[1], at(4.6), 1.05, 4.95, 6.8, mullions=0)
    # east side: narrow upper, tall arched ground (p.1 right)
    es = S(10, 0, 10, 10.5)
    B.rect(es[0], es[1], 0.28, 0.95, 4.95, 6.8, mullions=0)
    B.arch(es[0], es[1], 0.28, 1.25, 0.95, 3.8)
    B.rect(es[0], es[1], 0.72, 0.95, 4.95, 6.8, mullions=0)
    B.arch(es[0], es[1], 0.72, 1.1, 0.95, 3.6)
    # rear (north): main windows, west wing barred windows (p.3)
    mr = S(10, 10.5, -1, 10.5)
    for t in (0.2, 0.45, 0.7):
        B.rect(mr[0], mr[1], t, 1.05, 4.95, 6.8, mullions=0)
        B.arch(mr[0], mr[1], t, 1.15, 0.95, 3.6)
    wr = S(-1, 10.5, -12, 10.5)
    for t in (0.3, 0.65):
        B.rect(wr[0], wr[1], t, 1.15, 1.35, 3.35, mullions=3)      # barred cell windows
    # west wing front + west end
    wf = S(-12, 0.8, -1, 0.8)
    B.arch(wf[0], wf[1], 0.12, 1.1, 0.95, 3.4)
    B.arch(wf[0], wf[1], 0.88, 1.1, 0.95, 3.4)                     # beside tower
    we = S(-12, 10.5, -12, 0.8)
    B.rect(we[0], we[1], 0.5, 1.1, 1.35, 3.35, mullions=3)
    # chimneys (p.1 E, p.3 three stacks)
    yaw = math.atan2(-EU[1], EU[0])
    for (uu, vv, h0, h1) in [(8.6, 7.5, 8.6, 11.3), (0.5, 8.0, 8.8, 11.2), (-5.5, 8.5, 5.2, 8.0)]:
        c = T(uu, vv); g.box("wall", [c[0], (h0+h1)/2, -c[1]], [0.85, h1-h0, 0.85], yaw=yaw)
        g.box("trim", [c[0], h1-0.09, -c[1]], [1.0, 0.18, 1.0], yaw=yaw)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Granite County Jail", GERS, B,
        [0.55, 0.30, 0.22, 1], [0.34, 0.30, 0.27, 1], [0.18, 0.20, 0.24, 1],
        7.3, TOWER_TOP,
        "Manual bespoke from S7+Photos pp.1,3,5 viewed. Red brick, E 2-story hip + sunburst gable, W 1-story, square tower 13.7m (45ft text) pyramidal roof + 4 turrets, JAIL panel, semicircular arch, pedimented arched porch, granite foundation. FOOTPRINT MAJOR MISMATCH: GERS is Granite County Courthouse across street; evidence form at centroid, join must be redone. No generator, no photo textures.",
        texture="brick")
