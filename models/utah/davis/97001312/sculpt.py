#!/usr/bin/env python3
"""Duncan, John, Harriet, and Eliza Jennett, House (445 North 400 East, Centerville).
Evidence: c.1873 one-story Classical stone residence faces south below street grade, symmetrical south facade center door matching 2-over-2 windows, sandstone lintels, sandstone/granite quoins, brick chimney east roof peak, north shed/saltbox addition early with west brick chimney, uncovered concrete slab porch; stone small house + carport north are separate resources in merged trace. Photo p.1 viewed (south facade).
MATCH: Point-in-footprint score 90, 0.0 m, 277 m2; accepted. Trace merges main house + small house/carport; model main house subset only.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Shortened to main-house subset (small house/carport in trace not modelled, north remainder unfilled); north saltbox addition with west chimney, uncovered slab porch, sandstone quoins/lintels, east peak chimney seated.
"""
import math, sys
from pathlib import Path
REF = "97001312"; NAME = 'Duncan, John, Harriet, and Eliza Jennett, House'; GERS = "430d19a1-b5ab-4044-8f9b-785e8f8e441f"
ANG = 0; EAVE = 3.6; TOTAL = 5.8
WALL = [0.62, 0.58, 0.52, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-111.87334162, 40.92203522)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.873274, 40.9220458], [-111.8732663, 40.9221346], [-111.8734533, 40.9221437], [-111.8734598, 40.9220683], [-111.873426, 40.9220667], [-111.8734314, 40.9220041], [-111.8733904, 40.9220021], [-111.8733933, 40.9219678], [-111.8733062, 40.9219635], [-111.8733041, 40.9219877], [-111.8732337, 40.9219843], [-111.8732286, 40.9220435], [-111.873274, 40.9220458]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("0103000000010000000d0000009d9ca1b8e3f75bc00335c69805764440bbcc5598e3f75bc049c1ae81087644405485aba8e6f75bc031db04ce08764440bad7eec3e6f75bc0d396845506764440785e2a36e6f75bc0869d1848067644402b93d04ce6f75bc09323f83a04764440fc28d9a0e5f75bc0f22b312a04764440ea0203ade5f75bc0877b760a037644403819b03fe4f75bc0874d64e6027644409d3de136e4f75bc03a6865b103764440f7d0990fe3f75bc075f6df9403764440a4bb35fae2f75bc0a4fe7a85057644409d9ca1b8e3f75bc00335c69805764440", *ANCHOR)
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

A = CU - 5.6; B = CU + 5.6; C = V0 + 0.6; D = C + 9.0  # main house subset, south facade
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 3.6, 5.8, axis="u")
    s.band(A, B, C, D, 0, 0.55); s.band(A, B, C, D, 3.3, 3.6)
    quoins(s, A, B, C, D, 3.6)                                 # sandstone/granite quoins
    W(s, g["S"], [0.5], 1.15, 0.2, 2.6, "door")
    W(s, g["S"], [0.17, 0.83], 1.05, 0.95, 2.55, "rect")       # symmetrical facade
    for t in (0.17, 0.5, 0.83): s.win(g["S"], t, 1.3, 2.62, 2.85, "rect", mat="trim")  # lintels
    sparse(s, g, {"E": [0.35, 0.7], "W": [0.35, 0.7]})
    s.chimney(B - 0.65, (C + D) / 2, 4.3, 6.45, 0.8)           # east roof-peak chimney, seated
    # uncovered concrete slab porch
    s.box(A + 1.2, B - 1.2, C - 1.9, C + 0.05, 0, 0.42, "trim")
    s.steps(((CU - 0.95, C - 1.9), (CU + 0.95, C - 1.9)), 0.5, w=1.8, top=0.42, n=2)
    # early north saltbox/shed addition: long slope down to north, west chimney
    shedvol(s, A + 0.7, B - 0.7, D - 0.05, D + 3.7, 2.45, 4.2, high="S")
    ga = R(A + 0.7, B - 0.7, D - 0.05, D + 3.7)
    sparse(s, ga, {"N": [0.3, 0.7], "E": [0.5]})
    s.chimney(A + 1.15, D + 2.2, 2.2, 4.9, 0.8, mat="accent")  # west brick chimney, seated in slope
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.6/total 5.8 m from Section 7 stories + photo proportions; Overture height 4.892913818359375.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
