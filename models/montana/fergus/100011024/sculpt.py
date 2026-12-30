#!/usr/bin/env python3
"""MANUAL bespoke: Manley's General Store (100011024), Garneill, 1910/11.
NPS Text+Photos PDFs = 'Unknown Asset' placeholder (not digitized, listed
2024); sculpted from Historic Montana 3703 nomination facade photo (viewed)
+ text, labeled secondary. Evidence: 1-story red-brick rectangular store,
false-front parapet with brick-triangle/dentil cornice band, chamfered
corner entrance (door+transom on chamfer, Main St corner), two large
plate-glass storefront bays with transom bands on front, tall narrow
windows on side near front, small square windows rear side, stepped
parapet descending along side to lower rear, flat/low roof behind parapet,
wooden deck porch across front, ghost sign (lettering omitted), 1947
kitchen addition at rear (wood-clad, gable peeking behind in photo).
Footprint Overture 7.5x15.2m rotated rectangle fits photo massing; front =
NNE short edge (street corner), chamfer cut into SE front corner (photo: front right, long SE side left).
Local: u along front (NW->SE az76), v depth to SSW. Front v=-7.6.
Heights: front parapet 5.8m (ML total 6.02), eave/roof 4.6m (ML 4.09 low).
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
 {'gersId':'fec2b6ee-848f-4724-aa88-24203df92dca','version':2,
  'outline':[[-109.7502117,46.7508621],[-109.7503076,46.7508456],[-109.7502586,46.7507123],[-109.7501628,46.7507289],[-109.7502117,46.7508621]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100011024", "fec2b6ee-848f-4724-aa88-24203df92dca"
A = math.radians(76); EU = (math.sin(A), math.cos(A)); EV = (math.cos(A), -math.sin(A))
def T(u, v): return [u * EU[0] + v * EV[0], u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
PARAPET = 5.8
def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    U0, U1, V0, V1 = -3.75, 3.75, -7.6, 7.6
    CH = 1.5  # chamfer leg at NW front corner (u=U0 side)
    # walls: front (from chamfer to SE corner), chamfer, NW side, SE side, rear
    front = S(U0, V0, U1 - CH, V0); cham = S(U1 - CH, V0, U1, V0 + CH)
    nw = S(U0, V1, U0, V0); se = S(U1, V0 + CH, U1, V1); rear = S(U1, V1, U0, V1)
    B.wall(front[0], front[1], PARAPET, "wall")
    B.wall(cham[0], cham[1], PARAPET, "wall")
    B.wall(nw[0], nw[1], 4.5, "wall"); B.wall(rear[0], rear[1], 4.5, "wall")
    # SE side stepped parapet: high front section, step down mid, low rear
    for (v0, v1, h) in [(V0 + CH, -2.5, 5.5), (-2.5, 1.5, 4.9), (1.5, V1, 4.5)]:
        seg = S(U1, v0, U1, v1); B.wall(seg[0], seg[1], h, "wall")
    # SE side parapet cap strip + front cornice: brick triangle/dentil band
    B.strip(front[0], front[1], 5.05, 5.45, "wall", 0.10)
    B.strip(cham[0], cham[1], 5.05, 5.45, "wall", 0.10)
    for i in range(18):  # dentil triangles approximated as small blocks
        t = (i + 0.5) / 18
        B.rect(front[0], front[1], t, 0.16, 5.12, 5.38, mat="accent", trim=False, mullions=0)
    B.strip(front[0], front[1], PARAPET - 0.12, PARAPET, "trim", 0.08)
    B.strip(cham[0], cham[1], PARAPET - 0.12, PARAPET, "trim", 0.08)
    # ghost-sign panel (blank, lettering omitted) + storefront header band
    B.rect(front[0], front[1], 0.55, 3.4, 4.45, 5.0, mat="wall", trim=False, mullions=0)
    B.strip(front[0], front[1], 3.95, 4.45, "accent", 0.06)
    # two plate-glass storefront bays with transom bands
    for t in (0.30, 0.76):
        B.rect(front[0], front[1], t, 2.15, 0.55, 3.15, mullions=2)
        B.rect(front[0], front[1], t, 2.15, 3.28, 3.90, mullions=1)
        B.rect(front[0], front[1], t, 2.3, 0.12, 0.5, mat="accent", trim=False, mullions=0)  # bulkhead
    # corner entrance on chamfer: wood door + transom
    B.door(cham[0], cham[1], 0.5, w=1.05, h0=0.35, h1=2.75, transom=True)
    # SE side (photo): tall narrow window near front, small windows rear
    def at_se(v): return (v - V0 - CH) / (V1 - V0 - CH)
    B.rect(se[0], se[1], at_se(-4.4), 0.85, 0.7, 3.3, mullions=0)
    B.rect(se[0], se[1], at_se(-4.4), 0.85, 3.45, 4.05, mullions=0)
    for v in (0.5, 3.8):
        B.rect(se[0], se[1], at_se(v), 0.7, 2.0, 3.1, mullions=0)
    # NW side: sparse small windows (unseen, inferred, labeled)
    for t in (0.25, 0.55, 0.85):
        B.rect(nw[0], nw[1], t, 0.8, 1.6, 3.0, mullions=0)
    B.rect(rear[0], rear[1], 0.35, 0.9, 1.6, 3.0, mullions=0)
    B.door(rear[0], rear[1], 0.72, w=1.0, h0=0.1, h1=2.4, transom=False)
    # low-slope roof behind parapet, sloping down to rear
    a, bb, c, d = T(U0, V0), T(U1, V0), T(U1, V1), T(U0, V1)
    g.quad("roof", P(a, 5.15), P(bb, 5.15), P(c, 4.45), P(d, 4.45), u=3, v=6, normal=[0, 1, 0])
    # 1947 kitchen addition: wood-clad gabled volume at rear, offset NW
    # (photo: gable + wood fence/shed behind NW side; footprint does not
    # include it - modeled small, flagged)
    for seg in [S(-3.4, 7.6, 0.6, 7.6), S(0.6, 7.6, 0.6, 10.6), S(0.6, 10.6, -3.4, 10.6), S(-3.4, 10.6, -3.4, 7.6)]:
        B.wall(seg[0], seg[1], 2.9, "accent")
    # gable roof over addition, ridge along v
    for (p, q, r, s) in [(T(-3.6, 7.5), T(-3.6, 10.8), T(-1.4, 10.8), T(-1.4, 7.5)),
                         (T(0.8, 10.8), T(0.8, 7.5), T(-1.4, 7.5), T(-1.4, 10.8))]:
        g.quad("roof", P(p, 2.9), P(q, 2.9), P(r, 4.1), P(s, 4.1), u=2, v=2)
    g.triangle("accent", P(T(-3.4, 10.6), 2.9), P(T(0.6, 10.6), 2.9), P(T(-1.4, 10.6), 4.1))
    # wooden deck porch across front + chamfer, rail posts/rails
    deck = [T(U0 - 0.4, V0 - 1.7), T(U1 + 0.3, V0 - 1.7), T(U1 + 0.3, V0), T(U0 - 0.4, V0)]
    g.quad("accent", P(deck[0], 0.55), P(deck[1], 0.55), P(deck[2], 0.55), P(deck[3], 0.55), u=4, v=1, normal=[0, 1, 0])
    for seg in [(deck[0], deck[1]), (deck[1], deck[2])]:
        B.wall(seg[0], seg[1], 0.55, "accent", 0, 0)
        B.strip(seg[0], seg[1], 1.35, 1.45, "accent", 0.0)
        B.strip(seg[0], seg[1], 0.95, 1.03, "accent", 0.0)
        L = math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1])
        for i in range(int(L / 1.4) + 1):
            t = i / max(1, int(L / 1.4))
            x = seg[0][0] + (seg[1][0] - seg[0][0]) * t; y = seg[0][1] + (seg[1][1] - seg[0][1]) * t
            B.column(x, y, 0.55, 1.45, r=0.06, mat="accent", square=True)
    B.steps(cham[0], cham[1], 0.5, w=1.6, top=0.55, n=2)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Manley’s General Store", GERS, B,
      [0.62, 0.30, 0.20, 1], [0.35, 0.33, 0.31, 1], [0.30, 0.16, 0.12, 1], 4.6, PARAPET,
      "Manual bespoke; NPS Text/Photos PDFs not digitized (Unknown Asset) - sculpted from Historic Montana 3703 nomination facade photo + text (secondary, labeled). Red brick 1-story store, false-front parapet 5.8m w/ brick-triangle cornice, chamfered corner entrance, 2 plate-glass storefront bays w/ transoms, stepped side parapet, wood deck, 1947 rear kitchen addition (outside footprint, flagged). Footprint 7.5x15.2m Overture. No generator, no photo textures.",
      texture="brick")
