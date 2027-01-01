#!/usr/bin/env python3
"""Kilbourn--Leak House (170 North 200 East, Centerville).
Evidence: c.1867 two-story rectangular Classical rock house faces west parallel 200 East, gable roof, sandstone quoins west facade corners, symmetrical facade, hipped front porch two round classical columns on slab, scallop fascia board, first-floor divided-light windows decorative gables, two circular second-floor facade windows + central glass-block stair window (1940s), one-story rear addition full width hip/shed roof. Photo p.1 viewed (west/south, circular window).
MATCH: REASSIGNED identity_held: top candidate (38.1, 288 m2 L-shaped south) rejected as oversize neighbour; this 127 m2 rectangular 14x9 m footprint 3.6 m from point matches documented two-story rectangular block + rear addition form. Margin was only 1.7, hence held.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Two circular second-floor facade windows (disc) + central glass-block stair window (trim), scallop fascia band, hipped porch on two round columns with rail, gable roof, sandstone quoins, rear addition phase break; deleted invented facade row-2 rectangles. Identity remains HELD.
"""
import math, sys
from pathlib import Path
REF = "97001316"; NAME = 'Kilbourn--Leak House'; GERS = "aa255876-1644-4702-821e-ea901a1c8029"
ANG = 0; EAVE = 6.0; TOTAL = 8.6
WALL = [0.62, 0.58, 0.52, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-111.87605036, 40.91934964)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8759833, 40.9193166], [-111.875982, 40.9193976], [-111.8761509, 40.9193992], [-111.8761523, 40.9193182], [-111.8759833, 40.9193166]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000005000000e655421c10f85bc0c0d5952aac7544409e78ce1610f85bc0ad0210d2ae7544401a7739db12f85bc0fafb7bdfae7544402cb418e112f85bc00dcf0138ac754440e655421c10f85bc0c0d5952aac754440", *ANCHOR)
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

A = U0 + 0.4; B = A + 9.6; C = V0 + 0.4; D = V1 - 0.4  # rock house, west facade
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 6.0, 8.6, axis="v")                    # gable roof (not hip)
    s.band(A, B, C, D, 0, 0.55); s.band(A, B, C, D, 5.65, 6.0)
    quoins(s, A, B, C, D, 6.0)                                 # sandstone quoins, west corners
    W(s, g["W"], [0.5], 1.15, 0.2, 2.65, "door")
    W(s, g["W"], [0.17, 0.83], 1.05, 0.9, 2.7, "rect")         # divided-light first floor
    for t in (0.17, 0.83):                                     # decorative gablets over windows
        s.pyramid(A - 0.25, C + (D - C) * t, 0.42, 0.85, 2.85, 3.45)
    W(s, g["W"], [0.22, 0.78], 1.15, 4.15, 5.3, "disc")        # circular second-floor windows
    s.win(g["W"], 0.5, 0.95, 3.55, 5.45, "rect", mat="trim")   # glass-block stair window
    sparse(s, g, {"S": [0.3, 0.7], "N": [0.3, 0.7]})
    sparse(s, g, {"S": [0.3, 0.7], "N": [0.3, 0.7]}, h0=3.85, h1=5.4)
    s.chimney((A + B) / 2, CV, 7.2, 9.25, 0.85)                # seated on ridge
    # hipped front porch, two round classical columns on slab, scallop fascia
    porch2(s, A - 2.25, A + 0.05, (C + D) / 2 - 3.1, (C + D) / 2 + 3.1, 0.45, 3.3, "W", 2, r=0.19, roof="hip")
    s.box(A - 2.3, A - 1.95, (C + D) / 2 - 3.15, (C + D) / 2 + 3.15, 2.72, 3.02, "trim")  # scallop fascia
    s.steps(((A - 2.25, CV + 1.0), (A - 2.25, CV - 1.0)), 0.5, w=1.9, top=0.45, n=3)
    # one-story rear addition, full width, hip/shed, phase break
    volm(s, B + 0.4, U1 - 0.4, C + 0.4, D - 0.4, 3.15, 4.85, hip=True, inset=1.7, mat="trim")
    ga = R(B + 0.4, U1 - 0.4, C + 0.4, D - 0.4)
    sparse(s, ga, {"E": [0.3, 0.7], "S": [0.5], "N": [0.5]})
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.0/total 8.6 m from Section 7 stories + photo proportions; Overture height 5.066976547241211.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
