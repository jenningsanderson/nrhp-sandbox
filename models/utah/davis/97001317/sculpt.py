#!/usr/bin/env python3
"""Porter, Nathan and Rebecca Cherry and Eliza Ford, Farmstead (370 West 400 South, Centerville).
Evidence: Porter Farmstead Victorian residence c.1890 (modelled building): central-block projecting bays red brick faces south, stone foundation, segmental-arch 1-over-1 windows, dentiled cornice, brackets sunburst, carved bargeboards, shingled gables, front gable dogtooth band + round window bulls-eye molding, south porch raised slab three box columns; Classical c.1860 house, granary, barn are separate GERS footprints not modelled. Photo p.1 viewed (south Victorian facade).
MATCH: REASSIGNED identity_held: nearest candidate 25.5 m/99 m2 is the Classical house; this 207 m2 footprint 34.9 m east is the larger Victorian main residence by size/form/south facade. Farmstead complex flagged; other resources separate.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Central-block projecting bays on south facade, shingled front gable (roof material) with dogtooth band + round bulls-eye window, dentiled cornice/brackets, porch on three box columns with rail, segmental-arch windows sparse (cut over-dense arches). Identity (Victorian vs Classical house) remains HELD.
"""
import math, sys
from pathlib import Path
REF = "97001317"; NAME = 'Porter, Nathan and Rebecca Cherry and Eliza Ford, Farmstead'; GERS = "d2ec2225-040b-4a15-9a7a-8f1b962dff35"
ANG = 0; EAVE = 4.4; TOTAL = 7.2
WALL = [0.6, 0.28, 0.2, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.885018, 40.91337748)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8849388, 40.9132906], [-111.8849384, 40.9134277], [-111.8850045, 40.9134278], [-111.8850045, 40.9134488], [-111.8850644, 40.9134489], [-111.8850646, 40.913386], [-111.8851039, 40.9133861], [-111.8851041, 40.9132908], [-111.8849388, 40.9132906]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000009000000893d59d6a2f85bc0435fd5b4e67444405fbeabd4a2f85bc05861e932eb7444400514eae9a3f85bc0ed20c033eb7444400514eae9a3f85bc00449e9e3eb744440a63627e5a4f85bc09908c0e4eb7444403bf6fde5a4f85bc0e84f1bd5e9744440f903d48aa5f85bc07c0ff2d5e97444408ec3aa8ba5f85bc06cde82b6e6744440893d59d6a2f85bc0435fd5b4e6744440", *ANCHOR)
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

A = U0 + 0.5; B = U1 - 0.5; C = V0 + 0.5; D = C + 11.5  # Victorian residence, south front
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 4.4, 7.2, axis="v", gable="roof")      # shingled gable ends
    s.band(A, B, C, D, 0, 0.55, mat="trim")                    # stone foundation
    s.band(A, B, C, D, 4.05, 4.4)                              # dentiled cornice
    s.brackets(((A, C), (B, C)), 4.05, n=9)
    W(s, g["S"], [0.5], 1.15, 0.25, 2.7, "arch")
    # projecting bays flanking door, segmental-arch windows
    for u0, u1 in [(A + 0.7, CU - 1.7), (CU + 1.7, B - 0.7)]:
        bay(s, [(u0, C + 0.05), (u0 + 0.7, C - 1.1), (u1 - 0.7, C - 1.1), (u1, C + 0.05)], 4.15)
        s.win(((u0 + 0.7, C - 1.1), (u1 - 0.7, C - 1.1)), 0.5, 1.25, 0.95, 2.75, "arch")
        s.win(((u0, C + 0.05), (u0 + 0.7, C - 1.1)), 0.5, 0.65, 0.95, 2.6, "arch")
        s.win(((u1, C + 0.05), (u1 - 0.7, C - 1.1)), 0.5, 0.65, 0.95, 2.6, "arch")
    W(s, g["S"], [0.5], 1.0, 4.75, 5.9, "disc")                # round window, bulls-eye molding
    s.band(CU - 2.1, CU + 2.1, C - 0.14, C + 0.14, 4.42, 4.68)  # dogtooth band
    sparse(s, g, {"E": [0.3, 0.65], "W": [0.3, 0.65], "N": [0.3, 0.7]}, kind="arch")
    s.chimney(CU, D - 0.9, 5.9, 7.85, 0.85)
    # south porch, raised slab, three box columns
    porch2(s, CU - 3.3, CU + 3.3, C - 2.35, C + 0.05, 0.65, 3.4, "S", 3, r=0.2, roof="hip", square=True)
    s.steps(((CU - 1.0, C - 2.35), (CU + 1.0, C - 2.35)), 0.5, w=1.9, top=0.65, n=3)
    # rear ell, lower, phase break (Classical house/granary/barn are separate footprints)
    volm(s, A + 2.0, B - 2.0, D + 0.4, V1 - 0.5, 3.4, 5.4, axis="u", mat="trim")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.4/total 7.2 m from Section 7 stories + photo proportions; Overture height 6.6813201904296875.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
