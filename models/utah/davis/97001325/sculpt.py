#!/usr/bin/env python3
"""Taylor, John W., Janet (Nettie), and May Rich, House (49 East 500 North, Farmington).
Evidence: c.1901 two-story red brick foursquare faces south attached north to c.1878 one-story adobe stucco house low hip roof, full-width front porch hip roof four massive square brick piers, sidelights diamond muntins + leaded transom main door, first-floor fixed panes dentil trim, second-floor paired 1-over-1, concrete lintels/sills, large west chimney + two east chimneys, 1920s frame garage east + addition west. Photo p.1 viewed (south foursquare facade + porch piers).
MATCH: REASSIGNED identity_held: NRHP point is ~1 km west of 49 E 500 North, candidates there rejected. Farmington grid (Leonard-Taylor 94 E 500 North at lat 40.98843) puts this 216 m2 wide footprint at 49-East frontage with E/W additions; accepted assumptively by address-grid/size convergence.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: Separated attached one-story adobe north house (stucco trim, low hip, phase break) from two-story brick foursquare; four massive square brick porch piers with rail, paired upper windows, diamond sidelights + leaded transom, chimneys seated; identity remains HELD.
"""
import math, sys
from pathlib import Path
REF = "97001325"; NAME = 'Taylor, John W., Janet (Nettie), and May Rich, House'; GERS = "3cf98795-50a3-4cfc-a3e5-a9271794b093"
ANG = 0; EAVE = 6.4; TOTAL = 9.2
WALL = [0.6, 0.28, 0.2, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-111.88659492, 40.98846344)
FOOTPRINTS = [{"gersId": GERS, "version": 3, "outline": [[-111.8866802, 40.9885078], [-111.8866841, 40.9884014], [-111.886467, 40.9883969], [-111.8864631, 40.9885033], [-111.8866802, 40.9885078]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("01030000000100000005000000b0404f5ebff85bc0a36b706c877e444086d8aa6ebff85bc00a29e4ef837e4440ed7e15e0bbf85bc0e07b24ca837e444017e7b9cfbbf85bc079beb046877e4440b0404f5ebff85bc0a36b706c877e4440", *ANCHOR)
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

A = U0 + 0.5; B = U1 - 0.5; C = V0 + 0.5; D = C + 9.8  # foursquare, south front
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 6.4, 9.2, hip=True, inset=3.6)
    s.band(A, B, C, D, 0, 0.55, mat="trim"); s.band(A, B, C, D, 6.05, 6.4)
    W(s, g["S"], [0.5], 1.2, 0.2, 2.75, "door")
    s.win(g["S"], 0.5, 1.7, 2.8, 3.25, "arch")                 # leaded transom
    for t in (0.405, 0.595):
        W(s, g["S"], [t], 0.42, 0.55, 2.6, "rect")             # sidelights
        s.win(g["S"], t, 0.34, 1.35, 1.95, "disc", mat="trim")  # diamond muntin lights
    W(s, g["S"], [0.16, 0.84], 1.45, 0.9, 2.7, "rect")         # fixed panes, dentil trim
    s.band(A + 0.8, B - 0.8, C - 0.12, C + 0.12, 2.72, 2.95)
    for t in (0.14, 0.26, 0.74, 0.86):                         # paired upper windows
        W(s, g["S"], [t], 0.82, 3.95, 5.6, "rect")
    W(s, g["S"], [0.5], 1.0, 3.95, 5.6, "rect")
    sparse(s, g, {"E": [0.3, 0.7], "W": [0.3, 0.7]})
    sparse(s, g, {"E": [0.3, 0.7], "W": [0.3, 0.7]}, h0=3.95, h1=5.55)
    s.chimney(A + 0.7, (C + D) / 2, 6.8, 9.85, 0.95)           # large west chimney, seated
    s.chimney(B - 0.7, C + 2.6, 6.8, 9.7, 0.8); s.chimney(B - 0.7, D - 2.6, 6.8, 9.7, 0.8)
    # full-width porch, four massive square brick piers
    porch2(s, A - 0.1, B + 0.1, C - 2.5, C + 0.05, 0.6, 3.55, "S", 4, r=0.3, roof="hip", square=True, mat="wall")
    s.steps(((CU - 1.05, C - 2.5), (CU + 1.05, C - 2.5)), 0.5, w=2.0, top=0.6, n=3)
    # attached c.1878 one-story adobe house north, stucco, low hip, separated
    volm(s, A + 1.6, B - 1.6, D + 0.45, V1 - 0.4, 3.25, 5.0, hip=True, inset=2.4, mat="trim")
    ga = R(A + 1.6, B - 1.6, D + 0.45, V1 - 0.4)
    W(s, ga["N"], [0.5], 1.05, 0.2, 2.45, "door")
    sparse(s, ga, {"N": [0.18, 0.82], "E": [0.5], "W": [0.5]})
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 6.4/total 9.2 m from Section 7 stories + photo proportions; Overture height 4.775515556335449.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
