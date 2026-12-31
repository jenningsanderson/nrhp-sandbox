#!/usr/bin/env python3
"""KENI Radio Building, Anchorage (88000380). Evidence: 2-story flat-roof reinforced-concrete Art Deco radio building, beveled corners, groove motifs, frieze and parapet, three bays, angled central bay with marquee, recessed entries, 2/2 windows with sidelights/transoms Photos: white streamlined concrete block, tall central fin/tower with KENI letters, horizontal groove bands, marquee canopy
Match: point-in candidate 240m2/22.8x12.5m, h7.87; size and beveled-corner shape converge with KENI building. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "88000380"; NAME = 'KENI Radio Building'
GERS = "0770179c-89d5-4e63-813d-08b1d02fe6a4"
ANG = 133.9; EAVE = 7.7; TOTAL = 11.4
WALL = [0.88, 0.86, 0.82, 1]; ROOF = [0.48, 0.47, 0.45, 1]; ACCENT = [0.2, 0.23, 0.27, 1]; TEXTURE = "stucco"
ANCHOR = (-149.92532092000002, 61.20538696)
WKB = "010300000001000000060000003fe603029dbd62c0de9046054e9a4e40029a081b9ebd62c07442e8a04b9a4e40876aeff89bbd62c0f31318fc479a4e40637d03939bbd62c0056b9c4d479a4e4093a8177c9abd62c09f3d97a9499a4e403fe603029dbd62c0de9046054e9a4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '0770179c-89d5-4e63-813d-08b1d02fe6a4', 'version': 3, 'outline': [[-149.925416, 61.205506], [-149.92555, 61.205433], [-149.9252896, 61.2053218], [-149.925241, 61.205301], [-149.925108, 61.205373], [-149.925416, 61.205506]]}]
U0, U1, V0, V1 = -10.5, 9.0, -5.0, 6.2  # main block, footprint UV metres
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
    seg_walls(s, -10.5, 9.0, -5.0, 6.2, 0, 7.7)
    s.box(-10.75,9.25,-5.25,6.45,7.7,8.5,'roof')
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,4.9,6.6000000000000005,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,4.9,6.6000000000000005,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,4.9,6.6000000000000005,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,4.9,6.6000000000000005,'rect')
    # === stage 3: materials/refinement ===
    s.box(-1.6,1.6,V1-0.4,V1+1.0,0,11.4,'wall'); s.box(-0.55,0.55,V1+1.0,V1+1.18,6.2,11.0,'accent'); s.box(-3.4,3.4,V1,V1+2.0,3.45,3.75,'accent'); [s.column(u,V1+1.85,0,3.45,r=0.11) for u in (-3.1,3.1)]; s.win(((U0,V1),(U1,V1)),0.5,1.7,0.1,3.3,'door'); [s.band(U0,U1,V0,V1,h,h+0.22,mat='accent',off=0.09) for h in (3.9,7.25,8.15)]
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 7.865596294403076.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
