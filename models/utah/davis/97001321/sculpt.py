#!/usr/bin/env python3
"""Streeper, William Henry and Mary, House (1020 N. Main St., Centerville).
Evidence: c.1870/c.1880 1.5-story cross-wing Second Empire + Classical stone, granite quoins, west mansard-roof front with flat-roof bay windows each side of central door (balustrades/porch removed), three mansard dormers, rear Classical pitched-gable wing. Photo p.1 viewed (west mansard facade, twin bays, 3 dormers).
MATCH: Score 34.7, 5.3 m, 87 m2, margin 8.2; accepted. Footprint likely mansard front block only (rear wing in larger south candidate not claimed); model front block + bays, rear wing simplified within trace.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: True Second Empire mansard profile (steep frustum slope + flat deck + shallow cap, not hip) with three dormers on facade slope, twin flat-roof bay windows flanking door with balustrade rails, granite quoins, rear Classical wing distinct within trace (rear wing extent still simplified - footprint is front block).
"""
import math, sys
from pathlib import Path
REF = "97001321"; NAME = 'Streeper, William Henry and Mary, House'; GERS = "c6f01d1e-f97d-4202-904e-9ee9867cf637"
ANG = 0; EAVE = 4.8; TOTAL = 7.8
WALL = [0.62, 0.58, 0.52, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-111.88143274, 40.92961246)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8814757, 40.9296472], [-111.8814782, 40.9295622], [-111.8813683, 40.9295603], [-111.8813658, 40.9296454], [-111.8814757, 40.9296472]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000005000000ffed0d196af85bc0b368f0adfe764440c4488a236af85bc0854ce8e4fb764440cb0e965668f85bc07914f8d4fb76444006b4194c68f85bc03cf0d69efe764440ffed0d196af85bc0b368f0adfe764440", *ANCHOR)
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

A = U0 + 0.4; B = A + 7.8; C = V0 + 0.4; D = V1 - 0.4  # mansard front block, west facade
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 3.45, 3.45)                            # stone walls to mansard springing
    s.band(A, B, C, D, 0, 0.55); s.band(A, B, C, D, 3.2, 3.5)
    quoins(s, A, B, C, D, 3.45)                                # granite quoins
    # mansard: steep slope frustum, flat deck, shallow cap
    s.roof_hip(A, B, C, D, 3.45, 6.35, 1.25, over=0.32)
    s.box(A + 1.05, B - 1.05, C + 1.05, D - 1.05, 6.3, 6.55, "roof")
    s.roof_hip(A + 1.05, B - 1.05, C + 1.05, D - 1.05, 6.55, 7.35, 1.5, over=0.15)
    W(s, g["W"], [0.5], 1.2, 0.2, 2.7, "door")
    sparse(s, g, {"S": [0.35, 0.7], "N": [0.35, 0.7]})
    # three dormers on west mansard slope, larger
    for t in (0.2, 0.5, 0.8):
        s.dormer(A - 0.1, C + (D - C) * t, "W", 3.85, w=1.55, h=1.85, depth=2.0)
    # twin flat-roof bay windows flanking door, balustrades on top
    for v0, v1 in [(C + 0.55, CV - 1.35), (CV + 1.35, D - 0.55)]:
        bay(s, [(A + 0.05, v0), (A - 1.35, v0 + 0.55), (A - 1.35, v1 - 0.55), (A + 0.05, v1)], 3.3)
        s.win(((A - 1.35, v0 + 0.55), (A - 1.35, v1 - 0.55)), 0.5, 1.35, 0.9, 2.75, "rect")
        s.rail(((A - 1.3, v0 + 0.6), (A - 1.3, v1 - 0.6)), 3.35, 4.05, n=7)
        s.rail(((A - 1.3, v0 + 0.6), (A + 0.0, v0 + 0.1)), 3.35, 4.05, n=4)
        s.rail(((A - 1.3, v1 - 0.6), (A + 0.0, v1 - 0.1)), 3.35, 4.05, n=4)
    s.chimney(B - 1.1, CV, 6.0, 8.0, 0.85)                     # seated through mansard deck
    # rear Classical pitched-gable wing, distinct, within trace
    volm(s, B + 0.4, U1 - 0.4, C + 1.3, D - 1.3, 3.9, 6.1, axis="u", mat="trim")
    gw = R(B + 0.4, U1 - 0.4, C + 1.3, D - 1.3)
    sparse(s, gw, {"E": [0.3, 0.7], "S": [0.5], "N": [0.5]})
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.8/total 7.8 m from Section 7 stories + photo proportions; Overture height 4.230856418609619.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
