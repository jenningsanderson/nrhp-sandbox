#!/usr/bin/env python3
"""Emmons House, Sitka (77000224). Evidence: Text PDF image-only (no OCR text layer); Photos p.1 viewed Photo: two-story white-sided house, low hip roof, dark rectangular windows, lower entry wing at right, raised foundation
Match: named Emmons House 11.3m 169m2 chosen over 20m2 shed at 8.1m; Text PDF has no extractable text, photo-led. Origin = footprint anchor.Stage 5 fix: remodelled as documented near-square 25x25 ft cube centred in outline with low pyramidal hip roof, corner entrance vestibule, larger/fewer picture windows, raised foundation; proud openings, panelized walls, wall baseColorFactor; too-big kept, anchor unverified. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "77000224"; NAME = 'Emmons House'
GERS = "95be99f4-af0b-4b02-822f-ccf64cc851eb"
ANG = 98.3; EAVE = 6.0; TOTAL = 8.4
WALL = [0.86, 0.85, 0.82, 1]; ROOF = [0.34, 0.33, 0.32, 1]; ACCENT = [0.15, 0.17, 0.19, 1]; TEXTURE = "siding"
ANCHOR = (-135.32988191666666, 57.05160436666667)
WKB = "01030000000100000007000000e7a331ff8dea60c0b54478c59d864c409cb289828fea60c0d3d3ec269d864c404f46f01a8fea60c059688c7b98864c40979cc9ed8dea60c0d06adcf698864c40db9953138eea60c0f81164a99a864c40c3e457bd8dea60c063809fcc9a864c40e7a331ff8dea60c0b54478c59d864c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '95be99f4-af0b-4b02-822f-ccf64cc851eb', 'version': 2, 'outline': [[-135.3298336, 57.0516898], [-135.3300183, 57.0516709], [-135.3299689, 57.0515284], [-135.3298253, 57.0515431], [-135.3298432, 57.0515949], [-135.3298022, 57.0515991], [-135.3298336, 57.0516898]]},
]
U0, U1, V0, V1 = -8.5, 7.5, -6.8, 2.4  # main block, footprint UV metres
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
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(-0.5, -2.2))
    # Stage 5: documented near-square 25x25 ft (7.62 m) pyramidal-hip cube
    # centred in the too-big outline (was elongated rectangle).
    seg_walls(s, -4.31, 3.31, -6.01, 1.61, 0, 6.0)
    s.box(-4.6, 3.6, -6.3, 1.9, 5.95, 6.2, "trim")                # eave slab
    s.pyramid(-0.5, -2.2, 4.1, 4.1, 6.2, 8.4, mat="roof")         # pyramidal hip
    seg_walls(s, 1.6, 4.4, 1.61, 3.9, 0, 3.2)                     # corner vestibule
    s.roof_shed_v(1.6, 4.4, 1.61, 3.9, 3.9, 3.2, over=0.25)
    s.win(((1.6,3.9),(4.4,3.9)), 0.5, 1.1, 0.1, 2.5, 'door')
    s.steps(((1.6,3.9),(4.4,3.9)), 0.5, w=1.8, top=0.45, n=2)
    # Larger picture windows, fewer than stage 3.
    for seg in (((-4.31,1.61),(3.31,1.61)), ((3.31,-6.01),(-4.31,-6.01)),
                ((3.31,-6.01),(3.31,1.61)), ((-4.31,1.61),(-4.31,-6.01))):
        for t in (0.27, 0.73):
            s.win(seg, t, 1.7, 1.3, 3.1)
            s.win(seg, t, 1.3, 4.2, 5.8)
    s.band(-4.31, 3.31, -6.01, 1.61, 0, 0.8, mat='accent', off=0.06)  # raised foundation
    s.chimney(-2.2, -3.6, 7.2, 8.9)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 9.0.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint too-big"}))
