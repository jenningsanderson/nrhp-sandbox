#!/usr/bin/env python3
"""Anderson, Oscar, House, Anchorage (78000514). Evidence: 20x40ft 1.5-story bungalow, front and rear gables, west dormer, wood shingle roof and siding under dormers, indented SE porch, bay window, brick fireplace chimney Photo: pale siding, steep shingle gable roof, front porch with columns, dormer
Match: point-in named Oscar Anderson House footprint 69m2/9.9x6.9m, h6.14; documented 20x40ft bungalow converges. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "78000514"; NAME = 'Anderson, Oscar, House'
GERS = "056294f4-1748-46fa-b1f2-c927fb530154"
ANG = 90.0; EAVE = 4.3; TOTAL = 6.9
WALL = [0.84, 0.8, 0.72, 1]; ROOF = [0.38, 0.35, 0.32, 1]; ACCENT = [0.45, 0.24, 0.18, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.905980975, 61.21856725)
WKB = "01030000000100000005000000b49c3a45fdbc62c0af415f7afb9b4e408a761552febc62c04401367bfb9b4e4054d68052febc62c05778978bf89b4e40994c7045fdbc62c0c2b8c08af89b4e40b49c3a45fdbc62c0af415f7afb9b4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '056294f4-1748-46fa-b1f2-c927fb530154', 'version': 3, 'outline': [[-149.9059168, 61.218612], [-149.906045, 61.2186121], [-149.9060452, 61.2185225], [-149.9059169, 61.2185224], [-149.9059168, 61.218612]]}]
U0, U1, V0, V1 = -4.8, 4.8, -3.3, 3.3  # main block, footprint UV metres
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
    seg_walls(s, -4.8, 4.8, -3.3, 3.3, 0, 4.3)
    s.roof_gable(-4.8,4.8,-3.3,3.3,4.3,6.9,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.2,2.9,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.2,2.9,'rect')
    # === stage 3: materials/refinement ===
    s.dormer(-1.8,V1,'N',3.7,w=1.5,h=1.5); s.win(((U0,V1),(U1,V1)),0.72,1.05,0.15,2.55,'door'); s.box(1.2,4.7,V1,V1+1.3,2.8,3.0,'roof'); [s.column(u,V1+1.15,0,2.8) for u in (1.5,4.4)]; s.box(-4.2,-2.2,V1,V1+0.75,0.7,3.3,'wall'); s.win(((-4.2,V1+0.75),(-2.2,V1+0.75)),0.5,1.3,1.1,2.9); s.chimney(3.4,-1.5,5.6,7.6,w=0.75,mat='accent')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 6.135100841522217.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
