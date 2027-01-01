#!/usr/bin/env python3
"""Walton, Franklin and Amelia, House (98 West 280 South, Centerville).
Evidence: 1916 Prairie School bungalow: brick stretcher walls raked joints, projecting brick course halfway separating stucco upper walls, cove molding, large front porch two battered columns + lower west porch, three multi-light French doors porch to living room, Prairie casement windows (32, mostly 22x49.5 in), plastered eaves, hip roof aluminum shingles, two chimneys, 1500 sq ft main floor. Photo p.1 viewed (porch, battered piers, hip roof).
MATCH: REASSIGNED identity_held: nearest 19.4 m/134 m2 wide-shallow trace north rejected (garage/neighbour form); this 120 m2 footprint 22.4 m east matches 1500 sq ft main floor and house proportions, accepted assumptively.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Battered porch piers (tapered stacks), two-tone walls (brick lower, stucco upper in trim above projecting course), three French doors to porch, Prairie casement rhythm grouped, lower west porch, chimneys seated through hip slope; identity remains HELD.
"""
import math, sys
from pathlib import Path
REF = "97001323"; NAME = 'Walton, Franklin and Amelia, House'; GERS = "184a22c2-e27d-42fb-9644-0e6261f292c9"
ANG = 0; EAVE = 3.6; TOTAL = 5.8
WALL = [0.56, 0.3, 0.22, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.8810114, 40.91477798)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8809667, 40.9148234], [-111.8810819, 40.9148213], [-111.8810785, 40.9147099], [-111.8809632, 40.9147119], [-111.8809667, 40.9148234]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000050000005d5727c261f85bc0ca4ee4ee187544403e6656a563f85bc0949746dd187544405cad139763f85bc0e9e9c83615754440b03e79b361f85bc08ae18f47157544405d5727c261f85bc0ca4ee4ee18754440", *ANCHOR)
T, _th = uv_transform(ANG)
_loc = [(x * math.cos(_th) + y * math.sin(_th), -x * math.sin(_th) + y * math.cos(_th))
        for x, y in PTS]
U0 = min(p[0] for p in _loc); U1 = max(p[0] for p in _loc)
V0 = min(p[1] for p in _loc); V1 = max(p[1] for p in _loc)
CU = (U0 + U1) / 2; CV = (V0 + V1) / 2; Wd = U1 - U0; Dp = V1 - V0

def R(a, b, c, d):
    return {"S": ((a, c), (b, c)), "N": ((b, d), (a, d)),
             "E": ((b, c), (b, d)), "W": ((a, d), (a, c))}
def W(s, seg, ts, w, h0, h1, kind="rect"):
    for t in ts: s.win(seg, t, w, h0, h1, kind)
def vol(s, a, b, c, d, eave, ridge=None, axis="u", hip=False, inset=2.6, over=0.35):
    s.walls(a, b, c, d, 0, eave)
    if ridge:
        if hip: s.roof_hip(a, b, c, d, eave, ridge, inset, over=over)
        else: s.roof_gable(a, b, c, d, eave, ridge, axis=axis, over=over)
def flat(s, a, b, c, d, h):
    s.walls(a, b, c, d, 0, h)
    s.box(a - 0.12, b + 0.12, c - 0.12, d + 0.12, h - 0.28, h, "roof")
    s.band(a, b, c, d, h - 0.55, h, off=0.1)
def porch(s, a, b, c, d, deck, roofh, edge, cols, hip=True):
    s.box(a, b, c, d, 0, deck, "trim")
    for i in range(cols):
        t = i / max(1, cols - 1)
        u = a + 0.3 + (b - a - 0.6) * t; v = c + 0.3 + (d - c - 0.6) * t
        if edge == "S": s.column(u, c + 0.28, deck, roofh - 0.32, 0.11)
        elif edge == "N": s.column(u, d - 0.28, deck, roofh - 0.32, 0.11)
        elif edge == "W": s.column(a + 0.28, v, deck, roofh - 0.32, 0.11)
        else: s.column(b - 0.28, v, deck, roofh - 0.32, 0.11)
    if hip: s.roof_hip(a, b, c, d, roofh - 0.32, roofh + 0.55,
                       min(1.3, abs(b - a) / 3, abs(d - c) / 1.6), over=0.3)
    else: s.roof_gable(a, b, c, d, roofh - 0.32, roofh + 0.75, axis=("u" if edge in "EW" else "v"), over=0.3)

