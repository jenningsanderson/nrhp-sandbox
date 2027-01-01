#!/usr/bin/env python3
"""Knowlton, George Quincy, House (93 E. 400 North, Farmington).
Evidence: c.1907 red brick 1.5-story Victorian Eclectic, side-passage plan narrow end to street, south facade shingled gable end with casements in decorative arch, tripartite window leaded transom segmental arch, recessed entrance Doric column SE corner, east bay + shingled dormer double casement, rubble foundation, small 1970 rear concrete-block addition. Photo p.1 viewed (south gable facade + porch).
MATCH: REASSIGNED identity_held: NRHP point/candidate (score 90 point-in) sit ~500 m north of 93 E 400 North (Farmington grid: 400 North lat ~40.9868 from 300/500-North records); that footprint rejected despite score. This 139 m2 footprint at the 400-North/100-East corner area, narrow-end south, accepted assumptively by address-grid convergence.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Narrow-end south gable emphasised (narrower main rect, shingled gable in roof material with arch casements), tripartite window + leaded transom, recessed SE Doric entry, east beveled bay + larger shingled dormer, rear addition distinct; identity remains HELD.
"""
import math, sys
from pathlib import Path
REF = "95000416"; NAME = 'Knowlton, George Quincy, House'; GERS = "0bd3bde3-3295-4f59-bacb-1cf04bb116f2"
ANG = 0; EAVE = 3.8; TOTAL = 6.6
WALL = [0.6, 0.28, 0.2, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.8857453, 40.98675256)
FOOTPRINTS = [{"gersId": GERS, "version": 3, "outline": [[-111.8858095, 40.9867157], [-111.8856513, 40.9867135], [-111.885649, 40.9868079], [-111.8858072, 40.98681], [-111.8858095, 40.9867157]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000050000001c3f541ab1f85bc091f936b34c7e44403c4aca82aef85bc0c782c2a04c7e44400caf2479aef85bc09cf7a4b84f7e4440eda3ae10b1f85bc0d1ae42ca4f7e44401c3f541ab1f85bc091f936b34c7e4440", *ANCHOR)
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

A = CU - 3.9; B = CU + 3.9; C = V0 + 0.5; D = C + 11.5  # narrow end to street (south)
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 3.9, 6.7, axis="v", gable="roof")      # shingled south gable end
    s.band(A, B, C, D, 0, 0.55, mat="trim")                    # rubble foundation
    s.band(A, B, C, D, 3.6, 3.9)
    W(s, g["S"], [0.38], 2.2, 0.95, 2.75, "rect")              # tripartite window
    s.win(g["S"], 0.38, 2.2, 2.8, 3.25, "arch")                # leaded transom, segmental arch
    W(s, g["S"], [0.38], 0.95, 4.35, 5.75, "arch")             # gable casements in decorative arch
    W(s, g["S"], [0.2, 0.56], 0.62, 4.3, 5.45, "rect")
    sparse(s, g, {"E": [0.3, 0.72], "W": [0.3, 0.6, 0.85], "N": [0.3, 0.7]})
    # recessed SE entry: inset porch, single Doric column
    s.box(B - 2.0, B + 0.7, C - 1.7, C + 0.05, 0, 0.5, "trim")
    s.column(B + 0.35, C - 1.35, 0.5, 3.15, 0.17, "trim")
    s.box(B - 2.0, B + 0.75, C - 1.75, C + 0.1, 3.15, 3.42, "trim")
    s.roof_hip(B - 2.0, B + 0.75, C - 1.75, C + 0.1, 3.42, 4.15, 0.85, over=0.25)
    W(s, g["S"], [0.86], 1.1, 0.2, 2.6, "door")
    s.steps(((B - 1.6, C - 1.7), (B + 0.2, C - 1.7)), 0.5, w=1.7, top=0.5, n=3)
    # east bay + shingled dormer with double casement
    bay(s, [(B - 0.05, CV - 2.4), (B + 1.15, CV - 1.6), (B + 1.15, CV + 1.6), (B - 0.05, CV + 2.4)], 3.7)
    s.win(((B + 1.15, CV - 1.6), (B + 1.15, CV + 1.6)), 0.5, 1.5, 0.95, 2.7, "rect")
    s.dormer(B - 0.2, CV, "E", 3.7, w=2.1, h=1.8, depth=2.3)
    s.chimney(CU, D - 1.0, 5.4, 7.4, 0.8)
    # 1970 rear concrete-block addition, subordinate, distinct material
    flat(s, A + 0.6, B - 0.6, D + 0.4, V1 - 0.4, 2.85)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.8/total 6.6 m from Section 7 stories + photo proportions; Overture height 4.288812637329102.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
