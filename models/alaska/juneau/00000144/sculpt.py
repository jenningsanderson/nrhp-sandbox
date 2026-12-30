#!/usr/bin/env python3
"""MacKinnon Apartments, Juneau (00000144). Evidence: Section 7 + Photos
pp.1-2. Rectangular three-story stucco wood-frame apartments (1925), originally
50x80 ft, rear addition 1959 to 50x100 ft, flat roof, dentils along cornice,
quoins at corners, central entry with bracketed flat hood, paired 6/1 windows.
Chosen footprint 20.8x15.8m matches the 50 ft width and 3-story height but is
shorter than 100 ft, flagged too-small. Origin = footprint anchor.Stage 5 fix: quoins rescaled to shallow alternating stucco blocks; exact documented seven-bay Franklin sequence; dentil row; proud openings, panelized walls, wall baseColorFactor. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "00000144"; NAME = 'MacKinnon Apartments'
GERS = "2a11e266-eb24-4c74-aa7b-24ee42502b92"
ANG = 132; EAVE = 9.6; TOTAL = 10.3
WALL = [0.76, 0.7, 0.62, 1]; ROOF = [0.36, 0.34, 0.33, 1]; ACCENT = [0.18, 0.2, 0.22, 1]; TEXTURE = "stucco"
ANCHOR = (-134.40617325, 58.30263975)
WKB = "0103000000010000000500000089a18b3cffcc60c0e9e1ba18b9264d405e031198fdcc60c046de8321bc264d401baf8a81ffcc60c050d6b9b3c0264d40474d052601cd60c0f2d9f0aabd264d4089a18b3cffcc60c0e9e1ba18b9264d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '2a11e266-eb24-4c74-aa7b-24ee42502b92', 'version': 3, 'outline': [[-134.4061568, 58.3025237], [-134.4059563, 58.3026163], [-134.4061897, 58.3027558], [-134.4063902, 58.3026632], [-134.4061568, 58.3025237]]},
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
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(0, 0))
    # === stage 1: footprint lock + massing ===
    seg_walls(s, -10.4, 10.4, -7.9, 7.9, 0, EAVE)
    s.box(-10.7, 10.7, -8.2, 8.2, EAVE, TOTAL, "roof")            # flat roof/parapet
    # === stage 2: openings/features ===
    front = ((-10.4, 7.9), (10.4, 7.9))                           # Third St front
    s.win(front, 0.5, 1.4, 0.2, 3.0, "door")
    for t in (0.43, 0.57):
        s.win(front, t, 0.8, 1.2, 2.9)
    for f in (1.2, 4.4, 7.6):
        for c in (0.14, 0.86):
            for k in (-0.025, 0.025):
                s.win(front, c + k, 0.95, f, f + 1.8)             # paired 6/1 at ends
    for f in (4.4, 7.6):
        for k in (-0.025, 0.025):
            s.win(front, 0.5 + k, 0.95, f, f + 1.8)               # central paired
        for t in (0.40, 0.60):
            s.win(front, t, 0.85, f, f + 1.8)
    side = ((10.4, 7.9), (10.4, -7.9))                            # Franklin St, seven bays
    # Stage 5: documented sequence L->R paired / two single / paired /
    # paired / single / paired / triple, identical on all three floors.
    for f in (1.2, 4.4, 7.6):
        for c, ks in ((0.09, (-0.028, 0.028)), (0.23, (-0.035, 0.035)),
                      (0.37, (-0.028, 0.028)), (0.51, (-0.028, 0.028)),
                      (0.65, (0.0,)), (0.79, (-0.028, 0.028)),
                      (0.93, (-0.045, 0.0, 0.045))):
            for k in ks:
                s.win(side, c + k, 0.8, f, f + 1.8)
    back = ((10.4, -7.9), (-10.4, -7.9))
    for f in (1.2, 4.4, 7.6):
        for t in (0.18, 0.42, 0.66, 0.88):
            s.win(back, t, 1.0, f, f + 1.8)
    for f in (1.2, 4.4, 7.6):
        for t in (0.3, 0.7):
            s.win(((-10.4, -7.9), (-10.4, 7.9)), t, 1.0, f, f + 1.8)
    # === stage 3: materials/refinement ===
    s.band(-10.4, 10.4, -7.9, 7.9, 9.15, 9.6, mat="trim", off=0.14)  # cornice
    for seg in (((-10.4, 7.9), (10.4, 7.9)), ((10.4, 7.9), (10.4, -7.9)),
                ((10.4, -7.9), (-10.4, -7.9)), ((-10.4, -7.9), (-10.4, 7.9))):
        s.brackets(seg, 9.15, n=36)                              # dentil row
    # Stage 5: quoins at stucco scale - shallow alternating corner blocks
    # (0.08 proud, long/short on alternate courses), not log notching.
    for su in (-1, 1):
        for sv in (-1, 1):
            for i in range(11):
                h0 = 0.75 + i * 0.78; lng = 0.62 if i % 2 == 0 else 0.34
                s.box(min(su*10.4, su*(10.4-lng)), max(su*10.4, su*(10.4-lng)),
                      min(sv*7.9, sv*8.0), max(sv*7.9, sv*8.0), h0, h0+0.52, "trim")
                s.box(min(su*10.4, su*10.5), max(su*10.4, su*10.5),
                      min(sv*7.9, sv*(7.9-(0.96-lng))), max(sv*7.9, sv*(7.9-(0.96-lng))),
                      h0, h0+0.52, "trim")
    s.box(-1.9, 1.9, 7.9, 9.1, 3.25, 3.5, "trim")                 # entry hood
    s.brackets(((-1.9, 8.6), (1.9, 8.6)), 3.25, n=3)
    s.steps(((-2.2, 7.9), (2.2, 7.9)), 0.5, w=2.4, top=0.4, n=2)
    s.band(-10.4, 10.4, -7.9, 7.9, 0, 0.7, mat="accent", off=0.06)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Three stories: eave 9.6m, parapet 10.3m; Overture height 7.78m is below 3-story stucco block in photo.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint too-small"}))
