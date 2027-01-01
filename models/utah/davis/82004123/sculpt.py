#!/usr/bin/env python3
"""Layton, John Henry, House (683 W. Gentile St., West Layton).
Evidence: Two-story red brick L-plan pattern-book house, stone foundation, intersecting gables capped by pyramid roof section, second-story porch in pyramid NW corner, beveled three-part bay east half of facade, one-story porch across west half, rear one-story kitchen gable + c.1918 hip sleeping porch SE, three chimneys (tall ornamented east cross-gable), yellow-brick relieving arches/belt courses, white wood ornament/sunburst gable. Photo p.1 viewed (facade).
MATCH: Nearest candidate 12.7 m, score 27.3, 90 m2, margin 26.5; accepted assumptively, identity_held: footprint is small for the documented L-plan house (likely main block only, porches/rear wings untraced), so model fills main block + cross gable and does not invent the missing trace. Next candidate 39 m/211 m2 north across Gentile rejected (wrong side/size).
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Enlarged pyramid cap at gable intersection, second-story NW porch volume (deck/columns/rail/shed roof), beveled three-part bay (prism, not squared) on east half of facade, one-story porch west half only, yellow-brick belt bands in trim, chimneys seated on ridges; identity/footprint extent remains HELD (90 m2 main-block trace).
"""
import math, sys
from pathlib import Path
REF = "82004123"; NAME = 'Layton, John Henry, House'; GERS = "9451086a-76f0-4fc9-aaa5-845849873af2"
ANG = 0; EAVE = 6.2; TOTAL = 9.0
WALL = [0.6, 0.28, 0.2, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.97818944, 41.05991216)
FOOTPRINTS = [{"gersId": GERS, "version": 1, "outline": [[-111.9781419, 41.0599571], [-111.9782706, 41.0599563], [-111.9782698, 41.0598847], [-111.9781805, 41.0598852], [-111.9781804, 41.0598722], [-111.978141, 41.0598725], [-111.9781419, 41.0599571]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("010300000001000000070000003ad67be099fe5bc0ddd49bacac874440da684afc9bfe5bc037d8e5a5ac874440876aeff89bfe5bc0f003464daa8744406f4562829afe5bc0d8c17751aa874440a5e5f6819afe5bc044786ae4a98744401c78b5dc99fe5bc002b7eee6a98744403ad67be099fe5bc0ddd49bacac874440", *ANCHOR)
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

A = U0 + 0.3; B = U1 - 0.3; C = V0 + 0.3; D = V1 - 0.3
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 6.2, 8.7, axis="u")                    # main L-plan block (trace subset)
    volm(s, A + Wd * 0.32, B - Wd * 0.18, C, D, 6.0, 8.5, axis="v")  # cross gable
    s.pyramid(CU + 0.7, CV, 3.1, 3.1, 7.3, 9.6)                # enlarged pyramid cap
    s.band(A, B, C, D, 0, 0.55, mat="trim")                    # stone foundation
    for z in (2.95, 5.75): s.band(A, B, C, D, z, z + 0.28)     # yellow-brick belt courses
    W(s, g["S"], [0.28], 1.15, 0.25, 2.6, "door")
    W(s, g["S"], [0.08], 0.95, 0.95, 2.55, "arch")
    W(s, g["S"], [0.14, 0.42], 0.95, 3.85, 5.4, "rect")
    sparse(s, g, {"N": [0.25, 0.6], "W": [0.3, 0.7], "E": [0.3, 0.7]})
    sparse(s, g, {"N": [0.25, 0.6], "W": [0.3, 0.7]}, h0=3.85, h1=5.35)
    # beveled three-part bay, east half of south facade
    bx0, bx1 = CU + 0.9, B - 0.5
    bay(s, [(bx0, C + 0.05), (bx0 + 0.75, C - 1.15), (bx1 - 0.75, C - 1.15), (bx1, C + 0.05)], 5.9)
    s.win(((bx0 + 0.75, C - 1.15), (bx1 - 0.75, C - 1.15)), 0.5, 1.15, 0.95, 2.6, "rect")
    s.win(((bx0 + 0.75, C - 1.15), (bx1 - 0.75, C - 1.15)), 0.5, 1.15, 3.85, 5.4, "rect")
    s.win(((bx0, C + 0.05), (bx0 + 0.75, C - 1.15)), 0.5, 0.7, 0.95, 2.6, "rect")
    s.win(((bx1, C + 0.05), (bx1 - 0.75, C - 1.15)), 0.5, 0.7, 0.95, 2.6, "rect")
    # one-story porch across west half only
    porch2(s, A - 0.1, CU + 0.6, C - 2.15, C + 0.05, 0.55, 3.25, "S", 4, r=0.14, roof="hip")
    # second-story porch in NW corner of pyramid
    porch2(s, A - 0.1, A + 3.6, D - 0.05, D + 2.0, 3.15, 5.95, "N", 3, r=0.13, roof="shed")
    s.box(A - 0.1, A + 3.6, D - 0.05, D + 2.0, 2.85, 3.15, "trim")
    for u in (A + 0.35, A + 3.25): s.column(u, D + 1.65, 0.55, 2.85, 0.13, "trim")
    W(s, g["N"], [0.2], 1.05, 3.3, 5.6, "door")
    s.chimney(B - 0.7, CV, 7.2, 9.5, 0.85)                     # tall east cross-gable chimney
    s.chimney(A + 0.7, CV, 7.2, 9.3, 0.75); s.chimney(CU + 2.2, D - 0.7, 7.0, 9.1, 0.75)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.2/total 9.0 m from Section 7 stories + photo proportions; Overture height 5.0.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
