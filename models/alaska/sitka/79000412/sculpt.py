#!/usr/bin/env python3
"""Cable House and Station, Sitka (79000412). Evidence: 'shaped building, 40 feet on each side, two stories and an attic, under a low hip roof, concrete block foundation' 'exterior aluminum drop siding... hip roof sheathed by wood shingles'; entry porch with smaller emulation of roof lines on two squared pillars Photo: white two-story square house, low hip roof, paired windows, small hipped entry porch
Match: named The Cable House 245m2 at 93m; documented 40x40ft (149m2) square, footprint includes additions; documented square modeled. Origin = footprint anchor.Stage 5 fix: documented 40 ft square kept with no inflation to outline; entry porch enlarged and centred on two squared pillars with entablature, hipped emulation roof, deck and steps; paired windows all faces; proud openings, panelized walls, wall baseColorFactor; too-big and anchor unverified kept. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "79000412"; NAME = 'Cable House and Station'
GERS = "43aefc77-5731-49b1-a75f-f474f5434718"
ANG = 121.9; EAVE = 6.4; TOTAL = 8.8
WALL = [0.87, 0.86, 0.82, 1]; ROOF = [0.38, 0.36, 0.34, 1]; ACCENT = [0.16, 0.18, 0.2, 1]; TEXTURE = "siding"
ANCHOR = (-135.33930009375, 57.04859118125)
WKB = "0103000000010000001100000078521509dcea60c09dddb5df35864c40a1a3b0e6dbea60c06d872b0c36864c40935dc4d2dbea60c0d96b30c335864c40ce8f1a6edbea60c0f66a364536864c40dd90eb4bdbea60c056e938c835864c407578639cdaea60c04ff8b6aa36864c403df8e4bcdaea60c0de3cd52137864c4099ad0672daea60c04f0c248337864c4016421889daea60c007a2ddd737864c401f27f15edaea60c0d146640e38864c40f8f7be5ddbea60c0e7340bb43b864c40e67228e8dbea60c011ce5d013b864c4054ef5f0fdcea60c07cc6cf903b864c40c811c6aadcea60c0f42a7cc73a864c4024f5f983dcea60c0b3b1b7393a864c404402fc09ddea60c05ac8128c39864c4078521509dcea60c09dddb5df35864c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '43aefc77-5731-49b1-a75f-f474f5434718', 'version': 1, 'outline': [[-135.3393598, 57.0485191], [-135.3393434, 57.0485244], [-135.3393339, 57.0485157], [-135.3392859, 57.0485312], [-135.3392696, 57.0485163], [-135.3391859, 57.0485433], [-135.3392014, 57.0485575], [-135.3391657, 57.0485691], [-135.3391767, 57.0485792], [-135.3391566, 57.0485857], [-135.3392781, 57.048697], [-135.3393441, 57.0486757], [-135.3393628, 57.0486928], [-135.3394369, 57.0486688], [-135.3394184, 57.0486519], [-135.3394823, 57.0486312], [-135.3393598, 57.0485191]]},
]
U0, U1, V0, V1 = -6.1, 6.1, -6.1, 6.1  # main block, footprint UV metres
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
    # Stage 5: documented 40 ft square kept (no inflation); entry porch
    # enlarged/centred on squared pillars with hipped emulation roof.
    seg_walls(s, -6.1, 6.1, -6.1, 6.1, 0, 6.4)
    s.roof_hip(-6.1, 6.1, -6.1, 6.1, 6.4, 8.8, 4.07, over=0.4)
    for seg in (((-6.1,6.1),(6.1,6.1)), ((6.1,-6.1),(-6.1,-6.1)),
                ((6.1,-6.1),(6.1,6.1)), ((-6.1,6.1),(-6.1,-6.1))):
        for c in (0.22, 0.78):                                     # paired windows
            for d in (-0.045, 0.045):
                s.win(seg, c+d, 0.85, 1.2, 2.95)
                s.win(seg, c+d, 0.85, 4.35, 6.05)
    # Centred hipped entry porch on two squared pillars + steps.
    s.box(-2.3, 2.3, 6.1, 8.5, 0, 0.35, "accent")                 # porch deck
    for u in (-1.95, 1.95):
        s.box(u-0.17, u+0.17, 8.05, 8.4, 0.35, 3.1, "trim")       # squared pillars
    s.box(-2.45, 2.45, 6.0, 8.65, 3.1, 3.35, "trim")              # entablature
    s.pyramid(0, 7.3, 2.65, 1.55, 3.35, 4.55, mat='roof')         # hipped porch roof
    s.win(((-6.1,6.1),(6.1,6.1)), 0.5, 1.25, 0.35, 2.85, 'door')
    s.steps(((-2.3,8.5),(2.3,8.5)), 0.5, w=2.2, top=0.35, n=2)
    s.box(U0, U1, V0, V1, -0.8, 0.12, 'accent')                    # concrete foundation
    s.chimney(0, 0, 8.2, 9.4)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 11.6.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint too-big"}))
