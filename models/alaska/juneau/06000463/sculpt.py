#!/usr/bin/env python3
"""Juneau Memorial Library (06000463), now city museum. Evidence:
Section 7 + Photos pp.1-2. Two-story reinforced-concrete Neo-Classical Revival
building (1951), side-gable low-pitch roof, full-height pedimented porch
intersecting the facade, dentil frieze/cornice, circular red marble inlay in
pediment gable, inset trabeated entry, red marble panels. Point-in footprint
(84m2) is small for the building, flagged too-small. Origin = anchor.Stage 5 fix: two storeys at full height inside too-small footprint, low-pitch roof; red marble accent material (roundel, 4 panels, 1951 inlay); dentils, glass blocks, 18-pane NE window; proud openings, wall baseColorFactor. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "06000463"; NAME = 'Juneau Memorial Library'
GERS = "4f64581e-871a-4feb-a113-4764f1f78246"
ANG = 134; EAVE = 6.9; TOTAL = 8.3
WALL = [0.84, 0.82, 0.78, 1]; ROOF = [0.38, 0.37, 0.36, 1]; ACCENT = [0.48, 0.14, 0.12, 1]; TEXTURE = "stucco"  # accent = red marble; glazing uses roof mat
ANCHOR = (-134.41298383333333, 58.30321216666667)
WKB = "01030000000100000007000000ccd1e3f736cd60c0f4c308e1d1264d405ab741ed37cd60c0a19dd32cd0264d40f5f1d07737cd60c025b03907cf264d401955867137cd60c0f52b9d0fcf264d404966f50e37cd60c08ba9f413ce264d40a33ec91d36cd60c03cd862b7cf264d40ccd1e3f736cd60c0f4c308e1d1264d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '4f64581e-871a-4feb-a113-4764f1f78246', 'version': 4, 'outline': [[-134.41296, 58.30328], [-134.413077, 58.303228], [-134.413021, 58.303193], [-134.413018, 58.303194], [-134.412971, 58.303164], [-134.412856, 58.303214], [-134.41296, 58.30328]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
    footprint_from_wkb, uv_transform, ModelSpec, write_model, P)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def seg_walls(s, u0, u1, v0, v1, h0, h1, sides="NESW", mat="wall"):
    """Walls in ~4m panels so renderers sort openings correctly."""
    if (u1 - u0) >= (v1 - v0):
        n = max(1, int((u1 - u0) / 4) + 1)
        for i in range(n):
            a, b = u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "NS" or (c == "W" and i == 0) or (c == "E" and i == n - 1))
            s.walls(a, b, v0, v1, h0, h1, mat=mat, sides=sd)
    else:
        n = max(1, int((v1 - v0) / 4) + 1)
        for i in range(n):
            a, b = v0 + (v1 - v0) * i / n, v0 + (v1 - v0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "EW" or (c == "S" and i == 0) or (c == "N" and i == n - 1))
            s.walls(u0, u1, a, b, h0, h1, mat=mat, sides=sd)


install_panelization(Builder, [True, 1.7])  # stage 5: panelized walls (painter-sort)

def proud_windows(s, centre=(0, 0)):
    """Stage 5: openings as shallow proud boxes offset outward; flat polys
    were diagonal-clipped by centroid-sorted (painter) renderers."""
    orig = s.win
    def win(seg, t, w, h0, h1, kind="rect", mat="accent"):
        if kind not in ("rect", "door", "gothic"):
            return orig(seg, t, w, h0, h1, kind, mat)
        cu = seg[0][0] + (seg[1][0] - seg[0][0]) * t
        cv = seg[0][1] + (seg[1][1] - seg[0][1]) * t
        du, dv = seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]
        L = math.hypot(du, dv) or 1; tu, tv = du / L, dv / L
        nu, nv = tv, -tu
        if (cu - centre[0]) * nu + (cv - centre[1]) * nv < 0: nu, nv = -nu, -nv
        def bx(half_w, off, half_d, a, b, m):
            pts = [(cu + nu * (off + sn * half_d) + tu * st * half_w,
                    cv + nv * (off + sn * half_d) + tv * st * half_w)
                   for sn in (-1, 1) for st in (-1, 1)]
            c = [(pts[0], a), (pts[1], a), (pts[3], a), (pts[2], a),
                 (pts[0], b), (pts[1], b), (pts[3], b), (pts[2], b)]
            for f in ((3, 2, 6, 7), (1, 0, 4, 5), (2, 0, 4, 6), (1, 3, 7, 5), (7, 6, 5, 4)):
                s.B.g.quad(m, *[P(s.T(*c[i][0]), c[i][1]) for i in f])
        if kind == "gothic":
            bx(w / 2 + 0.14, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
            bx(w / 2, 0.09, 0.09, h0, h1 - w * 0.5, mat)
            bx(0.035, 0.17, 0.03, h0, h1 - w * 0.35, "trim")
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
            for half, off, hh, m in ((w/2+0.14, 0.12, h1+0.07, "trim"), (w/2, 0.18, h1, mat)):
                a = (cu - tu*half + nu*off, cv - tv*half + nv*off)
                b = (cu + tu*half + nu*off, cv + tv*half + nv*off)
                cc = (cu + nu*off, cv + nv*off)
                s.B.g.triangle(m, P(s.T(*a), h1 - w*0.5), P(s.T(*b), h1 - w*0.5), P(s.T(*cc), hh))
            return
        bx(w / 2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")  # surround
        bx(w / 2, 0.09, 0.09, h0, h1, mat)                          # sash/leaf
        bx(0.035, 0.17, 0.03, h0, h1, "trim")                       # mullion/stile
        if kind == "rect":
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win


def build():
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(0, -1))
    # === stage 1: footprint lock + massing ===
    # Stage 5: documented two storeys at full height inside the too-small
    # footprint (plan stays footprint-scale, proportions do not): raised
    # basement + tall main floor + frieze, low-pitch side gable.
    seg_walls(s, -4.8, 4.8, -5.8, 1.6, 0, EAVE)                        # main block in footprint
    s.roof_gable(-4.8, 4.8, -5.8, 1.6, EAVE, 8.0, axis="u", over=0.4)  # low pitch
    seg_walls(s, -2.3, 2.3, 1.6, 3.1, 0, EAVE, sides="EW")             # full-height porch cheeks
    s.roof_gable(-2.3, 2.3, 1.2, 3.3, EAVE, TOTAL, axis="v", over=0.35)  # pediment
    # === stage 2: openings/features ===
    front = ((-4.8, 1.6), (4.8, 1.6))
    for t in (0.14, 0.86):
        s.win(front, t, 1.3, 1.5, 4.7, mat="roof")               # tall main-floor windows
        s.win(front, t, 1.1, 5.1, 6.1, mat="roof")               # second-storey reading
    s.win(((-2.3, 3.1), (2.3, 3.1)), 0.5, 1.8, 0.55, 4.2, "door", mat="roof")  # inset entry
    # NE side: large trabeated window, 18 panes 3 across x 6 down (Section 7)
    s.win(((4.8, 1.6), (4.8, -5.8)), 0.38, 2.4, 1.5, 5.7, mat="roof")
    for k in (-0.4, 0.4):
        s.box(4.8, 5.02, -1.21 + k - 0.035, -1.21 + k + 0.035, 1.5, 5.7, "trim")
    for i in range(1, 6):
        hh = 1.5 + i * 0.7
        s.box(4.8, 5.02, -2.41, -0.01, hh - 0.035, hh + 0.035, "trim")
    s.win(((4.8, 1.6), (4.8, -5.8)), 0.82, 1.1, 2.2, 4.6, mat="roof")
    for t in (0.3, 0.65):
        s.win(((-4.8, -5.8), (-4.8, 1.6)), t, 1.2, 1.5, 4.7, mat="roof")
    back = ((4.8, -5.8), (-4.8, -5.8))
    for t in (0.25, 0.5, 0.75):
        s.win(back, t, 1.2, 1.5, 4.7, mat="roof")
    # basement glass-block rows (4x4 blocks, Section 7) on front/sides
    for seg in (front, ((4.8, 1.6), (4.8, -5.8)), ((-4.8, -5.8), (-4.8, 1.6))):
        for t in (0.18, 0.5, 0.82):
            s.win(seg, t, 0.85, 0.35, 1.05, mat="trim")
    # === stage 3: materials/refinement ===
    for u in (-2.05, 2.05):                                       # porch columns, full height
        s.column(u, 3.05, 0.55, EAVE, r=0.19)
    s.band(-4.8, 4.8, -5.8, 1.6, 6.35, EAVE, mat="trim", off=0.13)  # cornice + frieze
    for seg in (((-4.8, 1.6), (4.8, 1.6)), ((4.8, 1.6), (4.8, -5.8)),
                ((-4.8, -5.8), (-4.8, 1.6))):
        s.brackets(seg, 6.35, n=22)                              # dentil row
    # Stage 5: red marble as its own accent material (roundel, four panels
    # above the entrance, 1951 square inlay) - was dark accent before.
    s.win(((-2.3, 3.32), (2.3, 3.32)), 0.5, 0.95, 7.05, 8.0, "disc", mat="accent")
    for u in (-1.65, -0.55, 0.55, 1.65):
        s.box(u - 0.42, u + 0.42, 3.08, 3.24, 4.55, 5.75, "accent")  # 4 panels over entry
    s.box(2.28, 2.44, 2.15, 2.85, 2.4, 3.1, "accent")            # 1951 inlay, NE cheek
    s.steps(((-2.3, 3.1), (2.3, 3.1)), 0.5, w=3.2, top=0.55, n=4)
    s.band(-4.8, 4.8, -5.8, 1.6, 0, 0.3, mat="roof", off=0.06)   # green-painted foundation
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Two-story concrete library: eave 6.9m, low side-gable ridge 8.0m, pediment 8.3m (Section 7 two storeys; plan footprint-scale, too-small). Overture height 3.97m.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint too-small"}))
