#!/usr/bin/env python3
"""Rich--Steeper House (415 S. Main St., Centerville).
Evidence: 1908 yellow brick 1.5-story Victorian Eclectic/Bungalow transitional central-block projecting bays, faces west SE corner Main/400 South, stone foundation dark-brick water table, wrap porch shed roof Tuscan columns, picture window leaded transom flanked paired 1-over-1, sandstone lintels/sills, oval-glass front door, front+south shingled gables Palladian windows, south bow bay, north flush chimney, rear screen porch + shed dormer, three chimneys. Photo p.1 viewed (west porch + gable).
MATCH: REASSIGNED identity_held: nearest candidate 31.9 m west across Main rejected (wrong side); this 206 m2 footprint 32.8 m east matches documented SE-corner siting, accepted assumptively by corner convergence.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Front (west) + south Palladian shingled gables (roof-material gablets, Palladian windows), south bow bay (curved), picture window + leaded transom, Tuscan wrap porch west+south with columns/rails, chimneys seated; identity remains HELD.
"""
import math, sys
from pathlib import Path
REF = "97001318"; NAME = 'Rich--Steeper House'; GERS = "fa1387de-0d31-46ef-96e2-8b3e29ca91d2"
ANG = 0; EAVE = 4.6; TOTAL = 7.6
WALL = [0.72, 0.58, 0.38, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.87862096, 40.91287842)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8787058, 40.9129201], [-111.8787056, 40.9128157], [-111.8784937, 40.9128159], [-111.8784939, 40.9129203], [-111.8787058, 40.9129201]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000050000008e7340b73cf85bc037aeda90da744440f9b369b63cf85bc03f631525d77444407ecfa33d39f85bc068e2c226d7744440128f7a3e39f85bc0612d8892da7444408e7340b73cf85bc037aeda90da744440", *ANCHOR)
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

A = U0 + 0.5; B = U1 - 0.5; C = V0 + 0.5; D = V1 - 0.5
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 4.6, 7.4, hip=True, inset=3.4)
    s.band(A, B, C, D, 0, 0.55, mat="trim")                    # stone foundation
    s.band(A, B, C, D, 0.55, 0.85, mat="roof")                 # dark-brick water table
    s.band(A, B, C, D, 4.25, 4.6)
    W(s, g["W"], [0.42], 1.15, 0.2, 2.7, "door")               # oval-glass door
    W(s, g["W"], [0.42], 0.62, 1.55, 2.45, "disc")
    W(s, g["W"], [0.72], 2.1, 0.85, 2.75, "rect")              # picture window
    s.win(g["W"], 0.72, 2.1, 2.8, 3.25, "arch")                # leaded transom
    W(s, g["W"], [0.12], 1.0, 0.95, 2.6, "rect")
    sparse(s, g, {"N": [0.3, 0.65], "E": [0.3, 0.7]})
    # Palladian shingled gables: west front + south
    volm(s, A - 0.15, A + 2.6, CV - 2.3, CV + 2.3, 5.9, 7.6, axis="u", mat="roof", gable="roof", h0=4.35)
    palladian(s, ((A - 0.15, CV - 2.3), (A - 0.15, CV + 2.3)), 0.5, 2.6, 4.65, 6.15)
    volm(s, CU - 2.3, CU + 2.3, C - 0.15, C + 2.6, 5.9, 7.6, axis="v", mat="roof", gable="roof", h0=4.35)
    palladian(s, ((CU - 2.3, C - 0.15), (CU + 2.3, C - 0.15)), 0.5, 2.6, 4.65, 6.15)
    # south bow bay, curved
    s.cyl(B - 3.6, C + 0.15, 1.85, 0, 3.85, mat="wall", seg=14)
    s.cyl(B - 3.6, C + 0.15, 2.0, 3.85, 4.15, mat="roof", seg=14)
    for du in (-1.15, 0, 1.15):
        s.win(((B - 3.6 + du - 0.45, C - 1.62), (B - 3.6 + du + 0.45, C - 1.62)), 0.5, 0.8, 0.95, 2.7, "rect")
    # Tuscan wrap porch west + south
    porch2(s, A - 2.25, A + 0.05, C + 0.2, D - 0.2, 0.55, 3.35, "W", 5, r=0.16, roof="shed")
    porch2(s, A + 0.2, CU + 1.2, C - 2.25, C + 0.05, 0.55, 3.35, "S", 4, r=0.16, roof="shed")
    s.steps(((A - 2.25, CV - 1.0), (A - 2.25, CV + 1.0)), 0.5, w=1.9, top=0.55, n=3)
    s.chimney(B - 0.65, CV, 5.2, 8.1, 0.85)                    # north flush chimney, seated
    s.chimney(CU + 2.6, D - 0.8, 5.6, 8.1, 0.8); s.chimney(CU - 2.6, C + 3.4, 5.6, 8.0, 0.8)
    # rear screen porch + shed dormer
    s.dormer(CU, D - 0.2, "N", 4.35, w=2.2, h=1.5, depth=2.0)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.6/total 7.6 m from Section 7 stories + photo proportions; Overture height 5.479969501495361.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
