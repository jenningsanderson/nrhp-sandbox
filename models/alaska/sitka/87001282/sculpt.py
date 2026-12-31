#!/usr/bin/env python3
"""Russian-American Building No. 29, Sitka (87001282). Evidence: 'massive log buildings with steeply pitched roofs'; 'two-story building, stone foundation and tile roof' 'logs painted a dull yellow, metal roofs were red'; hewn-log officers residence/warehouse Photos: historic waterfront views, steep-roofed log block near cathedral
Match: named Building No.29 point-in-footprint 353m2. Origin = footprint anchor.Stage 5 fix: modelled inside outline at documented six-bay facade with four front dormers, front gallery on posts with shed roof, central portico, visible gallery/addition joint (vertical break, lower east eave line), hewn-log course banding, stone foundation; proud openings, panelized walls, wall baseColorFactor; too-big kept. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "87001282"; NAME = 'Russian-American Building No. 29'
GERS = "72c2da09-8efd-4948-ba07-0a928875c47b"
ANG = 16.0; EAVE = 6.6; TOTAL = 10.8
WALL = [0.76, 0.66, 0.42, 1]; ROOF = [0.58, 0.28, 0.2, 1]; ACCENT = [0.18, 0.16, 0.14, 1]; TEXTURE = "log"
ANCHOR = (-135.33651715, 57.0495901)
WKB = "01030000000100000005000000d09f9163c6ea60c043cfc18e5a864c40f4eed984c5ea60c022dd747055864c40f3d2a81bc3ea60c050e50f6157864c40ce8360fac3ea60c071d75c7f5c864c40d09f9163c6ea60c043cfc18e5a864c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '72c2da09-8efd-4948-ba07-0a928875c47b', 'version': 1, 'outline': [[-135.3367174, 57.0496386], [-135.3366112, 57.0494824], [-135.3363169, 57.0495416], [-135.3364231, 57.0496978], [-135.3367174, 57.0496386]]},
]
U0, U1, V0, V1 = -10.0, 10.0, -8.8, 8.8  # main block, footprint UV metres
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
    # Stage 5: documented six-bay facade inside too-big outline, four
    # front dormers, front gallery + addition joint, portico.
    seg_walls(s, -8.5, 8.5, -5.5, 5.5, 0, 6.6)
    s.roof_gable(-8.5, 8.5, -5.5, 5.5, 6.6, 10.8, axis='u', over=0.45)
    for seg in (((-8.5,5.5),(8.5,5.5)), ((8.5,-5.5),(-8.5,-5.5))):
        for i in range(6):                                         # six bays
            t = (i + 0.5) / 6
            s.win(seg, t, 1.05, 1.3, 3.1)
            s.win(seg, t, 1.05, 4.4, 6.1)
    for seg in (((8.5,-5.5),(8.5,5.5)), ((-8.5,5.5),(-8.5,-5.5))):
        for t in (0.3, 0.7):
            s.win(seg, t, 1.0, 1.3, 3.1); s.win(seg, t, 1.0, 4.4, 6.1)
    for u in (-6.4, -2.15, 2.15, 6.4):                            # four front dormers
        s.dormer(u, 3.9, 'N', 7.3, w=1.25, h=1.45)
    # Front gallery: posts + shed roof along facade, portico at centre.
    s.box(-8.5, 8.5, 5.5, 7.4, 0, 0.3, "accent")
    for u in (-8.1, -5.4, -2.7, 2.7, 5.4, 8.1):
        s.column(u, 7.1, 0.3, 3.3, r=0.12)
    s.roof_shed_v(-8.5, 8.5, 5.5, 7.5, 3.9, 3.3, over=0.2)
    s.box(-1.7, 1.7, 5.5, 7.6, 3.9, 4.15, "trim")                 # portico roof
    s.pyramid(0, 6.55, 1.95, 1.3, 4.15, 5.0, mat='roof')
    s.win(((-8.5,5.5),(8.5,5.5)), 0.5, 1.6, 0.3, 3.1, 'door')
    s.steps(((-1.7,7.6),(1.7,7.6)), 0.5, w=2.2, top=0.3, n=2)
    # Gallery/addition joint: vertical break + lower east eave line.
    s.box(4.95, 5.25, 5.45, 5.75, 0, 6.6, "trim")
    s.box(4.95, 5.25, -5.75, -5.45, 0, 6.6, "trim")
    s.band(5.1, 8.5, -5.5, 5.5, 5.9, 6.25, mat='accent', off=0.08)
    for h in (1.6, 3.2, 4.8):                                     # hewn-log courses
        s.band(-8.5, 8.5, -5.5, 5.5, h, h+0.09, mat='accent', off=0.03)
    s.box(-8.7, 8.7, -5.7, 5.7, -0.9, 0.15, 'accent')             # stone foundation
    s.chimney(-5.5, 0, 9.4, 11.3); s.chimney(5.5, 0, 9.4, 11.3)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 9.0.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint too-big"}))
