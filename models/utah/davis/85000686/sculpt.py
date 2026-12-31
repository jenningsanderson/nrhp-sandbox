#!/usr/bin/env python3
"""Farmington Tithing Office (108 N. Main St., Farmington).
Evidence: 1907-09 one-story brick tithing office Type No.3: pyramid roof (extended to hip over 1960s rear fire-station addition), projecting gabled pavilion centered on facade with round-arch opening + semicircular vent + corner pilasters, paired 1-over-1 windows each side, string course, brick dentils, rock-faced relieving arches, small domed cupola, two angled doors under pavilion, two fire bays south side of addition. Photo p.1 viewed (west facade).
MATCH: REASSIGNED: NRHP point is ~1.0 km north of 108 N Main (at 400-North latitude); all listed candidates there rejected. True building at Main/100 North corner (secondary coords 40.982389,-111.887139) is this 270 m2 footprint 26x12 m, centroid 2 m from those coords, west facade to Main; accepted by address/corner/size convergence.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Enlarged projecting pavilion to photo scale (round-arch opening, semicircular vent, corner pilasters, angled doors), pyramid roof over office block distinct from lower fire-station addition hip with phase break, larger domed cupola, paired facade windows, two fire bays on south addition; cut dense side windows. Secondary-coords source not found in cache (see README note).
"""
import math, sys
from pathlib import Path
REF = "85000686"; NAME = 'Farmington Tithing Office'; GERS = "8d60fd15-87db-47ae-83fa-440a19affe8e"
ANG = 0; EAVE = 4.2; TOTAL = 7.4
WALL = [0.56, 0.3, 0.22, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.88715082, 40.98240133)
FOOTPRINTS = [{"gersId": GERS, "version": 3, "outline": [[-111.8869688, 40.9824481], [-111.8872352, 40.9824487], [-111.8872353, 40.982417], [-111.887254, 40.982417], [-111.8872541, 40.9823737], [-111.8872359, 40.9823737], [-111.887236, 40.9823432], [-111.8869693, 40.9823425], [-111.8869688, 40.9824481]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000009000000a224c918c4f85bc038c2fddbc07d44400bf72576c8f85bc0b53f06e1c07d4440d5569176c8f85bc068041bd7bf7d4440b14f00c5c8f85bc068041bd7bf7d44407caf6bc5c8f85bc0aaf9e06bbe7d444093951579c8f85bc0aaf9e06bbe7d44405ef58079c8f85bc058b9066cbd7d44409603e21ac4f85bc0467c2766bd7d4440a224c918c4f85bc038c2fddbc07d4440", *ANCHOR)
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

A = U0 + 0.4; B = A + 11.5; C = V0 + 0.4; D = V1 - 0.4  # office block, west facade
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 4.2, 4.2)                              # office walls
    s.pyramid((A + B) / 2, CV, (B - A) / 2 + 0.35, (D - C) / 2 + 0.35, 4.2, 7.5)  # pyramid roof
    s.band(A, B, C, D, 0, 0.55); s.band(A, B, C, D, 3.55, 3.85)  # string course
    s.band(A, B, C, D, 3.95, 4.2, mat="roof")                  # dentil course band
    # paired 1-over-1 windows each side of pavilion, relieving arches
    for t in (0.13, 0.27, 0.73, 0.87):
        W(s, g["W"], [t], 0.85, 1.0, 3.1, "arch")
    sparse(s, g, {"S": [0.25, 0.55], "N": [0.25, 0.55]})
    # projecting gabled pavilion, photo scale
    pa, pc, pd = A - 1.7, CV - 2.6, CV + 2.6
    volm(s, pa, A + 1.0, pc, pd, 4.5, 6.3, axis="u")
    gp = R(pa, A + 1.0, pc, pd)
    W(s, gp["W"], [0.5], 1.9, 0.25, 3.5, "arch")               # round-arch opening
    W(s, gp["W"], [0.5], 1.15, 3.75, 4.85, "disc")             # semicircular vent
    for v in (pc + 0.25, pd - 0.25):                           # corner pilasters
        s.box(pa - 0.12, pa + 0.34, v - 0.23, v + 0.23, 0, 4.5, "trim")
    for v, sgn in [(pc + 0.9, 1), (pd - 0.9, -1)]:             # angled doors under pavilion
        s.win(((pa + 0.15, v), (A + 0.6, v + sgn * 0.9)), 0.5, 1.0, 0.2, 2.5, "door")
    s.steps(((pa - 0.05, CV - 1.1), (pa - 0.05, CV + 1.1)), 0.5, w=2.1, top=0.4, n=2)
    # larger domed cupola on pyramid
    s.cyl((A + B) / 2, CV, 1.15, 6.7, 8.15, mat="trim", seg=12)
    s.cone((A + B) / 2, CV, 1.4, 8.15, 9.35, seg=12)
    s.cyl((A + B) / 2, CV, 0.16, 9.3, 9.85, mat="trim", seg=8)
    # 1960s fire-station addition east: lower hip, phase break, fire bays south
    volm(s, B + 0.4, U1 - 0.4, C + 0.5, D - 0.5, 3.9, 6.1, hip=True, inset=3.4, mat="trim")
    ga = R(B + 0.4, U1 - 0.4, C + 0.5, D - 0.5)
    for t in (0.3, 0.7):
        W(s, ga["S"], [t], 3.1, 0.15, 3.35, "door")            # fire bays
    sparse(s, ga, {"N": [0.3, 0.7], "E": [0.5]})
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 4.2/total 7.4 m from Section 7 stories + photo proportions; Overture height 4.804487228393555.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
