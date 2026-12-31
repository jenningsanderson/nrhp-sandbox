#!/usr/bin/env python3
"""Roberts, B.H., Louisa Smith and Cecilia Dibble, House (315 South 300 East, Centerville).
Evidence: 1880-83 one-story stone Classical crosswing, wood shingle roof, stone chimney south face south wing, shed porch west elevation four wood columns raised slab, north hall-parlor block center door 6-over-6 windows symmetrical sandstone quoins, west rear ell c.1883, 1930s flat-roof garage/storage south, 1988-89 stone east addition. Photo p.1 viewed (north facade through trees).
MATCH: Nearest 8.8 m, score 31.2, 103 m2, margin 2.7 over 28 m2 shed candidate; identity_held assumptive, size/form convergence for main house.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Phase breaks explicit: north hall-parlor block, south crosswing, west rear ell, stone east addition, flat-roof garage subordinate; stone chimney on south face seated ground-to-ridge, four-column west porch, sandstone quoins; identity remains HELD.
"""
import math, sys
from pathlib import Path
REF = "97001319"; NAME = 'Roberts, B.H., Louisa Smith and Cecilia Dibble, House'; GERS = "78f5abae-b337-4ecb-8c5a-768d1565b6ef"
ANG = 0; EAVE = 3.8; TOTAL = 6.0
WALL = [0.62, 0.58, 0.52, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-111.87327628, 40.91419214)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8732284, 40.914155], [-111.8732318, 40.9142502], [-111.8733481, 40.9142478], [-111.8733447, 40.9141527], [-111.8732284, 40.914155]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000050000000ffc5ef9e2f75bc0c93cf20703754440f1b4a107e3f75bc044ae8a260675444085e16defe4f75bc050b8681206754440a3282be1e4f75bc06a06a7f4027544400ffc5ef9e2f75bc0c93cf20703754440", *ANCHOR)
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
    s = new_sculptor()
    cm = C + (D - C) * 0.48
    volm(s, A + 1.4, B - 1.0, cm + 0.3, D, 3.8, 6.0, axis="u")   # north hall-parlor block
    gn = R(A + 1.4, B - 1.0, cm + 0.3, D)
    W(s, gn["N"], [0.5], 1.15, 0.2, 2.6, "door")
    W(s, gn["N"], [0.16, 0.84], 1.0, 0.95, 2.55, "rect")      # symmetrical, 6-over-6
    quoins(s, A + 1.4, B - 1.0, cm + 0.3, D, 3.8)
    volm(s, A, B - 2.2, C, cm, 3.65, 5.85, axis="v")           # south crosswing, lower
    gs = R(A, B - 2.2, C, cm)
    sparse(s, gs, {"S": [0.3, 0.7], "W": [0.35, 0.7]})
    # stone chimney on south face of south wing, ground to above ridge
    s.box(CU - 1.4, CU - 0.55, C - 0.7, C + 0.25, 0, 6.35, "wall")  # stone chimney
    s.box(CU - 1.63, CU - 0.32, C - 0.93, C + 0.38, 6.0, 6.35, "trim")
    # west rear ell + east stone addition, phase breaks
    volm(s, A - 0.05, A + 3.2, cm - 0.4, D - 1.6, 3.3, 5.2, axis="v", mat="trim")
    volm(s, B - 2.6, B + 0.05, cm + 0.8, D - 0.8, 3.45, 5.3, axis="v")
    ge = R(B - 2.6, B + 0.05, cm + 0.8, D - 0.8)
    sparse(s, ge, {"E": [0.35, 0.7]})
    s.band(A, B, C, D, 0, 0.5)
    # shed porch west elevation, four wood columns, raised slab
    porch2(s, A - 2.2, A + 0.05, C + 0.4, cm + 1.8, 0.6, 3.3, "W", 4, r=0.14, roof="shed")
    s.steps(((A - 2.2, (C + cm) / 2 + 1.0), (A - 2.2, (C + cm) / 2 - 1.0)), 0.5, w=1.9, top=0.6, n=3)
    # 1930s flat-roof garage/storage south-east, subordinate
    flat(s, B - 3.6, B + 0.05, C - 0.05, C + 3.4, 2.75)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.8/total 6.0 m from Section 7 stories + photo proportions; Overture height 6.018484115600586.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
