#!/usr/bin/env python3
"""Atkinson, James and Hannah, House (1510 S 1100 W, Woods Cross).
Evidence: Adobe/stucco 1.5-story on stone foundation: c.1870 single-cell east-facing, c.1875 central-passage cross-wing north facade, c.1890 second floor Greek Revival cross-wing gable windows, frame kitchen SW, c.1935 Tudor/Cottage appearance east gable four multi-pane casements + paired casements, asymmetrical gable porch roof extension over single-cell entry. Photo p.1 viewed (east gable, casements).
MATCH: Nearest 20.4 m, score 19.6, 197 m2; identity_held assumptive corner-lot convergence; 423 m2 merged candidate SW rejected oversize.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: East Tudor gable with four multi-pane casements + paired casements, phase breaks (single-cell / cross-wing / frame kitchen), asymmetrical gable porch roof extension over single-cell entry, cleaner intersecting gables; identity remains HELD.
"""
import math, sys
from pathlib import Path
REF = "99000847"; NAME = 'Atkinson, James and Hannah, House'; GERS = "7fcc4602-ce2c-4426-985b-72594a8379f9"
ANG = 0; EAVE = 4.6; TOTAL = 7.6
WALL = [0.85, 0.8, 0.7, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stucco"
ANCHOR = (-111.91208444, 40.87490964)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.912013, 40.8748623], [-111.9120146, 40.874982], [-111.9121916, 40.8749806], [-111.91219, 40.874861], [-111.912013, 40.8748623]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000005000000b821c66b5efa5bc06d80e37cfb6f44405f1e7c725efa5bc05a4b0169ff6f4440e66be05861fa5bc036d1425dff6f44403f6f2a5261fa5bc0dfc5fb71fb6f4440b821c66b5efa5bc06d80e37cfb6f4440", *ANCHOR)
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
    s = new_sculptor()
    cm = C + (D - C) * 0.46
    # central-passage cross-wing (north), east Tudor gable
    volm(s, A + 1.6, B, cm + 0.35, D, 4.6, 7.5, axis="u")
    gc = R(A + 1.6, B, cm + 0.35, D)
    for t in (0.2, 0.4, 0.6, 0.8):                             # four multi-pane casements, east gable
        W(s, gc["E"], [t], 0.78, 3.55, 5.35, "rect")
    for t in (0.32, 0.68):                                     # paired casements below
        W(s, gc["E"], [t], 1.05, 0.95, 2.6, "rect")
    W(s, gc["N"], [0.3, 0.7], 0.95, 0.95, 2.55, "rect")
    W(s, gc["N"], [0.3, 0.7], 0.9, 3.7, 5.2, "rect")
    s.band(A + 1.6, B, cm + 0.35, D, 0, 0.55, mat="trim")      # stone foundation
    s.chimney(CU + 1.6, (cm + D) / 2, 6.2, 8.1, 0.85)
    # c.1870 single-cell section (south-east), lower, phase break
    volm(s, A + 4.2, B, C, cm, 3.35, 5.6, axis="u", mat="trim")
    gs = R(A + 4.2, B, C, cm)
    W(s, gs["E"], [0.5], 1.1, 0.2, 2.55, "door")
    W(s, gs["E"], [0.16, 0.84], 0.9, 0.95, 2.45, "rect")
    sparse(s, gs, {"S": [0.35, 0.7]})
    # asymmetrical gable porch roof extension over single-cell entry
    s.box(B - 0.05, B + 2.3, C + 0.7, cm - 0.4, 0, 0.45, "trim")
    s.column(B + 1.95, C + 1.05, 0.45, 2.85, 0.13, "trim")
    s.roof_gable(B - 0.2, B + 2.45, C + 0.45, cm - 0.15, 2.95, 4.35, axis="u", over=0.25)
    s.steps(((B + 2.3, (C + cm) / 2 - 0.95), (B + 2.3, (C + cm) / 2 + 0.95)), 0.5, w=1.8, top=0.45, n=2)
    # frame kitchen SW, subordinate, distinct
    volm(s, A, A + 4.6, C + 0.4, cm + 0.9, 3.0, 4.7, axis="v", mat="trim")
    gk = R(A, A + 4.6, C + 0.4, cm + 0.9)
    sparse(s, gk, {"W": [0.35, 0.7], "S": [0.5]})
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.6/total 7.6 m from Section 7 stories + photo proportions; Overture height 2.954533338546753.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
