#!/usr/bin/env python3
"""Harris, Thomas and Caroline, House (275 South 200 East, Centerville).
Evidence: 1906 1.5-story Victorian brick, hip roof simple cornice, random-rubble stone foundation, symmetrical east front small porch slender Doric columns, paired segmental-arch windows each side of pine front door stained-glass upper lights rosette mullions, square plan corners canted 45 degrees with diagonal windows, 1920s two-story north addition hip roof + smaller south/rear additions, later dormers two front one each side. Photo p.1 viewed (east facade, dormers, porch hood).
MATCH: Nearest 14.7 m, score 25.3, 196 m2; identity_held assumptive: Deuel candidate south (3d552f77) is the neighbouring 271 S house, this north footprint matches 275 S address order; duplicate-GERS avoided.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: 45-degree canted corners as octagonal prism plan with diagonal windows, paired segmental-arch windows flanking door, slender Doric porch, dormers (2 front, 1 each side), north addition phase break narrower/lower. Painted-brick colour not documented in cached text - brick kept. Identity vs Deuel neighbour remains HELD.
"""
import math, sys
from pathlib import Path
REF = "98000639"; NAME = 'Harris, Thomas and Caroline, House'; GERS = "4af150eb-088a-4f94-a83b-4ccfd5033cbf"
ANG = 0; EAVE = 4.4; TOTAL = 7.2
WALL = [0.56, 0.3, 0.22, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.87603806, 40.91504288)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8760899, 40.9149774], [-111.8759612, 40.914977], [-111.8759603, 40.9151411], [-111.876089, 40.9151415], [-111.8760899, 40.9149774]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000005000000c7365fdb11f85bc020cabcfa1d75444028a490bf0ff85bc0cdcb61f71d7544400a46cabb0ff85bc0dcdcf35723754440a9d898d711f85bc02fdb4e5b23754440c7365fdb11f85bc020cabcfa1d754440", *ANCHOR)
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

A = U0 + 0.5; B = A + 9.8; C = V0 + 0.5; D = C + 10.2  # square-plan main house, east front
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    k = 1.45                                                   # cant cut
    pts = [(A + k, C), (B - k, C), (B, C + k), (B, D - k),
           (B - k, D), (A + k, D), (A, D - k), (A, C + k)]
    s.prism(pts, 0, 4.4, "wall")
    s.band(A, B, C, D, 0, 0.55, mat="trim")                    # random-rubble foundation
    s.roof_hip(A, B, C, D, 4.4, 7.1, 3.2, over=0.45)           # hip roof, simple cornice
    s.band(A, B, C, D, 4.12, 4.4)
    W(s, g["E"], [0.5], 1.15, 0.2, 2.75, "arch")               # pine door, stained-glass upper lights
    for t in (0.2, 0.32, 0.68, 0.8):                           # paired segmental-arch windows
        W(s, g["E"], [t], 0.82, 0.95, 2.65, "arch")
    # diagonal windows on canted corners
    for p, q in [((B, C + k), (B - k, C)), ((B, D - k), (B - k, D)),
                 ((A, C + k), (A + k, C)), ((A, D - k), (A + k, D))]:
        s.win((p, q), 0.5, 0.85, 0.95, 2.65, "rect")
    sparse(s, g, {"S": [0.35, 0.65], "N": [0.35, 0.65], "W": [0.35, 0.65]}, kind="arch")
    s.dormer(B - 0.2, C + (D - C) * 0.3, "E", 4.2, w=1.4, h=1.5, depth=1.9)
    s.dormer(B - 0.2, C + (D - C) * 0.7, "E", 4.2, w=1.4, h=1.5, depth=1.9)
    s.dormer(CU - 0.6, C + 0.15, "S", 4.2, w=1.4, h=1.5, depth=1.9)
    s.dormer(CU - 0.6, D - 0.15, "N", 4.2, w=1.4, h=1.5, depth=1.9)
    s.chimney(CU - 0.6, (C + D) / 2, 5.8, 7.75, 0.85)
    # small east porch, slender Doric columns
    porch2(s, B - 0.05, B + 2.05, (C + D) / 2 - 2.5, (C + D) / 2 + 2.5, 0.55, 3.35, "E", 2, r=0.12, roof="hip")
    s.steps(((B + 2.05, (C + D) / 2 - 1.0), (B + 2.05, (C + D) / 2 + 1.0)), 0.5, w=1.9, top=0.55, n=3)
    # 1920s two-story north addition, narrower, phase break; smaller south addition
    volm(s, A + 1.8, B - 1.8, D + 0.45, V1 - 0.5, 5.6, 7.9, hip=True, inset=2.4, mat="trim")
    ga = R(A + 1.8, B - 1.8, D + 0.45, V1 - 0.5)
    sparse(s, ga, {"N": [0.3, 0.7], "E": [0.5]})
    sparse(s, ga, {"N": [0.3, 0.7]}, h0=3.7, h1=5.2)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.4/total 7.2 m from Section 7 stories + photo proportions; Overture height 5.819786071777344.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
