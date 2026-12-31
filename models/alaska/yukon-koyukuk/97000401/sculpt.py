#!/usr/bin/env python3
"""Bettles Lodge, Bettles (97000401). Evidence: Larger lodge: two-story log, shallow gable roof, ~32x58ft, long axis perpendicular to runway, concrete foundation, asphalt roof; smaller lodge 18x28ft parallel to airstrip 1970: two-thirds of first floor of left elevation covered by single-story log addition
Match: named Bettles Lodge 250.3m2/19.7x18.0m at 16m; two lodge buildings (18x28ft and 32x58ft two-story log) + 1970 single-story log addition, footprint covers complex: one-of-several/too-big. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "97000401"; NAME = 'Bettles Lodge'
GERS = "ff0b6f30-5860-44ad-bd7e-5b2dae23d944"
ANG = 136.2; EAVE = 6.0; TOTAL = 7.1
WALL = [0.45, 0.36, 0.26, 1]; ROOF = [0.38, 0.34, 0.3, 1]; ACCENT = [0.16, 0.13, 0.1, 1]; TEXTURE = "log"
ANCHOR = (-151.518605975, 66.9181663625)
WKB = "01030000000100000009000000f0a5f0a099f062c0130b218cc4ba50405d7bb0d69af062c05b05d616c3ba50406b49473998f062c0bb6f6bc1c1ba504018aaacb797f062c0a801de5dc2ba50406b35da6097f062c0d8576831c2ba504018f5ff6096f062c0ccbd1b66c3ba504088ec287398f062c001b73874c4ba5040c1f6ddbe98f062c0a224c918c4ba5040f0a5f0a099f062c0130b218cc4ba5040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'ff0b6f30-5860-44ad-bd7e-5b2dae23d944', 'version': 1, 'outline': [[-151.5187535, 66.9182463], [-151.5189012, 66.9181573], [-151.518582, 66.9180759], [-151.5185202, 66.9181132], [-151.5184788, 66.9181026], [-151.5183568, 66.9181762], [-151.5186096, 66.9182406], [-151.5186457, 66.9182188], [-151.5187535, 66.9182463]]},
]
U0, U1, V0, V1 = -8.8, 8.8, -4.9, 4.9  # main block, footprint UV metres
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
    seg_walls(s, -8.8, 8.8, -4.9, 4.9, 0, 6.0)
    s.roof_gable(-8.8,8.8,-4.9,4.9,6.0,7.05,axis='u',over=0.4)  # stage5: shallow pitch (photo)
    seg_walls(s, -7.0, 4.7, 4.9, 7.6, 0, 3.0)  # stage5: addition along two-thirds of first floor
    s.roof_shed_v(-7.0,4.7,4.9,7.6,3.75,3.0,over=0.25)
    # === stage 2: openings/features ===
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U0,V1),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U1,V0),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U0,V1),(U1,V1)),t,1.0,4.1,5.8,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U1,V0),(U0,V0)),t,1.0,4.1,5.8,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,4.1,5.8,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,4.1,5.8,'rect')
    # === stage 3: materials/refinement ===
    s.win(((-8.8,4.9),(8.8,4.9)),0.5,1.4,0.1,2.6,'door'); s.chimney(6,0,6.6,7.9,w=0.6,mat='accent'); s.band(-8.8,8.8,-4.9,4.9,0,0.6,mat='accent',off=0.06)

    # stage 5: central dormer on front slope, addition openings/door,
    # smaller 18x28ft lodge as second volume (placement provisional)
    s.dormer(0,3.4,'N',6.15,w=2.4,h=1.0,depth=1.6)
    for t in (0.14,0.3,0.7,0.86): s.win(((-7.0,7.6),(4.7,7.6)),t,1.2,1.0,2.5,'rect')
    s.win(((-7.0,7.6),(4.7,7.6)),0.5,1.3,0.1,2.6,'door')
    seg_walls(s,-14.6,-9.6,-2.75,2.75,0,3.1)
    s.roof_gable(-14.6,-9.6,-2.75,2.75,3.1,4.15,axis='u',over=0.35)
    for t in (0.25,0.5,0.75): s.win(((-14.6,2.75),(-9.6,2.75)),t,0.9,1.1,2.4,'rect')
    s.win(((-14.6,2.75),(-9.6,2.75)),0.5,1.0,0.1,2.3,'door')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