def new_sculptor():
    if not getattr(Builder, "_ut15_panelized", False):
        install_panelization(Builder, [True, 2.4]); Builder._ut15_panelized = True
    return UVSculptor(PTS, T, _th, gable_panel_step=2.2)


# --- stage-5 primitives (explicit values at call sites; no massing choices here) ---
def volm(s, a, b, c, d, eave, ridge=None, axis="u", hip=False, inset=2.6,
         mat="wall", gable=None, over=0.35, h0=0.0):
    s.walls(a, b, c, d, h0, eave, mat)
    if ridge:
        if hip: s.roof_hip(a, b, c, d, eave, ridge, inset, over=over)
        else: s.roof_gable(a, b, c, d, eave, ridge, axis=axis, over=over,
                            gable=gable or mat)
def shedvol(s, a, b, c, d, hlo, hhi, high="N", mat="wall"):
    s.walls(a, b, c, d, 0, hlo, mat)
    if high == "N": s.roof_shed_v(a, b, c, d, hlo, hhi)
    elif high == "S": s.roof_shed_v(a, b, c, d, hhi, hlo)
    elif high == "E": s.roof_shed_u(a, b, c, d, hlo, hhi)
    else: s.roof_shed_u(a, b, c, d, hhi, hlo)
def quoins(s, a, b, c, d, h, mat="trim", w=0.34):
    for u, v in [(a, c), (a, d), (b, c), (b, d)]:
        z = 0.0
        while z < h - 0.01:
            s.box(u - w/2, u + w/2, v - w/2, v + w/2, z, min(h, z + 0.42), mat)
            z += 0.84
def pier(s, u, v, h0, h1, w=0.5, mat="wall"):
    s.box(u - w/2, u + w/2, v - w/2, v + w/2, h0, h1, mat)
    s.box(u - w/2 - 0.07, u + w/2 + 0.07, v - w/2 - 0.07, v + w/2 + 0.07,
          h1 - 0.16, h1, "trim")
def battered(s, u, v, h0, h1, w0=0.95, w1=0.55, mat="wall"):
    n = 5
    for i in range(n):
        w = w0 + (w1 - w0) * i / (n - 1)
        s.box(u - w/2, u + w/2, v - w/2, v + w/2,
              h0 + (h1 - h0) * i / n, h0 + (h1 - h0) * (i + 1) / n, mat)
def porch2(s, a, b, c, d, deck, roofh, edge, cols, r=0.16, roof="hip",
           rail=True, square=False, mat="trim"):
    s.box(a, b, c, d, 0, deck, "trim")
    pts = []
    for i in range(cols):
        t = 0.5 if cols == 1 else i / (cols - 1)
        u = a + 0.35 + (b - a - 0.7) * t; v = c + 0.35 + (d - c - 0.7) * t
        if edge == "S": u, v = u, c + 0.32
        elif edge == "N": u, v = u, d - 0.32
        elif edge == "W": u, v = a + 0.32, v
        else: u, v = b - 0.32, v
        pts.append((u, v))
        if square: pier(s, u, v, deck, roofh - 0.3, w=r * 2.6, mat=mat)
        else:
            s.column(u, v, deck, roofh - 0.3, r, mat)
            s.box(u - r - 0.05, u + r + 0.05, v - r - 0.05, v + r + 0.05,
                  roofh - 0.48, roofh - 0.3, mat)
    if rail and cols > 1:
        for p, q in zip(pts, pts[1:]):
            s.rail((p, q), deck + 0.05, deck + 0.85, n=7)
    # entablature beam along outer edge
    if edge == "S": s.box(a, b, c + 0.12, c + 0.52, roofh - 0.34, roofh - 0.08, mat)
    elif edge == "N": s.box(a, b, d - 0.52, d - 0.12, roofh - 0.34, roofh - 0.08, mat)
    elif edge == "W": s.box(a + 0.12, a + 0.52, c, d, roofh - 0.34, roofh - 0.08, mat)
    else: s.box(b - 0.52, b - 0.12, c, d, roofh - 0.34, roofh - 0.08, mat)
    if roof == "hip":
        s.roof_hip(a, b, c, d, roofh - 0.1, roofh + 0.62,
                   min(1.4, abs(b - a) / 3, abs(d - c) / 1.5), over=0.3)
    elif roof == "gable":
        s.roof_gable(a, b, c, d, roofh - 0.1, roofh + 0.8,
                     axis=("u" if edge in "EW" else "v"), over=0.3)
    elif roof == "shed":
        if edge == "S": s.roof_shed_v(a, b, c, d, roofh - 0.55, roofh + 0.25)
        elif edge == "N": s.roof_shed_v(a, b, c, d, roofh + 0.25, roofh - 0.55)
        elif edge == "W": s.roof_shed_u(a, b, c, d, roofh - 0.55, roofh + 0.25)
        else: s.roof_shed_u(a, b, c, d, roofh + 0.25, roofh - 0.55)
    elif roof == "flat":
        s.box(a - 0.12, b + 0.12, c - 0.12, d + 0.12, roofh - 0.22, roofh, "roof")
