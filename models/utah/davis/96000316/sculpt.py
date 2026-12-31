#!/usr/bin/env python3
"""Whitaker, Thomas and Elizabeth Mills, House (168 N. Main St., Centerville).
Evidence: c.1862-66 west-facing 1.5-story stone house, symmetrical facade, side gables, moderate roof, wood lintels, plain entablature, sandstone quoins SW/NW, fanlight over front door (Colonial Revival remodel), dormers; c.1880 east ell, c.1910 brick north addition, 1950s frame NE, 1960s concrete-block SE additions. Photo p.1 viewed (west stone facade, dormers, arched entry).
MATCH: Score 35.3, 4.7 m, 391 m2, margin 14.1; accepted. Footprint merges all addition phases; model original stone block + north/east additions subset.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Rebuilt merged 391 m2 trace as phased volumes with breaks: original 1.5-story stone west block (larger dormers, arched fanlight entry, sandstone quoins), lower east ell, north brick addition in contrasting trim material, subordinate later NE/SE additions; cut dense side windows. Later-addition exact extents remain inferred within merged trace.
"""
import math, sys
from pathlib import Path
REF = "96000316"; NAME = 'Whitaker, Thomas and Elizabeth Mills, House'; GERS = "2436b8d3-28f8-444f-95d3-717dddddec10"
ANG = 0; EAVE = 4.4; TOTAL = 7.0
WALL = [0.62, 0.58, 0.52, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-111.87936073, 40.91883347)
FOOTPRINTS = [{"gersId": GERS, "version": 3, "outline": [[-111.8793654, 40.9187102], [-111.8792181, 40.9187139], [-111.8792289, 40.9189588], [-111.8794352, 40.9189536], [-111.879432, 40.9188828], [-111.879416, 40.9188832], [-111.8794142, 40.9188437], [-111.8793714, 40.9188448], [-111.8793654, 40.9187102]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000009000000f98ed08547f85bc035c0bb4b987544404863fe1b45f85bc0b870c56a98754440adcc4a4945f85bc08a2f2471a0754440e1bc93aa48f85bc04f458545a075444093c3279d48f85bc0af6d9bf39d75444011e50b5a48f85bc0036cf6f69d754440d5287f5248f85bc05cd19cab9c7544406a02fb9e47f85bc0c20cd7b49c754440f98ed08547f85bc035c0bb4b98754440", *ANCHOR)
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

A = U0 + 0.4; B = A + 9.2; C = V0 + Dp * 0.22; D = C + 11.5  # original stone block, west facade
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 4.4, 7.0, axis="v")                    # stone block, side gables
    s.band(A, B, C, D, 0, 0.55); s.band(A, B, C, D, 4.05, 4.4) # foundation + entablature
    quoins(s, A, B, C, D, 4.4)                                 # sandstone quoins
    W(s, g["W"], [0.5], 1.2, 0.2, 2.9, "arch")                 # door + arched fanlight
    W(s, g["W"], [0.18, 0.82], 1.0, 0.95, 2.55, "rect")
    W(s, g["W"], [0.18, 0.5, 0.82], 0.9, 3.1, 4.15, "rect")
    sparse(s, g, {"S": [0.3, 0.7], "N": [0.3, 0.7]})
    s.dormer(A + 0.2, C + (D - C) * 0.28, "W", 4.05, w=1.7, h=1.7, depth=2.1)
    s.dormer(A + 0.2, C + (D - C) * 0.72, "W", 4.05, w=1.7, h=1.7, depth=2.1)
    s.chimney((A + B) / 2, C + 0.7, 5.2, 7.6, 0.8); s.chimney((A + B) / 2, D - 0.7, 5.2, 7.6, 0.8)
    # c.1880 east ell, lower, phase break
    volm(s, B + 0.35, B + 6.4, C + 2.2, D - 2.2, 3.3, 5.3, axis="u")
    ge = R(B + 0.35, B + 6.4, C + 2.2, D - 2.2)
    sparse(s, ge, {"E": [0.3, 0.7], "S": [0.5], "N": [0.5]})
    # c.1910 brick north addition (trim material = brick phase vs stone wall)
    volm(s, A + 1.2, B + 3.6, D + 0.4, D + 5.6, 3.6, 5.6, axis="u", mat="trim")
    gn = R(A + 1.2, B + 3.6, D + 0.4, D + 5.6)
    sparse(s, gn, {"N": [0.25, 0.55, 0.82], "W": [0.5]})
    # 1950s/1960s subordinate additions NE + SE, flat/shed, not filling trace
    flat(s, B + 4.2, U1 - 0.4, D + 0.4, V1 - 0.4, 2.9)
    shedvol(s, B + 0.4, U1 - 0.6, V0 + 0.5, C - 0.4, 2.5, 3.3, high="N", mat="trim")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.4/total 7.0 m from Section 7 stories + photo proportions; Overture height 6.3558030128479.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
