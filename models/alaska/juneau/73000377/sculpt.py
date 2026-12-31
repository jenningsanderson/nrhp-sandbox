#!/usr/bin/env python3
"""St. Nicholas Russian Orthodox Church, Juneau (73000377). Evidence:
Section 7 + Photos p.1. Small wood-frame church on an octagonal plan, covered
entryway from one side, large eight-light windows on seven sides, small
cupolas on four roof panels, shingled roof sloping to an onion dome capped by
an Orthodox cross, smaller cross on entry belfry. Name-matched footprint
includes a later hall extension, flagged wrong-shape. Origin = anchor.Stage 5 fix: true onion-dome lathe profile; open belfry with pyramidal spire; hall subordinated; eight-light subdivision; proud openings, wall baseColorFactor. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "73000377"; NAME = 'St. Nicholas Russian Orthodox Church'
GERS = "9a2ff207-6733-46a6-86b8-7686b9f44972"
ANG = 157; EAVE = 3.9; TOTAL = 9.6
WALL = [0.9, 0.89, 0.85, 1]; ROOF = [0.42, 0.46, 0.5, 1]; ACCENT = [0.24, 0.28, 0.32, 1]; TEXTURE = "clapboard"
ANCHOR = (-134.40898243636363, 58.30315077272728)
WKB = "0103000000010000000c000000c16f438c17cd60c091aee309ce264d4044c4286317cd60c079fc83edcc264d406ea296e616cd60c0f7c14362cc264d40d425885f16cd60c0d9d6aab8cc264d4001570d1d16cd60c03d5464becd264d40c8f0338915cd60c0035c902dcb264d403406e79d14cd60c038279b17cc264d40b48e4f6d15cd60c02b9b83b1cf264d407e02284616cd60c0c046edd9ce264d405424bac216cd60c0d7400466cf264d40eea0c84917cd60c0f52b9d0fcf264d40c16f438c17cd60c091aee309ce264d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '9a2ff207-6733-46a6-86b8-7686b9f44972', 'version': 2, 'outline': [[-134.4091245, 58.3031628], [-134.4091049, 58.3031289], [-134.4090455, 58.3031123], [-134.4089811, 58.3031226], [-134.4089494, 58.3031538], [-134.4088789, 58.3030755], [-134.4087667, 58.3031034], [-134.4088656, 58.3032133], [-134.408969, 58.3031876], [-134.4090284, 58.3032043], [-134.4090928, 58.303194], [-134.4091245, 58.3031628]]},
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
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(-3.4, -0.2))
    # === stage 1: footprint lock + massing ===
    import math as _m
    _oct = [(-3.4 + 4.3 * _m.cos(_m.radians(22.5 + 45 * i)),
             -0.2 + 4.3 * _m.sin(_m.radians(22.5 + 45 * i))) for i in range(8)]
    s.prism(_oct, 0, EAVE, mat="wall")                            # octagonal nave
    s.cone(-3.4, -0.2, 4.55, EAVE, 6.3, mat="roof", seg=8)        # faceted roof
    s.cyl(-3.4, -0.2, 1.0, 6.05, 6.75, mat="wall", seg=12)        # dome drum
    # Stage 5: true onion profile (lathe): swelling bulb low, tapering
    # to a point - was a plain cone. (radius, height) profile points.
    _cx, _cy = s.T(-3.4, -0.2)
    _prof = [(1.0, 6.75), (1.32, 7.15), (1.38, 7.5), (1.18, 7.95),
             (0.78, 8.35), (0.38, 8.68), (0.06, 8.98)]
    for (r0, h0), (r1, h1) in zip(_prof, _prof[1:]):
        s.B.g.cylinder("roof", [_cx, h0, -_cy], r0, h1 - h0,
                       segments=16, radius_top=r1)
    seg_walls(s, 0.6, 3.6, -1.6, 1.2, 0, 3.1, sides="NES")             # covered entry
    s.roof_gable(0.6, 3.6, -1.6, 1.2, 3.1, 4.3, axis="u", over=0.35)
    # Hall extension kept inside footprint but subordinate (lower/narrower
    # than stage 3, which read as a second main block).
    seg_walls(s, 3.6, 7.6, -3.9, 2.0, 0, 3.0, sides="NES")
    s.roof_gable(3.6, 7.6, -3.9, 2.0, 3.0, 4.5, axis="u", over=0.35)
    # === stage 2: openings/features ===
    import math as _m
    for i in range(8):
        if i == 0: continue                                       # entry side
        a1, a2 = _m.radians(45 * i), _m.radians(45 * (i + 1))
        p = (-3.4 + 4.02 * _m.cos(a1 + 0.39), -0.2 + 4.02 * _m.sin(a1 + 0.39))
        q = (-3.4 + 4.02 * _m.cos(a2 - 0.39), -0.2 + 4.02 * _m.sin(a2 - 0.39))
        s.win((p, q), 0.5, 1.25, 1.55, 3.65)                      # eight-light window per side
        for hh in (2.25, 2.95):                                   # eight-light subdivision
            s.seg(p, q, hh, hh + 0.07, mat="trim", off=0.24)
    s.win(((3.6, 1.2), (3.6, -1.6)), 0.5, 1.25, 0.2, 2.7, "door")
    for seg in (((3.6, -3.9), (7.6, -3.9)), ((7.6, 2.0), (3.6, 2.0))):
        for t in (0.3, 0.7):
            s.win(seg, t, 1.05, 1.2, 2.6)
    s.win(((7.6, 2.0), (7.6, -3.9)), 0.5, 1.1, 0.2, 2.5, "door")
    # === stage 3: materials/refinement ===
    for i in (1, 3, 5, 7):                                        # four small roof cupolas
        import math as _m
        u = -3.4 + 3.1 * _m.cos(_m.radians(45 * i)); v = -0.2 + 3.1 * _m.sin(_m.radians(45 * i))
        s.cyl(u, v, 0.34, 4.7, 5.35, mat="wall", seg=8)
        s.cone(u, v, 0.46, 5.35, 6.05, mat="roof", seg=8)
    s.box(-3.47, -3.33, -0.27, -0.13, 8.9, TOTAL, "trim")        # Orthodox cross
    s.box(-3.7, -3.1, -0.25, -0.15, 9.28, 9.42, "trim")
    s.box(-3.6, -3.2, -0.25, -0.15, 9.02, 9.12, "trim")
    # Stage 5: open entry belfry - four corner posts, arched openings
    # between, pyramidal spire + smaller cross (was a tiny spirelet).
    s.box(1.95, 3.25, -0.85, 0.45, 4.05, 4.3, "trim")            # belfry platform
    for u in (2.05, 3.15):
        for v in (-0.75, 0.35):
            s.box(u - 0.09, u + 0.09, v - 0.09, v + 0.09, 4.3, 5.55, "wall")
    s.box(1.95, 3.25, -0.85, 0.45, 5.5, 5.72, "trim")            # belfry entablature
    s.pyramid(2.6, -0.2, 0.78, 0.78, 5.72, 6.85, mat="roof")     # pyramidal spire
    s.box(2.55, 2.65, -0.25, -0.15, 6.85, 7.5, "trim")           # belfry cross
    s.box(2.42, 2.78, -0.23, -0.17, 7.22, 7.32, "trim")
    s.steps(((3.6, 1.2), (3.6, -1.6)), 0.5, w=1.7, top=0.45, n=3)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Octagon eave 3.9m, roof to onion dome base 6.4m, cross top 9.6m (Photo p.1). No Overture height.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint wrong-shape"}))
