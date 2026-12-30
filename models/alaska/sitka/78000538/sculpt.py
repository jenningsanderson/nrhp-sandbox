#!/usr/bin/env python3
"""St. Peter's Church, Sitka (78000538). Evidence: '30 x 50 feet inside, composite gothic style... framework to 9 feet filled with stone... stained shingles above... small belfry on roof' 'large nine panel centre pointed window' altar wall; rows of stained-glass small windows; entry porch Photo: steep-roofed stone/shingle chapel, tall spired belfry at front, pointed windows, See House behind
Match: named Saint Peters by the Sea 213m2 at 39m chosen over 20m2 fragment at 21m. Origin = footprint anchor.Stage 5 fix: nave shrunk to documented 30x50 ft inside outline, slim belfry with steep spire and louvered Gothic openings, stepped buttresses, timber posts/rails over stone infill to 9 ft with stained-shingle upper walls, great nine-panel altar window with mullions; proud Gothic openings, panelized walls, wall baseColorFactor; too-big kept. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "78000538"; NAME = "St. Peter's Church"
GERS = "86e94b10-1767-443d-92eb-38a6ac25e039"
ANG = 83.3; EAVE = 4.6; TOTAL = 12.5
WALL = [0.55, 0.5, 0.44, 1]; ROOF = [0.34, 0.3, 0.27, 1]; ACCENT = [0.2, 0.28, 0.38, 1]; TEXTURE = "stone"
ANCHOR = (-135.32824396666666, 57.05146680833334)
WKB = "0103000000010000000d0000002d5f97e17fea60c0b27f434d99864c402cb583b681ea60c0227da4d299864c40647a1dcc81ea60c023b1ee6998864c4017539f9a81ea60c041f8ab5b98864c40c7a75bd181ea60c0b4bffdca94864c40917d906581ea60c0310ff4ab94864c407f57ba7181ea60c03d3377e393864c4014483fd080ea60c0430a54b593864c400c1e4bc480ea60c00d67237c94864c4000732d5a80ea60c01f76f05d94864c401b7edc2380ea60c006b2e8e797864c401534d2f77fea60c04d7853db97864c402d5f97e17fea60c0b27f434d99864c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '86e94b10-1767-443d-92eb-38a6ac25e039', 'version': 2, 'outline': [[-135.3281105, 57.0515534], [-135.3283341, 57.0515693], [-135.3283444, 57.0515263], [-135.3283208, 57.0515246], [-135.3283469, 57.0514158], [-135.3282955, 57.0514121], [-135.3283013, 57.0513882], [-135.3282243, 57.0513827], [-135.3282186, 57.0514064], [-135.328168, 57.0514028], [-135.3281421, 57.0515108], [-135.3281211, 57.0515093], [-135.3281105, 57.0515534]]},
]
U0, U1, V0, V1 = -6.4, 10.6, -5.5, 5.5  # main block, footprint UV metres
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
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(1.2, 0))
    # Stage 5: nave shrunk to documented 30x50 ft inside outline, slim
    # belfry spire, buttresses, timber-frame/stone-infill lower walls with
    # stained-shingle upper walls, great altar window.
    seg_walls(s, -6.4, 8.84, -4.57, 4.57, 0, 2.74)                # stone-infill to 9 ft
    seg_walls(s, -6.4, 8.84, -4.57, 4.57, 2.74, 4.6, mat="roof")   # stained shingles above
    s.roof_gable(-6.4, 8.84, -4.57, 4.57, 4.6, 8.6, axis='u', over=0.4)
    seg_walls(s, -9.1, -6.4, -2.3, 2.4, 0, 4.2)                   # entry porch
    s.roof_gable(-9.1, -6.4, -2.3, 2.4, 4.2, 6.2, axis='u', over=0.35)
    # Timber framing over stone infill: posts + rails both long faces.
    for v in (-4.62, 4.62):
        for i in range(9):
            u = -6.2 + i * 1.86
            s.box(u-0.11, u+0.11, v-0.08, v+0.08, 0, 2.74, "accent")
        s.box(-6.4, 8.84, v-0.08, v+0.08, 2.55, 2.8, "accent")
        s.box(-6.4, 8.84, v-0.08, v+0.08, 0.05, 0.3, "accent")
    # Stepped buttresses between side windows.
    for u in (-3.6, -0.6, 2.4, 5.4):
        for sgn in (-1, 1):
            s.box(u-0.4, u+0.4, sgn*4.57, sgn*5.25, 0, 1.7, "wall")
            s.box(u-0.35, u+0.35, sgn*4.57, sgn*5.0, 1.7, 3.3, "wall")
    for seg in (((-6.4,4.57),(8.84,4.57)), ((8.84,-4.57),(-6.4,-4.57))):
        for t in (0.14, 0.32, 0.5, 0.68, 0.86):
            s.win(seg, t, 0.95, 1.5, 3.9, 'gothic')
    s.win(((8.84,-4.57),(8.84,4.57)), 0.5, 2.3, 1.1, 5.6, 'gothic')  # altar window
    for d in (-0.55, 0.55):                                        # nine-panel mullions
        s.box(8.9, 9.06, d-0.05, d+0.05, 1.2, 5.0, "trim")
    s.win(((-9.1,-2.3),(-9.1,2.4)), 0.5, 1.5, 0.1, 2.9, 'door')
    # Slim belfry: narrow tower, louvered openings, steep spire.
    s.box(-8.55, -6.95, -0.8, 0.8, 5.9, 8.7, 'wall')
    s.win(((-8.55,-0.8),(-8.55,0.8)), 0.5, 0.85, 6.9, 8.4, 'gothic')
    s.win(((-8.55,0.8),(-6.95,0.8)), 0.5, 0.85, 6.9, 8.4, 'gothic')
    s.win(((-6.95,-0.8),(-8.55,-0.8)), 0.5, 0.85, 6.9, 8.4, 'gothic')
    s.pyramid(-7.75, 0, 1.05, 1.05, 8.7, 12.5, mat='roof')
    cross(s, -7.75, 0, 12.4, 13.3)
    s.band(-6.4, 8.84, -4.57, 4.57, 0, 0.5, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 8.7.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint too-big"}))
