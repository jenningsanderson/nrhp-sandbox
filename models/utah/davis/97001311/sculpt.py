#!/usr/bin/env python3
"""Deuel, Osmyn and Emily, House (271 South 200 East, Centerville).
Evidence: c.1878 west-facing two-story stone house random rubble, red brick quoins, gable roof, end chimneys removed, symmetrical facade simple cornice, stone lintels, transom+sidelights front door, 2-over-2 windows, front porch removed (metal awning + slab), c.1900 1.5-story rear wing brick enclosed north porch. Photo p.1 viewed (west facade 3 bays, awning porch).
MATCH: Nearest 8.9 m, score 31.1, 400 m2, margin 22.9; identity_held assumptive (below 34): trace merges house+rear wing (+ Harris house candidate north is separate GERS, see 98000639); model front block + rear wing subset.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Front stone block emphasised as 3-bay two-story west facade within merged trace; metal awning + slab (no full porch), brick quoins in trim contrast, transom/sidelights, lower brick rear wing with enclosed north porch distinct; cut invented side windows. End chimneys documented removed - none modelled.
"""
import math, sys
from pathlib import Path
REF = "97001311"; NAME = 'Deuel, Osmyn and Emily, House'; GERS = "3d552f77-baa4-40ac-8efc-269dd344c565"
ANG = 0; EAVE = 6.0; TOTAL = 8.4
WALL = [0.62, 0.58, 0.52, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stone"
ANCHOR = (-111.87611002, 40.91469772)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8760151, 40.9148098], [-111.8762269, 40.9148053], [-111.876223, 40.9147], [-111.876164, 40.9147013], [-111.8761622, 40.9146526], [-111.8762185, 40.9146515], [-111.8762153, 40.9145664], [-111.8760304, 40.9145703], [-111.8760345, 40.9146797], [-111.8760559, 40.9146792], [-111.8760575, 40.9147218], [-111.8760119, 40.9147227], [-111.8760151, 40.9148098]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("0103000000010000000d0000005753a3a110f85bc0b887ce7c1875444008d8fd1914f85bc08eda0e57187544403140a20914f85bc05bd3bce314754440af7b2b1213f85bc0e98da4ee1475444073bf9e0a13f85bc0c6191e56137544409c69c2f613f85bc061dee34c137544404f7056e913f85bc09e020583107544405193cfe110f85bc04b32bca310754440bcea01f310f85bc055e8723914754440f1fdc34c11f85bc06d2a41351475444098fa795311f85bc019f89b9a15754440095a379410f85bc054b428a2157544405753a3a110f85bc0b887ce7c18754440", *ANCHOR)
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

A = U0 + 0.4; B = A + 10.5; C = V0 + Dp * 0.28; D = C + 11.5  # front stone block
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 6.0, 8.4, axis="v")
    s.band(A, B, C, D, 0, 0.55); s.band(A, B, C, D, 5.65, 6.0)  # simple cornice
    quoins(s, A, B, C, D, 6.0)                                 # red-brick quoins (trim contrast)
    W(s, g["W"], [0.5], 1.2, 0.2, 2.75, "door")
    W(s, g["W"], [0.5], 1.5, 2.8, 3.2, "rect")                 # transom
    W(s, g["W"], [0.4, 0.6], 0.42, 0.5, 2.5, "rect")           # sidelights
    W(s, g["W"], [0.15, 0.85], 1.05, 0.95, 2.6, "rect")        # 3-bay facade
    W(s, g["W"], [0.15, 0.5, 0.85], 1.05, 3.85, 5.45, "rect")
    sparse(s, g, {"S": [0.3, 0.7], "N": [0.3, 0.7]})
    sparse(s, g, {"S": [0.3, 0.7], "N": [0.3, 0.7]}, h0=3.85, h1=5.4)
    # metal awning + slab where porch was removed
    s.box(A - 1.9, A + 0.05, (C + D) / 2 - 2.2, (C + D) / 2 + 2.2, 0, 0.42, "trim")
    s.roof_shed_u(A - 1.85, A + 0.15, (C + D) / 2 - 2.3, (C + D) / 2 + 2.3, 2.95, 3.45, mat="roof")
    for v in ((C + D) / 2 - 2.05, (C + D) / 2 + 2.05):
        s.column(A - 1.65, v, 0.42, 2.95, 0.07, "accent")      # thin metal posts
    s.steps(((A - 1.9, (C + D) / 2 + 0.95), (A - 1.9, (C + D) / 2 - 0.95)), 0.5, w=1.8, top=0.42, n=2)
    # c.1900 1.5-story brick rear wing, lower, trim phase material; enclosed north porch
    volm(s, B + 0.4, U1 - 0.5, C + 1.6, D - 1.6, 4.1, 6.2, axis="u", mat="trim")
    gw = R(B + 0.4, U1 - 0.5, C + 1.6, D - 1.6)
    sparse(s, gw, {"E": [0.3, 0.7], "S": [0.35, 0.7]})
    shedvol(s, B + 1.2, U1 - 1.2, D - 1.55, D + 0.6, 2.7, 3.5, high="S", mat="trim")
    gp = R(B + 1.2, U1 - 1.2, D - 1.55, D + 0.6)
    W(s, gp["N"], [0.25, 0.5, 0.75], 1.1, 0.9, 2.35, "rect")   # enclosed porch glazing
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.0/total 8.4 m from Section 7 stories + photo proportions; Overture height 4.892573356628418.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
