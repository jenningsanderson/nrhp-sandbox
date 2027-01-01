#!/usr/bin/env python3
"""Holland--Smith--Brown House (19 South 200 East, Centerville).
Evidence: Brick Victorian in phases: c.1872 one-story Classical hall-parlor symmetrical central door, stucco-covered brick, sandstone foundation, full-width hip porch Victorian balusters/columns c.1890; rear larger 1.5-story central-block projecting bays, patterned-shingle gable, carved bargeboard, fanlight, small dormers N/S, segmental-arch window pairs; 1986 south addition subordinate. Photo p.1 viewed (front porch + rear gable).
MATCH: Point-in-footprint score 90, 0.0 m, 300 m2; accepted (all phases in trace; historic blocks modelled, 1986 wing simplified).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Separated phases: front one-story hall-parlor in stucco trim material with full-width hip porch (columns/rails), rear 1.5-story central block taller with projecting bays, patterned-shingle gable (roof material) + bargeboard, dormers N/S, segmental-arch pairs, 1986 south addition subordinate; cut dense windows.
"""
import math, sys
from pathlib import Path
REF = "97001315"; NAME = 'Holland--Smith--Brown House'; GERS = "bd1f0ca4-de78-4dba-b26d-e5a67e08bfd2"
ANG = 0; EAVE = 3.8; TOTAL = 6.8
WALL = [0.56, 0.3, 0.22, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.87596332, 40.91693733)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8760367, 40.9169151], [-111.8760394, 40.9168341], [-111.8758624, 40.9168308], [-111.8758596, 40.9169179], [-111.8758944, 40.9169185], [-111.8758892, 40.9170786], [-111.8759991, 40.9170806], [-111.8760033, 40.916953], [-111.8759872, 40.9169527], [-111.8759885, 40.9169142], [-111.8760367, 40.9169151]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("0103000000010000000b00000021263cfc10f85bc0b2da57795d7544407a408f0711f85bc0c6adddd15a754440f3f22a210ef85bc096fb2eb65a754440cf786c150ef85bc0faced4905d754440f9af62a70ef85bc0774cdd955d754440db3a93910ef85bc0456ee1d462754440d474875e10f85bc0e565a8e562754440092c257010f85bc00b7c45b75e754440bced9d2c10f85bc04d3dc1b45e75444004cb113210f85bc0771ecb715d75444021263cfc10f85bc0b2da57795d754440", *ANCHOR)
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

A = U0 + 0.4; B = A + 7.6; C = V0 + Dp * 0.24; D = C + 13.0  # front hall-parlor block, west
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 3.7, 5.7, axis="v", mat="trim")        # stucco-over-brick front block
    s.band(A, B, C, D, 0, 0.55, mat="wall")                    # sandstone foundation
    W(s, g["W"], [0.5], 1.15, 0.2, 2.7, "arch")                # central door + fanlight
    W(s, g["W"], [0.16, 0.84], 1.0, 0.95, 2.6, "arch")
    sparse(s, g, {"S": [0.35, 0.7], "N": [0.35, 0.7]}, kind="arch")
    porch2(s, A - 2.3, A + 0.05, C - 0.1, D + 0.1, 0.55, 3.35, "W", 5, r=0.15, roof="hip")
    s.steps(((A - 2.3, (C + D) / 2 + 1.0), (A - 2.3, (C + D) / 2 - 1.0)), 0.5, w=1.9, top=0.55, n=3)
    # rear larger 1.5-story central block, brick, taller, phase break
    ra, rb, rc, rd = B + 0.4, U1 - 0.5, C + 1.4, D - 1.4
    volm(s, ra, rb, rc, rd, 5.1, 7.1, axis="v", gable="roof")  # patterned-shingle gable ends
    gr = R(ra, rb, rc, rd)
    s.band(ra, rb, rc, rd, 4.8, 5.1)                           # bargeboard/cornice band
    for v0, v1, sgn in [(rc, rc, -1), (rd, rd, 1)]:            # projecting bays N + S
        bay(s, [(ra + 1.2, v0), (ra + 2.0, v0 + sgn * 1.15), (rb - 2.0, v0 + sgn * 1.15), (rb - 1.2, v0)], 4.6)
        s.win(((ra + 2.0, v0 + sgn * 1.15), (rb - 2.0, v0 + sgn * 1.15)), 0.5, 1.4, 0.95, 2.7, "arch")
    sparse(s, gr, {"E": [0.3, 0.7]}, kind="arch")
    s.dormer((ra + rb) / 2, rc + 0.15, "S", 4.85, w=1.5, h=1.55, depth=1.9)
    s.dormer((ra + rb) / 2, rd - 0.15, "N", 4.85, w=1.5, h=1.55, depth=1.9)
    s.chimney((ra + rb) / 2, rc + 0.8, 5.9, 7.75, 0.8)
    # 1986 south addition, subordinate
    volm(s, A + 1.4, rb - 1.6, V0 + 0.5, C - 0.45, 3.0, 4.6, axis="u", mat="trim")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.8/total 6.8 m from Section 7 stories + photo proportions; Overture height 5.5318522453308105.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
