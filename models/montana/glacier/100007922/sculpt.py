#!/usr/bin/env python3
"""MANUAL bespoke: River View Dairy Barn (100007922), Cut Bank vicinity, listed 2022-07-07.
NPS Text/Photos PDFs return 'Unknown Asset' PNG placeholder (checked
2026-12-17 sequentially, 2s pauses). Montana SHPO ArcGIS layer links a final
nomination PDF, but its download approval timed out 2026-12-17 and was NOT
retried; sculpted instead from the SHPO NR-map photograph (24GL1766.PNG,
viewed) + Overture footprint. Photo evidence: large red-painted wood barn,
steep gambrel roof in weathered wood shingles, small louvered cupola/
ventilator with pyramidal cap near ridge, cross-gable hay dormer centred on
the long side with paired vertical-board hay doors in its gable, small
square windows low on the long side (3 visible), gable end with door +
small windows at two levels, white corner boards/trim, stone/concrete base
partly buried in slope. Footprint ML rectangle 13.7x17.0m, long axis ~N-S;
principal long side taken as EAST (toward Cut Bank/Corrigeux Rd) - photo
compass orientation unverified, flagged. Heights by photo proportion:
eave 4.3m, gambrel ridge 8.9m, cupola top 10.3m; manifest area-default
5.0/7.68m rejected as too low for gambrel + hay loft (flagged).
Local: u along long axis S->N, v across W->E. u[-8.5,8.5], v[-6.85,6.85]."""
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
 {'gersId':'1bdded14-def9-4548-b683-871088d3dca7','version':4,
  'outline':[[-112.3480677,48.6439723],[-112.3478867,48.6439754],[-112.3478926,48.6441259],[-112.3480736,48.6441229],[-112.3480677,48.6439723]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100007922", "1bdded14-def9-4548-b683-871088d3dca7"
EU = (0.02, 1.0); EV = (1.0, -0.02)   # u ~ north, v ~ east (footprint tilt)
def T(u, v): return [u*EU[0] + v*EV[0], u*EU[1] + v*EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
EAVE, RIDGE, CUPOLA = 4.3, 8.9, 10.3
U0, U1, V0, V1 = -8.5, 8.5, -6.85, 6.85
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    faces = {"east": S(U0, V1, U1, V1), "north": S(U1, V1, U1, V0),
             "west": S(U1, V0, U0, V0), "south": S(U0, V0, U0, V1)}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall", 0, 0)
        B.strip(seg[0], seg[1], 0, 0.5, "trim", 0.05)       # base
        B.strip(seg[0], seg[1], EAVE-0.18, EAVE, "trim", 0.07)  # eave trim
    # white corner boards
    for u, v in [(U0, V0), (U0, V1), (U1, V0), (U1, V1)]:
        c = T(u, v); g.box("trim", [c[0], EAVE/2, -c[1]], [0.28, EAVE, 0.28])
    # gambrel roof: lower steep slope + upper shallow slope, both sides,
    # gambrel gable ends in wall material
    ov = 0.35
    prof = [(V1+ov, EAVE), (3.4, 7.35), (0.0, RIDGE)]       # v,h east profile
    for sgn in (1, -1):
        for (va, ha), (vb, hb) in zip(prof, prof[1:]):
            B.roof_quad("roof", (T(U0-ov, sgn*va), ha), (T(U1+ov, sgn*va), ha),
                        (T(U1+ov, sgn*vb), hb), (T(U0-ov, sgn*vb), hb))
    for u in (U0, U1):  # gambrel gable infill
        outline = [(-V1, EAVE), (-3.4, 7.35), (0, RIDGE), (3.4, 7.35), (V1, EAVE)]
        cen = T(u, 0)
        for (va, ha), (vb, hb) in zip(outline, outline[1:]):
            g.triangle("wall", P(cen, EAVE), P(T(u, va), ha), P(T(u, vb), hb))
    # ridge cap
    a, bb = T(U0-ov, 0), T(U1+ov, 0)
    g.box("roof", [(a[0]+bb[0])/2, RIDGE+0.05, -(a[1]+bb[1])/2], [0.3, 0.12, 17.7])
    # cross-gable hay dormer, east long side centre (photo): gable faces east,
    # paired hay doors, cheeks in wall, roof shingle
    du0, du1, dv, deave, dridge = -2.1, 2.1, V1+0.9, 6.5, 8.2
    for seg in [S(du0, 4.6, du0, dv), S(du1, dv, du1, 4.6)]:   # cheeks
        B.wall(seg[0], seg[1], deave, "wall", EAVE-0.4, 0)
    front = S(du0, dv, du1, dv)
    B.wall(front[0], front[1], deave, "wall", EAVE-0.4, 0)
    g.triangle("wall", P(T(du0, dv), deave), P(T(du1, dv), deave), P(T(0, dv), dridge))
    for sgn in (-1, 1):  # dormer roof slopes, ridge running back (west) into gambrel
        B.roof_quad("roof", (T(sgn*2.45, dv+0.3), deave-0.05), (T(sgn*2.45, 4.3), deave+0.55),
                    (T(0, 4.3), dridge+0.35), (T(0, dv+0.3), dridge+0.05))
    # paired hay doors with X-brace suggestion (trim diagonals omitted: frames)
    for t in (0.32, 0.68):
        B.rect(front[0], front[1], t, 1.45, 4.3, 6.95, mat="accent", mullions=0)
    B.strip(front[0], front[1], 6.95, 7.1, "trim", 0.09)
    # cupola/ventilator near south-of-centre ridge (photo): louvered box + pyramid cap
    c = T(-2.6, 0)
    g.box("wall", [c[0], RIDGE+0.55, -c[1]], [1.15, 1.15, 1.15])
    for ang in range(4):
        dx, dy = [(0.6, 0), (-0.6, 0), (0, 0.6), (0, -0.6)][ang]
        g.box("accent", [c[0]+dx, RIDGE+0.55, -(c[1]+dy)], [0.08 if dx else 0.85, 0.8, 0.85 if dx else 0.08])
    g.cone("roof", [c[0], CUPOLA-0.35, -c[1]], 1.05, 0.75, segments=4)
    g.box("trim", [c[0], RIDGE+1.16, -c[1]], [1.45, 0.12, 1.45])
    # east long side: 3 small square windows low (photo) + pedestrian door south
    e = faces["east"]
    for u in (-5.6, -1.8, 3.4):
        B.rect(e[0], e[1], (u-U0)/17, 0.95, 1.55, 2.5, mullions=1)
    B.rect(e[0], e[1], (6.6-U0)/17, 0.95, 1.55, 2.5, mullions=1)
    B.door(e[0], e[1], (-7.3-U0)/17, w=1.05, h0=0.1, h1=2.3, transom=False)
    # south gable end (photo left): door + windows two levels, loft window in gambrel
    s = faces["south"]
    def atv(v): return (v-V0)/13.7
    B.door(s[0], s[1], atv(-2.2), w=1.1, h0=0.1, h1=2.35, transom=False)
    for v in (1.8, 4.6):
        B.rect(s[0], s[1], atv(v), 0.9, 1.6, 2.55, mullions=1)
    B.rect(s[0], s[1], atv(-4.4), 0.85, 2.5, 3.4, mullions=0)
    B.rect(s[0], s[1], atv(0), 0.95, 5.6, 6.7, mullions=1)   # loft window
    # west long side + north gable: sparse small windows inferred (unseen)
    w = faces["west"]
    for u in (-5.0, 0.0, 5.0):
        B.rect(w[0], w[1], (U1-u)/17, 0.95, 1.55, 2.5, mullions=1)
    B.door(w[0], w[1], (U1-7.2)/17, w=1.05, h0=0.1, h1=2.3, transom=False)
    n = faces["north"]
    B.rect(n[0], n[1], atv(0), 0.95, 5.6, 6.7, mullions=1)
    for v in (-2.6, 2.6):
        B.rect(n[0], n[1], atv(v), 0.9, 1.6, 2.55, mullions=1)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "River View Dairy Barn", GERS, B,
      [0.52, 0.20, 0.16, 1], [0.45, 0.42, 0.38, 1], [0.30, 0.16, 0.12, 1],
      EAVE, CUPOLA,
      "Manual bespoke from Montana SHPO NR-map photo 24GL1766 viewed + Overture ML footprint 13.7x17.0m; NPS Text/Photos PDFs are Unknown-Asset placeholders and SHPO nomination PDF download approval timed out (not retried) - no nomination text read, flagged. Red gambrel dairy barn, shingle gambrel, cross-gable hay dormer with paired hay doors on east long side (compass orientation inferred), louvered cupola, white corner boards. Eave 4.3/ridge 8.9/cupola 10.3m by photo proportion; manifest area-default 5.0/7.68m rejected. No generator, no photo textures.",
      texture="clapboard")
