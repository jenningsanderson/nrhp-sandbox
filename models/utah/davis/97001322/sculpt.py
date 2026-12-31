#!/usr/bin/env python3
"""Thurston--Chase Cabin (975 N. Main St., Centerville).
Evidence: Thurston-Chase Cabin 1849 one-room hewn log cabin moved 1850s, north front central door, west elevation no openings, large cobble-rock fireplace east elevation pre-1907 small windows each side, vertical-plank gable ends exposed purlins, c.1940s log-sided south addition hip roof exposed rafters small south porch. Photo p.1 viewed (log cabin north facade, snow roof).
MATCH: Point-in-footprint score 90, 0.0 m, 433 m2; accepted identity but trace is merged/oversize (cabin+addition+garage/neighbours, 31x21 m): model cabin + south addition subset only, remainder not filled.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Shrank merged 31x21 m trace to documented one-room cabin (~7.2x5.5 m) + small south log addition; blank west wall, central north door only, large east cobble fireplace seated to ground with chimney on it, small south porch; deleted invented dense windows and north porch. Remainder of trace left unfilled.
"""
import math, sys
from pathlib import Path
REF = "97001322"; NAME = 'Thurston--Chase Cabin'; GERS = "76bfe30f-d3d7-444e-9e19-9a4d7641b3c6"
ANG = 0; EAVE = 3.0; TOTAL = 4.8
WALL = [0.55, 0.42, 0.3, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "siding"
ANCHOR = (-111.88007388, 40.92861645)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8800506, 40.9285739], [-111.879904, 40.9285531], [-111.8798785, 40.9286559], [-111.8800199, 40.9286759], [-111.8800133, 40.9287024], [-111.8802232, 40.9287321], [-111.8802533, 40.9286108], [-111.8801756, 40.9285997], [-111.8801853, 40.9285606], [-111.8800584, 40.9285426], [-111.8800506, 40.9285739]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("0103000000010000000b000000d074c0bf52f85bc0a8357282db764440a7e7dd5850f85bc0ba8cf6d3da764440077de9ed4ff85bc065de4f32de7644401195fc3e52f85bc0ac8a15dade764440e2e24d2352f85bc0bddb61b8df7644408d4bb09355f85bc0691f86b1e07644408decef1156f85bc0305bfcb7dc7644402e2f0acc54f85bc0a749df5adc764440e07ab9f454f85bc054ade012db7644407ca477e052f85bc0aef8e17bda764440d074c0bf52f85bc0a8357282db764440", *ANCHOR)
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

A = CU - 3.6; B = CU + 3.6; C = CV - 0.8; D = CV + 4.7  # one-room cabin subset
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 2.6, 4.3, axis="u")                    # log cabin, gable ends E/W
    for z in (0.65, 1.3, 1.95): s.band(A, B, C, D, z, z + 0.1, mat="roof", off=0.03)  # log courses
    s.band(A, B, C, D, 0, 0.35, mat="trim")                    # stone foundation
    W(s, g["N"], [0.5], 1.05, 0.15, 2.3, "door")               # central north door, only north opening
    # west elevation: no openings (documented blank)
    W(s, g["E"], [0.14, 0.86], 0.62, 1.15, 2.05, "rect")      # small windows flanking fireplace
    # large cobble-rock fireplace, east elevation, seated on ground
    s.box(B - 0.1, B + 1.0, CV + 0.9, CV + 3.0, 0, 3.75, "roof")  # cobble stone
    s.box(B - 0.2, B + 1.15, CV + 0.75, CV + 3.15, 0, 0.5, "trim")
    s.chimney(B + 0.45, CV + 1.95, 3.3, 5.0, 0.85, mat="roof") # seated on fireplace mass
    # c.1940s log-sided south addition, subordinate, hip roof
    volm(s, A + 0.8, B - 0.8, C - 3.1, C + 0.05, 2.25, 3.35, hip=True, inset=1.5)
    ga = R(A + 0.8, B - 0.8, C - 3.1, C + 0.05)
    W(s, ga["S"], [0.5], 0.95, 0.15, 2.1, "door")
    W(s, ga["S"], [0.16, 0.84], 0.75, 1.0, 2.0, "rect")
    porch2(s, CU - 1.7, CU + 1.7, C - 4.7, C - 3.05, 0.35, 2.5, "S", 2, r=0.1, roof="shed")
    s.steps(((CU - 0.9, C - 4.7), (CU + 0.9, C - 4.7)), 0.5, w=1.7, top=0.35, n=2)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.0/total 4.8 m from Section 7 stories + photo proportions; Overture height 5.508887767791748.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
