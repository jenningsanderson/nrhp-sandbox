#!/usr/bin/env python3
"""Stewart, LeConte, House (172 W. 100 South, Kaysville).
Evidence: 1922 1.5-story English/Tudor Revival cottage, frame pebbled stucco, asymmetrical facade, steeply pitched gablet roof, rounded-arch openings, rear shed dormer small casements, brick sills, grouped inset casements at corners, hood molding over door, brick chimney south elevation west of door; studio+garage behind (separate, merged in trace). Photo p.1 viewed (steep roof, tall chimney, arched door).
MATCH: Nearest 18.3 m, score 21.7, 269 m2; identity_held: trace merges house (west ~10x10 m) with studio/garage east/south; model house subset only, merged remainder not filled.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean, never
the NRHP point. No procedural generator; explicit dimensions from evidence
above, sculpt_lib primitives only. Stages: massing()/openings()/materials();
build() = final candidate. Unseen elevations follow documented bay rhythm.Stage-5 fix: House subset only (studio/garage remainder unfilled): gablet roof, tall brick chimney seated on south elevation from ground through roof west of door, grouped corner casements, arched door + two arch windows only, rear shed dormer; deleted invented dense arched side windows.
"""
import math, sys
from pathlib import Path
REF = "96000721"; NAME = 'Stewart, LeConte, House'; GERS = "0c855572-e899-44e5-9017-b6df21ac0655"
ANG = 0; EAVE = 3.6; TOTAL = 7.2
WALL = [0.85, 0.8, 0.7, 1]; ROOF = [0.3, 0.28, 0.27, 1]; ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "stucco"
ANCHOR = (-111.94170829, 41.03401961)
FOOTPRINTS = [{"gersId": GERS, "version": 1, "outline": [[-111.9417164, 41.0340277], [-111.9417143, 41.0341134], [-111.9418296, 41.0341151], [-111.9418318, 41.0340252], [-111.9417674, 41.0340243], [-111.9417679, 41.0340041], [-111.9416955, 41.0340031], [-111.9416974, 41.0339262], [-111.9415285, 41.0339239], [-111.941526, 41.034025], [-111.9417164, 41.0340277]]}]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
                        footprint_from_wkb, uv_transform, ModelSpec, write_model)
PTS = footprint_from_wkb("0103000000010000000b000000d706dd1445fc5bc03d5409055b8444403c2b0e0c45fc5bc07dadf0d35d844440e899a8ef46fc5bc05f6633e25d8444404dd5e2f846fc5bc0b49e10f05a84444018dcc5ea45fc5bc078e283e85a8444400cbbdeec45fc5bc007b7103f5a84444095d233bd44fc5bc0373bad365a8444409bee2bc544fc5bc021bd97b15784444020f0c00042fc5bc0c1864c9e578444405b9544f641fc5bc08a1f63ee5a844440d706dd1445fc5bc03d5409055b844440", *ANCHOR)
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

A = U0 + 0.4; B = A + 10.0; C = V1 - 10.2; D = V1 - 0.4  # house subset ~10x10 m
def build():
    s = new_sculptor(); g = R(A, B, C, D)
    volm(s, A, B, C, D, 3.6, 7.2, axis="u")                    # steep gable roof
    s.band(A, B, C, D, 0, 0.5)
    # gablet: small cross-gable breaking ridge near west end
    volm(s, A + 1.1, A + 4.1, CV - 1.5, CV + 1.5, 6.15, 7.75, axis="v", mat="trim", h0=5.2)
    W(s, g["S"], [0.58], 1.15, 0.2, 2.75, "arch")              # arched door + hood molding
    s.band(A + 4.9, A + 6.9, C - 0.12, C + 0.12, 2.8, 3.05)
    W(s, g["S"], [0.86], 1.0, 0.95, 2.6, "arch")
    # grouped inset casements at corners (pairs), south + east
    for t in (0.07, 0.17): W(s, g["S"], [t], 0.62, 1.0, 2.5, "rect")
    for t in (0.1, 0.22, 0.78, 0.9): W(s, g["E"], [t], 0.62, 1.0, 2.5, "rect")
    sparse(s, g, {"W": [0.35, 0.65], "N": [0.3, 0.7]})
    # tall brick chimney on south elevation, west of door, ground to above ridge
    s.box(A + 3.45, A + 4.25, C - 0.65, C + 0.25, 0, 7.9, "roof")  # brick chimney
    s.box(A + 3.22, A + 4.48, C - 0.88, C + 0.38, 7.55, 7.9, "trim")
    s.box(A + 3.2, A + 4.5, C - 0.9, C + 0.4, 0, 0.6, "trim")
    # rear shed dormer, small casements
    shedvol(s, A + 2.2, B - 2.2, D - 2.6, D + 0.05, 3.35, 4.65, high="S", mat="trim")
    gd = R(A + 2.2, B - 2.2, D - 2.6, D + 0.05)
    W(s, gd["N"], [0.25, 0.5, 0.75], 0.8, 3.65, 4.45, "rect")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.6/total 7.2 m from Section 7 stories + photo proportions; Overture height None.',
                 photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF, write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5))
if __name__ == "__main__":
    main()
