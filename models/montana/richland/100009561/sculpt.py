#!/usr/bin/env python3
"""MANUAL bespoke: Ruffatto School (100009561), 31600 Road 154, Brockton vicinity, listed 2023-11-22.
NPS Text/Photos PDFs return 'Unknown Asset' PNG placeholder (checked
2026-12-17 sequentially). Montana SHPO ArcGIS layer links a final nomination
PDF, but its download approval timed out 2026-12-17 and was NOT retried;
sculpted from Historic Montana item 3555 sign text + National Register
facade photo (Terry Halden 2023, viewed). Evidence: School District 71
school built 1914, moved on logs by horse teams to this site 1918,
vestibule addition for winter clothes built 1919 (shift to 9-month year),
closed 1976. Photo: weathered grey-brown horizontal clapboard, steep gable
roofs in silver corrugated/standing metal, main block with band of 5 tall
windows on the long side + door near far end, 1 window on main gable end,
narrower/lower gabled vestibule at near (west) end with boarded double
window in its gable end and side door under eave onto concrete stoop, small
brick chimney near far ridge, white-paint remnants on window wall.
Footprint ML rectangle 15.3x6.6m long axis ~E-W used for overall extent;
vestibule inset narrower than main block (photo) not in ML polygon, flagged.
Principal long side taken as SOUTH (Road 154 frontage; photo compass
unverified, flagged). Heights by photo proportion: main eave 3.1m, ridge
6.4m, vestibule ridge 5.1m; Overture ML height 21.1m is absurd for a
one-room school and rejected (flagged).
Local: u W->E along long axis, v S->N. Main u[-3.6,7.6] v[-3.3,3.3];
vestibule u[-7.6,-3.6] v[-2.15,2.15]."""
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
 {'gersId':'74fc85d4-e358-458e-8d98-0d9644327180','version':4,
  'outline':[[-104.8859609,48.1280645],[-104.8861647,48.1280619],[-104.8861631,48.1280047],[-104.8859593,48.1280072],[-104.8859609,48.1280645]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100009561", "74fc85d4-e358-458e-8d98-0d9644327180"
EU = (1.0, 0.02); EV = (-0.02, 1.0)   # u ~ east, v ~ north
def T(u, v): return [u*EU[0] + v*EV[0], u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE = 3.1, 6.4
def block(B, u0, u1, v0, v1, eave, ridge, gable_ends=True):
    g = B.g
    for seg in [S(u0, v0, u1, v0), S(u1, v0, u1, v1), S(u1, v1, u0, v1), S(u0, v1, u0, v0)]:
        B.wall(seg[0], seg[1], eave, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.35, "trim", 0.04)
    ov = 0.32; ry = (v0+v1)/2
    B.roof_quad("roof", (T(u0-ov, v0-ov), eave), (T(u1+ov, v0-ov), eave),
                (T(u1+ov, ry), ridge), (T(u0-ov, ry), ridge))
    B.roof_quad("roof", (T(u1+ov, v1+ov), eave), (T(u0-ov, v1+ov), eave),
                (T(u0-ov, ry), ridge), (T(u1+ov, ry), ridge))
    if gable_ends:
        for u in (u0, u1):
            g.triangle("wall", P(T(u, v0), eave), P(T(u, v1), eave), P(T(u, ry), ridge))
    # exposed rafter-tail eave strips
    for seg in [S(u0, v0, u1, v0), S(u1, v1, u0, v1)]:
        B.strip(seg[0], seg[1], eave-0.16, eave, "trim", 0.10)
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    block(B, -3.6, 7.6, -3.3, 3.3, EAVE, RIDGE)            # main schoolroom
    block(B, -7.6, -3.6, -2.15, 2.15, 2.75, 5.1)           # 1919 vestibule
    # south long side (photo): band of 5 tall windows + door near east end
    s = S(-3.6, -3.3, 7.6, -3.3)
    for i in range(5):
        u = 0.2 + i*1.18
        B.rect(s[0], s[1], (u+3.6)/11.2, 0.92, 1.35, 2.75, mullions=1)
    B.door(s[0], s[1], (6.55+3.6)/11.2, w=0.95, h0=0.12, h1=2.3, transom=False)
    # main west gable end beside vestibule: 1 window (photo, south portion)
    wg = S(-3.6, -3.3, -3.6, 3.3)
    B.rect(wg[0], wg[1], 0.22, 0.95, 1.3, 2.55, mullions=1)
    # vestibule: boarded double window in west gable end, side door south + stoop
    vg = S(-7.6, -2.15, -7.6, 2.15)
    B.rect(vg[0], vg[1], 0.5, 1.7, 0.95, 2.45, mat="wall", mullions=1)
    vs = S(-7.6, -2.15, -3.6, -2.15)
    B.door(vs[0], vs[1], 0.78, w=0.95, h0=0.18, h1=2.3, transom=False)
    B.steps(vs[0], vs[1], 0.78, w=1.7, top=0.22, n=1)
    # concrete stoop slab in front of vestibule door (photo)
    c = T(-4.5, -2.75); g.box("trim", [c[0], 0.09, -c[1]], [2.6, 0.18, 1.1])
    # north long side: sparse windows inferred (unseen; blackboard wall logic
    # from one-room schools is NOT assumed - 3 windows, flagged inferred)
    n = S(7.6, 3.3, -3.6, 3.3)
    for u in (-1.5, 1.8, 5.0):
        B.rect(n[0], n[1], (7.6-u)/11.2, 0.92, 1.35, 2.75, mullions=1)
    # east gable end: 2 windows inferred
    eg = S(7.6, -3.3, 7.6, 3.3)
    for t in (0.3, 0.7):
        B.rect(eg[0], eg[1], t, 0.92, 1.35, 2.6, mullions=1)
    # vestibule north side small window inferred
    vn = S(-3.6, 2.15, -7.6, 2.15)
    B.rect(vn[0], vn[1], 0.5, 0.85, 1.3, 2.3, mullions=1)
    # small brick chimney near east ridge (photo)
    B.chimney(*T(5.6, 0), RIDGE-0.7, RIDGE+0.55, w=0.55, mat="accent")
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Ruffatto School", GERS, B,
      [0.42, 0.36, 0.30, 1], [0.78, 0.80, 0.82, 1], [0.25, 0.20, 0.16, 1],
      EAVE, RIDGE+0.55,
      "Manual bespoke from Historic Montana item 3555 sign text + NR facade photo (Halden 2023) viewed; NPS Text/Photos PDFs are Unknown-Asset placeholders and SHPO nomination PDF download approval timed out (not retried) - no nomination text read, flagged. 1914 one-room school moved 1918, 1919 vestibule; weathered clapboard, steep silver metal gable roofs, 5-window south band, boarded vestibule gable window, brick chimney. Main eave 3.1/ridge 6.4m by photo proportion; Overture ML height 21.1m rejected as absurd. ML footprint 15.3x6.6m overall; vestibule inset not in polygon. No generator, no photo textures.",
      texture="clapboard")
