#!/usr/bin/env python3
"""Russian Bishop's House, Sitka (66000025). Evidence: 'two-story log structure, 42 feet in width and 63 feet in length' divided 'lengthwise into nine bays' 'A hip roof... covered the house'; end 'galleries... extended the full width... fourteen feet in depth', board-and-batten Photos: two-story nine-bay front, small casement windows, hip roof, lower end galleries
Match: named Russian Bishops House 1.3m, 390m2; main block+galleries in footprint outline. Origin = footprint anchor.Stage 5 fix: galleries rebuilt full-width (14 ft each, 63+14+14 ft verified) with subordinate shed roofs tight to the 63x42 ft main block, board-and-batten end battens, casement transom bars on all nine bays both floors, gallery entry stair; proud openings, panelized walls, wall baseColorFactor. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "66000025"; NAME = "Russian Bishop's House"
GERS = "1196750a-2e0a-4dc4-8259-80a12e75625d"
ANG = 13.9; EAVE = 7.6; TOTAL = 10.2
WALL = [0.78, 0.72, 0.6, 1]; ROOF = [0.3, 0.32, 0.3, 1]; ACCENT = [0.14, 0.16, 0.18, 1]; TEXTURE = "log"
ANCHOR = (-135.3312374333333, 57.051428275)
WKB = "0103000000010000000d000000a82105aa9aea60c0b50dedad92864c40a2050da29aea60c0df30766792864c40c4f06cea97ea60c0557545df93864c40292ca7f397ea60c0ba0ca43094864c40df9ff76b97ea60c04f289f7994864c40cdec4ed297ea60c0d0285dfa97864c40ff36305e98ea60c07dceddae97864c409a12ff6698ea60c065e833fb97864c402529441b9bea60c01823128596864c408a4d75129bea60c0068a0e3796864c402dc665819bea60c02aa8a8fa95864c40abb9371a9bea60c0d92b877192864c40a82105aa9aea60c0b50dedad92864c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '1196750a-2e0a-4dc4-8259-80a12e75625d', 'version': 3, 'outline': [[-135.3313799, 57.0513513], [-135.3313761, 57.0513429], [-135.3310444, 57.0513877], [-135.3310488, 57.0513974], [-135.3309841, 57.0514061], [-135.3310329, 57.051513], [-135.3310996, 57.051504], [-135.3311038, 57.0515131], [-135.3314339, 57.0514685], [-135.3314297, 57.0514592], [-135.3314826, 57.051452], [-135.3314334, 57.0513441], [-135.3313799, 57.0513513]]},
]
U0, U1, V0, V1 = -10.4, 10.3, -7.1, 7.1  # main block, footprint UV metres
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
        if kind not in ("rect", "door", "gothic", "arch"):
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
        def tri(half, off, hb, hh, m):
            a = (cu - tu*half + nu*off, cv - tv*half + nv*off)
            b = (cu + tu*half + nu*off, cv + tv*half + nv*off)
            cc = (cu + nu*off, cv + nv*off)
            s.B.g.triangle(m, P(s.T(*a), hb), P(s.T(*b), hb), P(s.T(*cc), hh))
        if kind in ("gothic", "arch"):
            spring = h1 - w * (0.55 if kind == "gothic" else 0.5)
            bx(w/2 + 0.14, 0.03, 0.09, h0 - 0.07, spring + 0.07, "trim")
            bx(w/2, 0.09, 0.09, h0, spring, mat)
            bx(0.035, 0.17, 0.03, h0, spring + w*0.25, "trim")
            tri(w/2 + 0.14, 0.12, spring + 0.07, h1 + 0.12, "trim")
            tri(w/2, 0.18, spring, h1, mat)
            return
        bx(w/2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
        bx(w/2, 0.09, 0.09, h0, h1, mat)
        bx(0.035, 0.17, 0.03, h0, h1, "trim")
        if kind == "rect":
            bx(w/2, 0.17, 0.03, (h0+h1)/2 - 0.035, (h0+h1)/2 + 0.035, "trim")
    s.win = win

def lathe(s, u, v, prof, mat="roof", seg=16):
    """Lathed dome profile [(radius, height), ...] (stage 5)."""
    cx, cy = s.T(u, v)
    for (r0, h0), (r1, h1) in zip(prof, prof[1:]):
        s.B.g.cylinder(mat, [cx, h0, -cy], r0, h1 - h0, segments=seg, radius_top=r1)

def cross(s, u, v, h0, h1, three=False):
    s.box(u-0.07, u+0.07, v-0.07, v+0.07, h0, h1, "trim")
    s.box(u-0.42, u+0.42, v-0.06, v+0.06, h1-0.55, h1-0.4, "trim")
    if three:
        s.box(u-0.28, u+0.28, v-0.06, v+0.06, h1-0.22, h1-0.1, "trim")
        s.box(u-0.3, u+0.3, v-0.06, v+0.06, h0+0.18, h0+0.3, "trim")

def quad_uv(s, pts, mat):
    s.B.g.quad(mat, *[P(s.T(u, v), h) for u, v, h in pts])

def tri_uv(s, pts, mat):
    s.B.g.triangle(mat, *[P(s.T(u, v), h) for u, v, h in pts])

def build():
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(0, 0))
    # Stage 5: documented 63x42 ft main block (19.2x12.8 m) + full-width
    # 14 ft (4.27 m) end galleries, subordinate shed roofs tight to block
    # (63+14+14 ft total length verified).
    seg_walls(s, -9.6, 9.6, -6.4, 6.4, 0, 7.6)
    s.roof_hip(-9.6, 9.6, -6.4, 6.4, 7.6, 10.2, 4.4, over=0.35)
    seg_walls(s, -13.87, -9.6, -6.4, 6.4, 0, 5.4)   # west gallery, full width
    s.roof_shed_u(-13.87, -9.6, -6.4, 6.4, 5.2, 6.1, over=0.2)
    seg_walls(s, 9.6, 13.87, -6.4, 6.4, 0, 5.4)     # east gallery, full width
    s.roof_shed_u(9.6, 13.87, -6.4, 6.4, 6.1, 5.2, over=0.2)
    # Board-and-batten gallery ends: vertical battens proud of end walls.
    for u in (-13.95, 13.95):
        for v in [x * 1.07 for x in range(-5, 6)]:
            s.box(u-0.06, u+0.06, v-0.07, v+0.07, 0.2, 5.2, "trim")
    # Nine bays, casements with two-light transom bar above each sash.
    for i in range(9):
        u = -8.53 + i * 2.13
        for (seg, vv) in (((( -9.6,6.4),(9.6,6.4)), 6.4), (((9.6,-6.4),(-9.6,-6.4)), -6.4)):
            t = (u + 9.6) / 19.2 if vv > 0 else (9.6 - u) / 19.2
            for (h0, h1) in ((1.1, 2.9), (4.6, 6.4)):
                s.win(seg, t, 1.0, h0, h1)
                s.seg((u-0.5, vv), (u+0.5, vv), h1-0.42, h1-0.34, mat="trim", off=0.24)
    # Gallery doors/windows + entry stair at west gallery end.
    s.win(((-13.87,-6.4),(-13.87,6.4)), 0.5, 1.3, 0.1, 2.6, 'door')
    s.steps(((-13.87,-6.4),(-13.87,6.4)), 0.5, w=2.0, top=0.5, n=3)
    for t in (0.22, 0.78):
        s.win(((-13.87,-6.4),(-13.87,6.4)), t, 0.9, 3.4, 4.9)
        s.win(((13.87,6.4),(13.87,-6.4)), t, 0.9, 1.1, 2.9)
        s.win(((13.87,6.4),(13.87,-6.4)), t, 0.9, 3.4, 4.9)
    s.band(-9.6, 9.6, -6.4, 6.4, 7.15, 7.6, mat='trim', off=0.1)  # cornice
    s.chimney(-5, 0, 9.0, 10.8); s.chimney(5, 0, 9.0, 10.8)
    s.band(-13.87, 13.87, -6.4, 6.4, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 10.6.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint none"}))