def bay(s, pts, h, mat="wall"):
    s.prism(pts, 0, h, mat, cap="roof")
    s.prism(pts, h - 0.3, h, "trim")
def palladian(s, seg, t, w, h0, h1):
    s.win(seg, t, w * 0.42, h0, h1, "arch")
    s.win(seg, t - w * 0.36, w * 0.24, h0 + 0.15, h1 - 0.35, "rect")
    s.win(seg, t + w * 0.36, w * 0.24, h0 + 0.15, h1 - 0.35, "rect")
def sparse(s, g, sides, h0=0.95, h1=2.45, kind="rect"):
    for side, ts in sides.items(): W(s, g[side], ts, 0.95, h0, h1, kind)

A = U0 + 0.4; B = U1 - 0.4; C = V0 + 0.4; D = V1 - 0.4
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 1.85, None)                            # brick lower walls
    s.walls(A, B, C, D, 1.85, 3.6, "trim")                     # stucco upper walls
    s.band(A, B, C, D, 1.72, 1.98, mat="wall", off=0.12)       # projecting brick course
    s.band(A, B, C, D, 3.32, 3.6, mat="trim", off=0.14)        # cove molding / plastered eaves
    s.band(A, B, C, D, 0, 0.5, mat="trim")
    s.roof_hip(A, B, C, D, 3.6, 5.9, 3.0, over=0.55)           # low hip, wide eaves
    for t in (0.3, 0.5, 0.7):
        W(s, g["S"], [t], 1.45, 0.2, 2.75, "door")             # three French doors
    W(s, g["S"], [0.1, 0.9], 1.15, 1.0, 2.7, "rect")           # Prairie casements
    for side in ("E", "W"):
        W(s, g[side], [0.28, 0.5, 0.72], 0.85, 1.05, 2.7, "rect")
    sparse(s, g, {"N": [0.25, 0.5, 0.75]})
    # large front porch on two battered piers + rail
    s.box(A + 0.6, B - 0.6, C - 2.5, C + 0.05, 0, 0.55, "trim")
    battered(s, A + 1.35, C - 2.05, 0.55, 3.25, w0=1.05, w1=0.6, mat="wall")
    battered(s, B - 1.35, C - 2.05, 0.55, 3.25, w0=1.05, w1=0.6, mat="wall")
    s.box(A + 0.6, B - 0.6, C - 2.45, C - 1.65, 3.05, 3.35, "trim")
    s.roof_hip(A + 0.5, B - 0.5, C - 2.6, C + 0.15, 3.35, 4.25, 1.5, over=0.3)
    s.rail(((A + 1.9, C - 2.05), (B - 1.9, C - 2.05)), 0.6, 1.45, n=11)
    s.steps(((CU - 1.0, C - 2.5), (CU + 1.0, C - 2.5)), 0.5, w=1.9, top=0.55, n=3)
    # lower west porch, battered pier
    porch2(s, A - 2.0, A + 0.05, C + 1.0, CV + 1.2, 0.5, 2.95, "W", 2, r=0.34, roof="hip", square=True)
    s.chimney(CU + 1.8, CV, 4.6, 6.55, 0.9)                    # seated through hip slope
    s.chimney(B - 1.7, D - 1.7, 4.2, 6.3, 0.85)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.6/total 5.8 m from Section 7 stories + photo proportions; Overture height 4.697115421295166.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
