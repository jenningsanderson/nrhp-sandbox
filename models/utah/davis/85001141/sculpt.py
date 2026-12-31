#!/usr/bin/env python3
"""Haight, Hector C., House (208 N. Main St., Farmington).
Evidence: c.1857 two-story adobe double-cell house facing west + c.1870 two-story rear wing perpendicular, 6-over-6 windows, two doors each floor flanked by windows, two-story full-width front porch shed roof from main roofline with paired columns/decorative panels/balustrades (rebuilt 1984), two-story porch south side of rear wing, aluminum siding over adobe (white clapboard appearance), c.1970 one-story north addition/garage. Photos: p.1 interior door to porch; exterior form from Section 7 (inference labelled).
MATCH: Score 39.6, 0.4 m, 293 m2, margin 11.8; accepted. Footprint merges house+rear wing+north addition; model main block + rear wing subset, does not fill whole trace.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Built signature two-story full-width west porch as a volume: paired columns both levels, balustrade rails, decorative panels, shed roof from main roofline; two doors per floor explicit; rear wing and one-story north addition separated with phase breaks; cut dense side windows.
"""
import math, sys
from pathlib import Path
REF = "85001141"; NAME = 'Haight, Hector C., House'; GERS = "1b0487d3-3811-4b8a-af89-1b3a2c196b7e"
ANG = 0; EAVE = 6.0; TOTAL = 8.4
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "siding"
ANCHOR = (-111.88724301, 40.9840489)
FOOTPRINTS = [{"gersId": GERS, "version": 3, "outline": [[-111.8872957, 40.9841425], [-111.8872978, 40.9840341], [-111.8873273, 40.9840344], [-111.8873293, 40.9839352], [-111.8871215, 40.9839329], [-111.8871194, 40.9840381], [-111.8872012, 40.984039], [-111.8871992, 40.9841414], [-111.8872957, 40.9841425]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000090000006958e773c9f85bc0450da661f87d44400434b67cc9f85bc00cd352d4f47d4440459671f8c9f85bc0ca11d7d6f47d44401612d500caf85bc00db1b096f17d444006854199c6f85bc0ae7a6583f17d44406ba97290c6f85bc04dc2e0f5f47d444035be8ae7c7f85bc0897e6dfdf47d4440644227dfc7f85bc0e0d16b58f87d44406958e773c9f85bc0450da661f87d4440", *ANCHOR)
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

A = U0 + 0.4; B = A + 10.5; C = V0 + Dp * 0.18; D = C + 13.5  # main adobe block, west front
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 6.0, 8.4, axis="v")
    s.band(A, B, C, D, 0, 0.55); s.band(A, B, C, D, 5.65, 6.0)
    for t in (0.32, 0.68):
        W(s, g["W"], [t], 1.1, 0.25, 2.55, "door")             # two doors, ground floor
        W(s, g["W"], [t], 1.05, 3.45, 5.6, "door")             # two doors, upper floor to porch
    W(s, g["W"], [0.1, 0.5, 0.9], 1.0, 0.95, 2.55, "rect")
    W(s, g["W"], [0.1, 0.5, 0.9], 1.0, 3.8, 5.4, "rect")
    sparse(s, g, {"S": [0.3, 0.7], "N": [0.3, 0.7]})
    sparse(s, g, {"S": [0.3, 0.7], "N": [0.3, 0.7]}, h0=3.8, h1=5.35)
    s.chimney((A + B) / 2, C + 0.8, 6.8, 9.0, 0.8); s.chimney((A + B) / 2, D - 0.8, 6.8, 9.0, 0.8)
    # two-story full-width porch: paired columns, panels, balustrades, shed roof
    pa, pb = A - 2.3, A + 0.05
    s.box(pa, pb, C, D, 0, 0.55, "trim")                       # ground deck
    s.box(pa, pb, C, D, 3.05, 3.32, "trim")                    # upper deck / panel band
    bays = [C + 0.45 + (D - C - 0.9) * i / 3 for i in range(4)]
    for v in bays:
        for dv in (-0.28, 0.28):                               # paired columns
            s.column(pa + 0.35, v + dv, 0.55, 3.05, 0.13, "trim")
            s.column(pa + 0.35, v + dv, 3.32, 5.85, 0.13, "trim")
    for v0, v1 in zip(bays, bays[1:]):
        s.rail(((pa + 0.35, v0 + 0.3), (pa + 0.35, v1 - 0.3)), 0.6, 1.45, n=8)
        s.rail(((pa + 0.35, v0 + 0.3), (pa + 0.35, v1 - 0.3)), 3.37, 4.25, n=8)
        s.box(pa + 0.18, pa + 0.52, v0 + 0.45, v1 - 0.45, 2.62, 3.05, "trim")  # decorative panel
    s.box(pa + 0.1, pa + 0.6, C, D, 5.6, 5.9, "trim")          # entablature
    s.roof_shed_u(pa, pb + 0.3, C, D, 5.85, 6.55)              # shed roof from roofline
    s.steps(((pa, (C + D) / 2 + 1.0), (pa, (C + D) / 2 - 1.0)), 0.5, w=1.9, top=0.55, n=3)
    # c.1870 rear wing perpendicular, separated; two-story porch on its south side
    volm(s, B + 0.4, U1 - 0.4, C + 2.0, D - 3.4, 5.4, 7.6, axis="u")
    gw = R(B + 0.4, U1 - 0.4, C + 2.0, D - 3.4)
    sparse(s, gw, {"E": [0.3, 0.7], "S": [0.3, 0.7], "N": [0.5]})
    sparse(s, gw, {"E": [0.3, 0.7], "N": [0.5]}, h0=3.8, h1=5.2)
    porch2(s, B + 1.2, U1 - 1.0, C - 0.1, C + 2.05, 0.5, 3.1, "S", 4, r=0.13, roof="shed")
    # c.1970 one-story north addition/garage, subordinate and distinct
    flat(s, A + 1.0, B + 2.4, D + 0.45, V1 - 0.4, 3.0)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.0/total 8.4 m from Section 7 stories + photo proportions; Overture height 5.216380596160889.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
