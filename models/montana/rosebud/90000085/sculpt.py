#!/usr/bin/env python3
"""MANUAL bespoke: Blue Front Rooming House (90000085), 1912, Forsyth.
Read nomination S7 + Photos p.1 (caption p.2, view looking north).
Evidence: two-story commercial 25ft wide x 40ft deep; street facade
commercial light-colored brick, remaining walls red brick, west wall recent
stucco, east wall abuts adjoining Carolan-Murray Motors (1947); side walls
stepped parapets; concrete sills, flat brick soldier-course lintels;
bracketed wooden cornice + centered pediment dated 1912; shed roof sloping
to rear, built-up roofing; central red brick chimney; concrete foundation;
south facade 1/1 double-hung windows, main entry centered, paneled wood door
(five horizontal panels) under wood transom; east/west walls devoid of
fenestration; north wall only a blocked wood doorway; exterior wood dark
brown (bright 'Blue Front' trim paint earlier, per S8). Photo p.1 straight-on:
3 upper windows, ground single window W, centre door, paired windows E,
small star/diamond ornament above door, pediment w/ finials + '1912',
1-story white adjoining building at E(right) is NOT subject.
FOOTPRINT FLAG (MAJOR): Overture polygon named 'Clark Hardware' is merged
with adjoining buildings (23.4x31.1m bbox). Its SE front edge
(5.32,-15.56)-(11.70,-11.61) is 7.5m = 25ft facade; model is 7.62x12.19m
(25x40ft) extending NW from that edge, rest of polygon left empty.
Heights: ML 3.48m is the 1-story neighbour, rejected; cornice 7.6m,
pediment 8.35m by photo proportion vs 7.62m width.
Local: u W->E across facade, v S->N depth (NW in plan). Origin front W corner.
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
 {'gersId':'7b52a396-6a75-4d86-9262-13902c154a00','version':2,
  'outline':[[-106.6756504,46.2671375],[-106.6758715,46.2673833],[-106.6759544,46.2673476],[-106.6758125,46.2671898],[-106.6757333,46.2671018],[-106.6756504,46.2671375]]},
]
footprints.use(FOOTPRINTS)
REF, GERS = "90000085", "7b52a396-6a75-4d86-9262-13902c154a00"
EU = (0.851, 0.527); EV = (-0.527, 0.851); ORIGIN = (5.32, -15.56)
def T(u, v): return [ORIGIN[0] + u * EU[0] + v * EV[0], ORIGIN[1] + u * EU[1] + v * EV[1]]
def S(u0, v0, u1, v1): return T(u0, v0), T(u1, v1)
W, D, COR = 7.62, 12.19, 7.6
def build():
    pts, b = footprint(GERS); B = Builder(pts); B.c = T(W / 2, D / 2); g = B.g
    def poly_uv(mat, lst):
        p3 = [P(T(u, v), h) for u, v, h in lst]
        for i in range(1, len(p3) - 1):
            g.triangle(mat, p3[0], p3[i], p3[i + 1])
    def rq(mat, a, b_, c, d):
        g.quad(mat, P(T(a[0], a[1]), a[2]), P(T(b_[0], b_[1]), b_[2]),
               P(T(c[0], c[1]), c[2]), P(T(d[0], d[1]), d[2]), u=4, v=2)
    front = S(0, 0, W, 0); west = S(0, D, 0, 0); east = S(W, 0, W, D); rear = S(W, D, 0, D)
    # red brick side/rear walls; west stucco overlay panel
    for seg in (west, east, rear):
        B.wall(seg[0], seg[1], 6.7, "wall", 0, 0)
    B.wall(west[0], west[1], 6.7, "trim", 0, 0.04)
    # stepped parapets on side walls (profile polygons, front high -> rear low)
    for u in (0, W):
        for v0, v1, hh in [(0, 3.2, COR), (3.2, 6.8, 7.25), (6.8, D, 6.95)]:
            seg = S(u, v0, u, v1); B.strip(seg[0], seg[1], 6.7, hh, "wall", 0)
    # shed roof sloping to rear
    rq("roof", (0, 0, 7.45), (W, 0, 7.45), (W, D, 6.7), (0, D, 6.7))
    # light-colored brick street facade panel over red brick
    B.wall(front[0], front[1], COR, "wall", 0, 0)
    B.wall(front[0], front[1], COR, "trim", 0, 0.05)
    B.strip(front[0], front[1], 0, 0.32, "trim", 0.08)  # concrete foundation band
    def win(u, w, h0, h1):
        # dark wood frame + soldier-course lintel + concrete sill on light facade
        B.poly(front[0], front[1], u / W, w + 0.22, [(-.5, h0 - .08), (.5, h0 - .08),
               (.5, h1 + .1), (-.5, h1 + .1)], "accent", 0.09)
        B.rect(front[0], front[1], u / W, w, h0, h1, trim=False, mullions=0)
        B.poly(front[0], front[1], u / W, w + 0.34, [(-.5, h1 + .12), (.5, h1 + .12),
               (.5, h1 + .34), (-.5, h1 + .34)], "wall", 0.1)   # soldier lintel (red)
        for k in range(7):
            uu = u - w / 2 + (k + 0.5) * w / 7
            B.poly(front[0], front[1], uu / W, 0.05, [(-.5, h1 + .12), (.5, h1 + .12),
                   (.5, h1 + .34), (-.5, h1 + .34)], "accent", 0.11)
        B.poly(front[0], front[1], u / W, w + 0.3, [(-.5, h0 - .2), (.5, h0 - .2),
               (.5, h0 - .06), (-.5, h0 - .06)], "trim", 0.12)  # concrete sill
    for u in (1.65, 3.81, 5.95):
        win(u, 0.76, 4.65, 6.6)
    win(1.55, 0.74, 1.15, 3.0)
    win(5.2, 0.72, 1.15, 3.0); win(6.3, 0.72, 1.15, 3.0)  # paired E windows
    # centre paneled door (5 horizontal panels) + transom
    B.poly(front[0], front[1], 3.81 / W, 1.22, [(-.5, 0), (.5, 0), (.5, 3.62), (-.5, 3.62)], "accent", 0.09)
    B.poly(front[0], front[1], 3.81 / W, 1.0, [(-.5, 0.05), (.5, 0.05), (.5, 2.95), (-.5, 2.95)], "accent", 0.11)
    for h in (0.62, 1.2, 1.78, 2.36):
        B.poly(front[0], front[1], 3.81 / W, 0.92, [(-.5, h), (.5, h), (.5, h + .07), (-.5, h + .07)], "trim", 0.13)
    B.rect(front[0], front[1], 3.81 / W, 1.0, 3.05, 3.55, trim=False, mullions=0)
    # star/diamond ornament above door (photo)
    B.poly(front[0], front[1], 3.81 / W, 0.42, [(0, 3.78), (.5, 4.02), (0, 4.26), (-.5, 4.02)], "accent", 0.1)
    # bracketed wooden cornice (dark brown) + brackets
    B.strip(front[0], front[1], 7.12, 7.32, "accent", 0.16)
    B.strip(front[0], front[1], 7.32, COR, "accent", 0.34)
    for i in range(13):
        u = 0.35 + i * (W - 0.7) / 12
        B.poly(front[0], front[1], u / W, 0.17, [(-.5, 6.98), (.5, 6.98), (.5, 7.32), (-.5, 7.32)], "accent", 0.2)
    # centred pediment dated 1912, with finials
    poly_uv("accent", [(2.55, -0.3, COR), (5.07, -0.3, COR), (4.85, -0.3, 8.05),
                       (4.35, -0.3, 8.32), (3.27, -0.3, 8.32), (2.77, -0.3, 8.05)])
    poly_uv("trim", [(3.05, -0.34, 7.78), (4.57, -0.34, 7.78), (4.57, -0.34, 8.14), (3.05, -0.34, 8.14)])
    for i, u in enumerate((3.32, 3.68, 4.02, 4.34)):  # '1912' digit blocks
        B.poly(front[0], front[1], u / W, 0.13, [(-.5, 7.86), (.5, 7.86), (.5, 8.06), (-.5, 8.06)], "accent", 0.36)
    for u in (2.72, 4.9):
        c = T(u, -0.3); g.sphere("accent", [c[0], 8.28, -c[1]], 0.13)
        g.cylinder("accent", [c[0], 8.02, -c[1]], 0.06, 0.22, segments=8)
    # central red brick chimney
    B.chimney(*T(W / 2, D / 2), 6.9, 8.55, w=0.75, mat="wall")
    # rear blocked doorway only; sides blank per text
    B.poly(rear[0], rear[1], 0.5, 1.05, [(-.5, 0.05), (.5, 0.05), (.5, 2.5), (-.5, 2.5)], "trim", 0.06)
    B.poly(rear[0], rear[1], 0.5, 0.88, [(-.5, 0.12), (.5, 0.12), (.5, 2.38), (-.5, 2.38)], "accent", 0.08)
    return B
if __name__ == "__main__":
    B = build()
    write_model(REF, "Blue Front Rooming House", GERS, B,
      [0.58, 0.32, 0.24, 1], [0.34, 0.32, 0.30, 1], [0.20, 0.14, 0.10, 1], COR, 8.55,
      "Manual bespoke from S7+Photos p.1 viewed. 25x40ft 2-story, light brick facade/red brick sides/stucco west, stepped side parapets, shed roof to rear, bracketed dark cornice + centred 1912 pediment, 3 upper + single/paired ground windows, centre paneled door, central chimney, blank sides, blocked rear door. Footprint merged Clark Hardware polygon: model extends NW from 7.5m SE front edge (major mismatch flagged); ML height 3.48m rejected (neighbour), cornice 7.6m by photo. No generator, no photo textures.",
      texture="brick")
