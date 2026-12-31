#!/usr/bin/env python3
"""Ford--Rigby House (1592 N. Main St., Centerville).
Evidence: 1883 1.5-story brick cross-wing, stone foundation, 2-over-2 windows wood lintels/sills, heavy wooden cornice, Doric columns/pilasters shed porch west facade, two brick chimneys one per wing, c.1920s saltbox rear addition south wing wrapping north gable, arched vent south peak. Photo p.1 viewed (west cross gable + porch).
MATCH: Point-in-footprint score 90, 0.0 m, 342 m2; accepted (merged wings/addition subset modelled).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Rebuilt as true 1.5-story cross-wing: raised west gable wing + north-south wing at different heights, Doric shed porch with full columns/rail, saltbox rear addition wrapping north gable, arched south-peak vent, one seated chimney per wing; cut dense windows.
"""
import math, sys
from pathlib import Path
REF = "97001313"; NAME = 'Ford--Rigby House'; GERS = "fde75b43-86c6-4803-a3f2-f4bacb4a990c"
ANG = 0; EAVE = 4.6; TOTAL = 7.4
WALL = [0.56, 0.3, 0.22, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.88047705, 40.94091135)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8805695, 40.9409047], [-111.8805764, 40.9409092], [-111.8806227, 40.9408686], [-111.8805083, 40.9407943], [-111.8804748, 40.9408237], [-111.8804342, 40.9407974], [-111.8803639, 40.9408591], [-111.8804046, 40.9408855], [-111.8803126, 40.9409663], [-111.8804049, 40.9410262], [-111.8804331, 40.9410014], [-111.8804534, 40.9410145], [-111.8805165, 40.940959], [-111.8805114, 40.9409557], [-111.8805695, 40.9409047]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("0103000000010000000f000000b9162d405bf85bc08b93b1906f78444048e81d5d5bf85bc0b54071b66f7844406027501f5cf85bc0aa6add616e784440d2167c3f5af85bc0b16197f26b784440f0bcf9b259f85bc09f6637e96c784440ead1af0859f85bc0b794980c6c7844400fc5d3e157f85bc06e522c126e784440df0f898c58f85bc0ebe3a1ef6e7844406ed0a80a57f85bc0ae916e95717844403e2fcb8d58f85bc0efd6e88b7378444038b4120459f85bc0bf3edfbb72784440baa9375959f85bc0e947c32973784440a8c5e0615af85bc03df031587178444055b07c4c5af85bc00e3e833c71784440b9162d405bf85bc08b93b1906f784440", *ANCHOR)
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

A = U0 + 0.5; B = A + 11.0; C = V0 + Dp * 0.30; D = C + 10.5  # west cross wing
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 4.6, 7.4, axis="u")                    # front wing, gable to west
    s.band(A, B, C, D, 0, 0.55, mat="trim"); s.band(A, B, C, D, 4.25, 4.6)
    W(s, g["W"], [0.5], 1.15, 0.2, 2.6, "door")
    W(s, g["W"], [0.16, 0.84], 1.0, 0.95, 2.55, "rect")
    W(s, g["W"], [0.5], 0.85, 3.6, 5.1, "arch")                # gable window
    sparse(s, g, {"S": [0.3, 0.7], "N": [0.3, 0.7]})
    porch2(s, A - 2.1, A + 0.05, C + 0.4, D - 0.4, 0.55, 3.3, "W", 4, r=0.15, roof="shed")
    s.steps(((A - 2.1, (C + D) / 2 + 1.0), (A - 2.1, (C + D) / 2 - 1.0)), 0.5, w=1.9, top=0.55, n=3)
    s.chimney(B - 1.2, (C + D) / 2, 6.0, 8.0, 0.8)             # front-wing chimney on ridge
    # north-south wing, lower, phase break at junction
    volm(s, A + 4.6, B + 1.6, V0 + 1.0, C + 2.6, 4.3, 6.9, axis="v")
    gw = R(A + 4.6, B + 1.6, V0 + 1.0, C + 2.6)
    W(s, gw["S"], [0.5], 0.8, 4.5, 5.9, "arch")                # arched vent, south peak
    sparse(s, gw, {"S": [0.25, 0.75], "E": [0.3, 0.7], "W": [0.35]})
    s.chimney(A + 8.4, V0 + 2.2, 5.6, 7.5, 0.8)                # second wing chimney
    # c.1920s saltbox rear addition wrapping north gable: long shed slope
    shedvol(s, B + 0.35, U1 - 0.5, C - 1.0, D + 3.4, 2.6, 4.5, high="W", mat="trim")
    gr = R(B + 0.35, U1 - 0.5, C - 1.0, D + 3.4)
    sparse(s, gr, {"E": [0.3, 0.7], "N": [0.5]})
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.6/total 7.4 m from Section 7 stories + photo proportions; Overture height 5.360911846160889.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
