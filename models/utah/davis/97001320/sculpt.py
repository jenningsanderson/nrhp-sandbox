#!/usr/bin/env python3
"""Smith--Larsen House (280 E. Center St., Centerville).
Evidence: c.1886 brick 1.5-story remade Bungalow c.1911: gable roof ridge parallel Center St, central front dormer Palladian diamond-light window, end-wall chimneys, roof edge bends to shed over full-width front porch three square columns, shingled upper gable ends, segmental-arch ground windows, door just off center flanked windows, rear hip one-story brick portion, west shed addition drop siding. Photo p.1 viewed (north porch + dormer).
MATCH: Nearest 7.0 m, score 33.0, 165 m2, margin 10.1; identity_held assumptive (just below 34, corner-lot convergence).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Enlarged central front dormer with Palladian diamond-light window, main roof bending to shed over full-width porch on three square columns, shingled upper gable ends (roof material), segmental-arch ground windows, rear hip portion + west shed addition distinct. Painted-wall colour not documented in cached text (B&W photos) - brick kept, not invented. Identity remains HELD.
"""
import math, sys
from pathlib import Path
REF = "97001320"; NAME = 'Smith--Larsen House'; GERS = "e2dcf369-f113-42ba-9987-1bf94bd0f15d"
ANG = 0; EAVE = 4.2; TOTAL = 7.0
WALL = [0.56, 0.3, 0.22, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.87486546, 40.91648226)
FOOTPRINTS = [{"gersId": GERS, "version": 2, "outline": [[-111.8749042, 40.9165189], [-111.8749056, 40.9164837], [-111.8749445, 40.9164846], [-111.8749475, 40.9164084], [-111.874768, 40.9164043], [-111.8747641, 40.9165015], [-111.8748258, 40.9165029], [-111.8748252, 40.9165171], [-111.8749042, 40.9165189]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("0103000000010000000900000084882f6efef75bc03cd5c67d5075444096c50e74fef75bc096687f564f7544402a543717fff75bc0d1240c5e4f754440e38dcc23fff75bc0cde3d5de4c75444097e5eb32fcf75bc0f73471bc4c754440c04d9022fcf75bc0139ed0eb4f7544409c2c5a25fdf75bc036188ff74f754440deedd522fdf75bc0c55cad6e5075444084882f6efef75bc03cd5c67d50754440", *ANCHOR)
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

A = U0 + 0.5; B = U1 - 0.5; C = V0 + 0.5; D = C + 9.6  # main block, north front
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 4.2, 7.0, axis="u", gable="roof")      # shingled gable ends
    s.band(A, B, C, D, 0, 0.55); s.band(A, B, C, D, 3.9, 4.2)
    W(s, g["N"], [0.46], 1.15, 0.2, 2.65, "door")              # door just off center
    W(s, g["N"], [0.15, 0.78], 1.05, 0.95, 2.6, "arch")        # segmental-arch windows
    sparse(s, g, {"E": [0.35, 0.7], "W": [0.35, 0.7], "S": [0.3, 0.7]}, kind="arch")
    s.chimney(A + 0.65, (C + D) / 2, 5.6, 7.65, 0.85)          # end-wall chimneys, seated
    s.chimney(B - 0.65, (C + D) / 2, 5.6, 7.65, 0.85)
    # enlarged central dormer, Palladian diamond-light window, shingled cheeks
    volm(s, CU - 1.65, CU + 1.65, D - 2.5, D + 0.25, 6.05, 7.35, axis="v", mat="roof", gable="roof", h0=4.0)
    palladian(s, ((CU - 1.65, D + 0.25), (CU + 1.65, D + 0.25)), 0.5, 2.5, 4.45, 6.15)
    s.win(((CU - 0.3, D + 0.28), (CU + 0.3, D + 0.28)), 0.5, 0.42, 5.15, 5.75, "disc", mat="trim")  # diamond light
    # roof bends to shed over full-width front porch, three square columns
    porch2(s, A - 0.1, B + 0.1, D - 0.05, D + 2.35, 0.55, 3.55, "N", 3, r=0.21, roof="shed", square=True)
    s.roof_shed_v(A - 0.1, B + 0.1, D - 1.6, D + 0.1, 4.55, 3.95)  # bent roof edge into porch shed
    s.steps(((A + (B - A) * 0.46 - 1.0, D + 2.35), (A + (B - A) * 0.46 + 1.0, D + 2.35)), 0.5, w=1.9, top=0.55, n=3)
    # rear one-story hip portion + west shed addition, phase breaks
    volm(s, A + 2.2, B - 2.2, V0 + 0.4, C - 0.4, 3.2, 5.0, hip=True, inset=2.2, mat="trim")
    shedvol(s, U0 + 0.3, A + 2.4, C + 1.2, D - 1.2, 2.7, 3.6, high="E", mat="trim")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.2/total 7.0 m from Section 7 stories + photo proportions; Overture height 5.950460910797119.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
