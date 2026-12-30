#!/usr/bin/env python3
"""Whitney Section House, Wasilla (04001106). Evidence: 'rectangular, one-story frame buildings with open platform porches... roofs were gabled with eaves projecting and rafters exposed... double-sash windows evenly spaced'; T-shaped after 1930s bathroom addition 'originally measured 24 by 36 feet... 12 by 16 foot addition'; moved twice, now at Museum of Alaska Transportation and Industry, Wasilla Photo p.1: white siding, metal gable roof, tall double-sash windows, door on long wall, WHITNEY sign on gable, lower rear wing
Match: nearest candidate 172m2/25.8x6.7m at 24m (museum site, 3400 W Neuser Dr) vs documented 24x36ft + 12x16ft addition (~98m2): footprint too-big/merged museum row, documented T/L house modeled inside it. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "04001106"; NAME = 'Whitney Section House'
GERS = "d8bd0bc3-8558-4d12-a700-a3e3897a6a2d"
ANG = 0.8; EAVE = 3.2; TOTAL = 5.2
WALL = [0.86, 0.85, 0.81, 1]; ROOF = [0.52, 0.53, 0.52, 1]; ACCENT = [0.18, 0.2, 0.22, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.54481739999997, 61.57773626666667)
WKB = "01030000000100000007000000225b4c2271b162c0548b8862f2c94e40367925246db162c0aebce47ff2c94e40b0e831256db162c024bf34fbf2c94e40398721286db162c059428875f4c94e402569482671b162c000112c58f4c94e409cca582371b162c030c912e7f2c94e40225b4c2271b162c0548b8862f2c94e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'd8bd0bc3-8558-4d12-a700-a3e3897a6a2d', 'version': 1, 'outline': [[-149.5450603, 61.5777095], [-149.5445729, 61.577713], [-149.5445734, 61.5777277], [-149.5445748, 61.5777728], [-149.5450622, 61.5777693], [-149.5450608, 61.5777253], [-149.5450603, 61.5777095]]},
]
U0, U1, V0, V1 = -8.0, 3.0, -3.2, 3.2  # main block, footprint UV metres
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

def proud_windows(s, centre=(0, 0)):
    """Stage-5 lesson: openings as shallow proud boxes offset outward;
    flat polys were diagonal-clipped by centroid-sorted renderers."""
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
        bx(w / 2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
        bx(w / 2, 0.09, 0.09, h0, h1, mat)
        bx(0.035, 0.17, 0.03, h0, h1, "trim")
        if kind == "rect":
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win


install_panelization(Builder, [True, 1.7])  # panelized walls (painter-sort)


def build():
    s = UVSculptor(PTS, T, _th); proud_windows(s)
    # === stage 1: footprint lock + massing ===
    seg_walls(s, -8.0, 3.0, -3.2, 3.2, 0, 3.2)
    s.roof_gable(-8.0,3.0,-3.2,3.2,3.2,5.2,axis='u',over=0.35)
    seg_walls(s, -4.5, -0.5, -6.4, -3.2, 0, 2.9)  # rear T-plan addition
    s.roof_gable(-4.5,-0.5,-6.4,-3.2,2.9,4.3,axis='v',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.125, 0.375, 0.9]: s.win(((U0,V1),(U1,V1)),t,1.0,1.1,2.8,'rect')  # no window under door (overlap removed)
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U0,V0)),t,1.0,1.1,2.8,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.1,2.8,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.1,2.8,'rect')
    # === stage 5 fix (judge HELD 3.0/2.5/3.0/3.5/2.0 = 2.80): moved addition to rear (T-plan bathroom addition, was long-axis wing), removed door-overlapping window, platform porch with posts/steps, exposed rafter tails; footprint too-big kept ===
    # === stage 3: materials/refinement (as amended by stage 5) ===
    s.win(((U0,V1),(U1,V1)),0.68,1.05,0.15,2.5,'door'); s.box(-7.6,2.6,V1,V1+1.3,0,0.35,'trim'); [s.column(u,V1+1.15,0.35,2.85,r=0.09) for u in (-7.3,-4.5,-1.5,0.6,2.3)]; s.box(-7.7,2.7,V1-0.05,V1+1.45,2.85,3.02,'roof'); s.steps(((U0,V1+1.3),(U1,V1+1.3)),0.68,w=1.8,top=0.35,n=2); s.brackets(((U0,V1+0.3),(U1,V1+0.3)),3.15,n=14); s.brackets(((U1,V0-0.3),(U0,V0-0.3)),3.15,n=14); s.chimney(0.5,0,4.6,5.9); s.box(U0-0.12,U0+0.05,-1.2,1.2,3.9,4.35,'trim')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint too-big"}))
