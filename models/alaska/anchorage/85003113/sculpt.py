#!/usr/bin/env python3
"""Potter Section House, Anchorage (85003113). Evidence: 28x36ft 1.5-story frame shiplap section house, end entrances, two four-pane sash either side of main door, two windows above each door Photos: white gable-end house, central door with small gabled hood, symmetric windows, dark roof
Match: point-in named Chugach State Park Headquarters footprint 103m2/11.7x8.9m, h4.40 (section house reuse); nomination has three contributing resources, house modeled, flagged one-of-several. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "85003113"; NAME = 'Potter Section House'
GERS = "2528e3fe-7e3f-4d67-aed0-47c6d46fb282"
ANG = 36.5; EAVE = 4.0; TOTAL = 6.4
WALL = [0.88, 0.87, 0.83, 1]; ROOF = [0.34, 0.33, 0.32, 1]; ACCENT = [0.2, 0.22, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.79689009999998, 61.0519179)
WKB = "01030000000100000005000000bbbabe6a80b962c06b52c02ca3864e40e66db6037fb962c0b1ca3b3da5864e40aac596d47fb962c04b411251a7864e407f129f3b81b962c005c99640a5864e40bbbabe6a80b962c06b52c02ca3864e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '2528e3fe-7e3f-4d67-aed0-47c6d46fb282', 'version': 2, 'outline': [[-149.7969259, 61.0518547], [-149.7967547, 61.0519177], [-149.7968543, 61.0519811], [-149.7970255, 61.0519181], [-149.7969259, 61.0518547]]}]
U0, U1, V0, V1 = -5.7, 5.7, -4.3, 4.3  # main block, footprint UV metres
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
    seg_walls(s, -5.7, 5.7, -4.3, 4.3, 0, 4.0)
    s.roof_gable(-5.7,5.7,-4.3,4.3,4.0,6.4,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.2,2.9,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.2,2.9,'rect')
    # === stage 3: materials/refinement ===
    s.win(((U1,V0),(U1,V1)),0.5,1.1,0.15,2.6,'door'); s.win(((U0,V1),(U0,V0)),0.5,1.1,0.15,2.6,'door'); [s.win(((U1,V0),(U1,V1)),t,0.85,3.9,5.0) for t in (0.32,0.68)]; [s.win(((U0,V1),(U0,V0)),t,0.85,3.9,5.0) for t in (0.32,0.68)]; pass  # flat hood replaced stage 5; s.chimney(-3.0,0,5.6,7.0,w=0.4)
    # === stage 5: judge fix (97ac642f) ===
    # small GABLED entry hoods over both end doors, on brackets
    s.roof_gable(U1-0.1,U1+1.25,-1.2,1.2,2.8,3.75,axis='u',over=0.14)
    s.roof_gable(U0-1.25,U0+0.1,-1.2,1.2,2.8,3.75,axis='u',over=0.14)
    for vv in (-1.0,1.0):
        s.box(U1+0.95,U1+1.12,vv-0.09,vv+0.09,2.25,2.85,'trim')
        s.box(U0-1.12,U0-0.95,vv-0.09,vv+0.09,2.25,2.85,'trim')
    # four-pane sash muntins on the side windows
    for (vv,sgn) in ((V1,1),(V0,-1)):
        for u in (-3.8,0.0,3.8):
            s.box(u-0.04,u+0.04,vv+sgn*0.14,vv+sgn*0.22,1.25,2.85,'trim')
            s.box(u-0.45,u+0.45,vv+sgn*0.14,vv+sgn*0.22,2.0,2.09,'trim')
    # other contributing resources not modelled; one-of-several kept explicit in README
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 4.400427341461182.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
