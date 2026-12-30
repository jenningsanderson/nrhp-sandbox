#!/usr/bin/env python3
"""MANUAL bespoke: Fratt-Link House (100005777), 142 Clark Ave, Billings.
NPS Text/Photos PDFs returned 1965-byte PNG placeholder (not digitized,
2020 listing) - labeled gap. Evidence instead: Historic Montana sign text
(Queen Anne 'Free Classic' 1899, moved 1922, narrow horizontal siding and
shingles in various patterns, red brick chimneys, oculus over entry,
witch's-cap turret) + its front photo (viewed: 2.5-story white clapboard/
shingle, dark trim, left 1-story bay with hip cap + triple window above,
center pedimented porch on paired columns, oculus above, arched dormer
right, cross-gable left with paired attic windows, stone basement) +
corner photo (viewed: polygonal SE bay, side porch, witch-cap turret at
far/east end, two brick chimneys, dark steep hip roof).
Principal facade SOUTH to Clark Ave (north-side house, street in front
photo). FOOTPRINT FLAG: Overture/OSM polygon is L-shaped (SW notch,
south edge only 10.2m) inconsistent with flush bay+porch front in photos;
model regularizes main block within footprint bbox (13.0 x 14.4m + porch),
SW notch not reproduced. Heights by photo proportion (2 tall stories +
attic): eave 7.0, ridge 10.6, turret cap 11.4; Overture ML 5.31/8.04
rejected as too low, flagged.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_lib import Builder, footprint, write_model, P
import footprints
FOOTPRINTS=[
 {'gersId':'bb4ea6d7-5171-4c0b-ace5-2778a5544f66','version':2,
  'outline':[[-108.520116,45.779822],[-108.520117,45.779792],[-108.519986,45.77979],[-108.519982,45.779949],[-108.520159,45.779951],[-108.520162,45.779823],[-108.520116,45.779822]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "100005777", "bb4ea6d7-5171-4c0b-ace5-2778a5544f66"
EAVE, RIDGE = 7.0, 10.6

def build():
    pts, b = footprint(GERS); B = Builder(pts); g = B.g
    X0, X1, Y0, Y1 = -6.6, 6.4, -6.2, 8.2   # main block, front y=Y0 (south)
    faces = {"S": ([X0, Y0], [X1, Y0]), "E": ([X1, Y0], [X1, Y1]),
             "N": ([X1, Y1], [X0, Y1]), "W": ([X0, Y1], [X0, Y0])}
    for seg in faces.values():
        B.wall(seg[0], seg[1], EAVE, "wall")
        B.strip(seg[0], seg[1], 0, 0.9, "trim", 0.05)       # stone basement
        B.strip(seg[0], seg[1], 3.55, 3.75, "trim", 0.06)   # belt course
        B.strip(seg[0], seg[1], 6.75, EAVE, "trim", 0.10)   # cornice
    # steep hip roof + ridge cap
    B.hip(X0, X1, Y0, Y1, EAVE, RIDGE, 4.6, over=0.45)
    # cross-gable, front-left: gable wall on south face + roof into main hip
    B.gable(-5.9, -2.3, Y0 - 0.1, 1.5, EAVE - 0.05, 9.9, axis="y", over=0.35)
    seg = ([-5.9, Y0 - 0.12], [-2.3, Y0 - 0.12])
    B.wall(seg[0], seg[1], EAVE + 0.1, "wall", EAVE - 0.4, 0)
    for t in (0.32, 0.68):
        B.rect(seg[0], seg[1], t, 0.75, 7.35, 8.45, mullions=0)
    # arched dormer, front-right
    B.box("wall", 2.1, 4.5, Y0 - 0.55, Y0 + 1.6, EAVE - 0.3, 8.55)
    B.gable(2.1, 4.5, Y0 - 0.55, Y0 + 1.8, 8.55, 9.75, axis="y", over=0.3)
    dseg = ([2.1, Y0 - 0.58], [4.5, Y0 - 0.58])
    B.arch(dseg[0], dseg[1], 0.5, 1.35, 7.15, 8.9)
    # witch-cap turret, NE/east end (corner photo far end)
    g.cylinder("wall", [5.7, 0, -7.0], 1.18, 7.7, segments=10)
    g.cone("roof", [5.7, 7.65, -7.0], 1.52, 2.95, segments=10)
    for ang_t in (0.5,):
        B.rect([X1, 5.2], [X1, 8.2], 0.55, 0.8, 4.3, 6.1, mullions=0)
    # brick chimneys (trim material is pale; use accent-dark boxes w/ pale cap)
    for cx, cy in [(-5.2, 3.4), (3.6, 5.6)]:
        B.box("accent", cx - 0.42, cx + 0.42, cy - 0.42, cy + 0.42, 8.6, 10.85)
        B.box("trim", cx - 0.52, cx + 0.52, cy - 0.52, cy + 0.52, 10.72, 10.9)
    # --- south facade ---
    S = faces["S"]
    def at(x): return (x - X0) / (X1 - X0)
    # 1-story bay, front-left, hip cap
    B.box("wall", -6.15, -2.85, -7.55, Y0, 0.55, 3.45)
    B.hip(-6.15, -2.85, -7.55, Y0 + 0.4, 3.45, 4.05, 1.15, over=0.28)
    bay = ([-6.15, -7.55], [-2.85, -7.55])
    B.rect(bay[0], bay[1], 0.5, 1.7, 1.25, 3.1, mullions=1)
    B.rect([-6.15, Y0], [-6.15, -7.55], 0.5, 0.75, 1.25, 3.1, mullions=0)
    B.rect([-2.85, -7.55], [-2.85, Y0], 0.5, 0.75, 1.25, 3.1, mullions=0)
    # triple window above bay, single window right, oculus over entry
    for x, w in [(-5.35, 0.85), (-4.05, 1.45), (-2.75, 0.85)]:
        B.rect(S[0], S[1], at(x), w, 4.25, 6.35, mullions=0)
    B.rect(S[0], S[1], at(4.35), 1.25, 4.25, 6.35, mullions=0)
    B.disc(S[0], S[1], at(0.55), 0.85, 5.55, mat="accent", ring=True)
    B.rect(S[0], S[1], at(4.35), 1.25, 1.25, 3.15, mullions=0)  # porch-back window
    B.rect(S[0], S[1], at(-4.5), 1.3, 0.18, 0.72, mullions=1)   # basement
    # porch: deck, paired columns, railing, pedimented hip roof, steps
    B.box("trim", -2.35, 6.25, -8.65, Y0, 0.45, 0.85)
    B.box("trim", -2.35, 6.25, -8.65, -8.35, 0.85, 1.55)        # rail base front
    for cx in (-2.05, -1.55, 1.75, 2.25, 5.55, 6.0):
        B.column(cx, -8.32, 0.85, 3.75, r=0.13)
    for i in range(16):                                          # balusters right bay
        B.box("trim", 2.55 + i * 0.19, 2.63 + i * 0.19, -8.42, -8.34, 0.9, 1.5)
    B.hip(-2.35, 6.25, -8.65, Y0 + 0.3, 3.78, 4.45, 1.5, over=0.3)
    # pediment over entry (triangle + frieze on porch front)
    g.triangle("trim", P([-1.9, -8.72], 3.82), P([2.9, -8.72], 3.82), P([0.5, -8.72], 4.72))
    B.strip([-2.35, -8.65], [6.25, -8.65], 3.55, 3.82, "trim", 0.05)
    B.door(S[0], S[1], at(0.5), w=1.35, h0=0.85, h1=3.25, double=False, transom=False)
    B.steps([-2.35, -8.65], [6.25, -8.65], (0.5 + 2.35) / 8.6, w=2.2, top=0.85, n=4)
    # --- east side: polygonal bay + small side porch (corner photo) ---
    E = faces["E"]
    def ate(y): return (y - Y0) / (Y1 - Y0)
    B.box("wall", X1, X1 + 0.85, -3.6, 0.2, 0.55, 6.6)           # side bay mass
    B.hip(X1 - 0.4, X1 + 0.85, -3.6, 0.2, 6.6, 7.25, 0.9, over=0.25)
    for y in (-2.6, -0.8):
        B.rect([X1 + 0.85, -3.6], [X1 + 0.85, 0.2], (y + 3.6) / 3.8, 1.05, 4.25, 6.25, mullions=0)
        B.rect([X1 + 0.85, -3.6], [X1 + 0.85, 0.2], (y + 3.6) / 3.8, 1.05, 1.25, 3.15, mullions=0)
    B.box("trim", X1, X1 + 1.5, 1.2, 4.4, 0.45, 0.8)             # side porch deck
    for cy in (1.45, 4.15):
        B.column(X1 + 1.28, cy, 0.8, 3.55, r=0.12)
    B.hip(X1 - 0.3, X1 + 1.5, 1.2, 4.4, 3.58, 4.15, 0.85, over=0.28)
    g.triangle("trim", P([X1 + 1.62, 1.35], 3.62), P([X1 + 1.62, 4.25], 3.62), P([X1 + 1.62, 2.8], 4.35))
    B.door(E[0], E[1], ate(2.8), w=1.1, h0=0.8, h1=3.1, transom=False)
    # west + north: regular windows (unseen, inferred, labeled)
    W = faces["W"]
    for y in (-3.5, 0.5, 4.5):
        B.rect(W[0], W[1], (Y1 - y) / (Y1 - Y0), 1.05, 4.25, 6.25, mullions=0)
        B.rect(W[0], W[1], (Y1 - y) / (Y1 - Y0), 1.05, 1.25, 3.15, mullions=0)
    N = faces["N"]
    for x in (-4.2, -0.6, 2.8):
        B.rect(N[0], N[1], (X1 - x) / (X1 - X0), 1.05, 4.25, 6.25, mullions=0)
        B.rect(N[0], N[1], (X1 - x) / (X1 - X0), 1.05, 1.25, 3.15, mullions=0)
    B.door(N[0], N[1], (X1 - 0.6) / (X1 - X0), w=1.1, h0=0.6, h1=2.9, transom=False)
    return B

if __name__ == "__main__":
    B = build()
    write_model(REF, "Fratt-Link House", GERS, B,
        [0.93, 0.91, 0.85, 1], [0.16, 0.16, 0.18, 1], [0.13, 0.13, 0.14, 1],
        EAVE, 10.9,
        "Manual bespoke. NPS PDFs not digitized (placeholder); Historic Montana sign text + front/corner photos viewed. Queen Anne Free Classic: white clapboard/shingle, dark trim, bay+triple window, pedimented column porch, oculus, arched dormer, cross-gable, witch-cap turret, brick chimneys. Eave 7.0/ridge 10.6/turret 10.6/chimney 10.9 by photo proportion (Overture ML rejected, flagged). L-shaped OSM footprint regularized within bbox (flagged). No generator, no photo textures.",
        texture="clapboard")
